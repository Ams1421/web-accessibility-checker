# accessibility/views.py

from django.shortcuts import render
from .wave_api import check_with_wave
from .models import ScanResult

from reportlab.platypus import SimpleDocTemplate, Table
from reportlab.lib import colors

from django.http import HttpResponse
from openpyxl import Workbook
from .models import ScanResult


def calculate_score(errors, warnings):
    score = 100 - (errors * 5) - (warnings * 2)
    return max(score, 0)


def history(request):
    scans = ScanResult.objects.all().order_by('-created_at')
    return render(request, 'accessibility/history.html', {'scans': scans})

def download_pdf(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="scan_history.pdf"'

    doc = SimpleDocTemplate(response)

    data = [["URL", "Errors", "Warnings", "Score", "Date"]]

    scans = ScanResult.objects.all()
    for scan in scans:
        data.append([
            scan.url,
            scan.errors,
            scan.warnings,
            scan.score,
            scan.created_at.strftime("%Y-%m-%d %H:%M")
        ])

    table = Table(data)
    doc.build([table])

    return response

def download_excel(request):
    wb = Workbook()
    ws = wb.active
    ws.title = "Scan History"

    # Headers
    ws.append(["URL", "Errors", "Warnings", "Score", "Date"])

    # Data
    scans = ScanResult.objects.all()
    for scan in scans:
        ws.append([
            scan.url,
            scan.errors,
            scan.warnings,
            scan.score,
            scan.created_at.strftime("%Y-%m-%d %H:%M")
        ])

    # Response
    response = HttpResponse(content_type='application/ms-excel')
    response['Content-Disposition'] = 'attachment; filename="scan_history.xlsx"'
    wb.save(response)

    return response


def index(request):
    context = {}

    if request.method == 'POST':
        url = request.POST.get('url', '').strip()

        if url:
            report = check_with_wave(url)

            # Handle API error
            if 'error_message' in report:
                context['error'] = "This website cannot be analyzed. It may block accessibility scanning or require special permissions."
                return render(request, 'accessibility/index.html', context)

            errors = report['errors']
            warnings = report['warnings']
            score = calculate_score(errors, warnings)

            # Save to DB
            ScanResult.objects.create(
                url=url,
                errors=errors,
                warnings=warnings,
                score=score
            )

            context.update({
                'url': url,
                'errors': errors,
                'warnings': warnings,
                'score': score
            })

        else:
            context['error'] = "Please provide a valid URL."

    return render(request, 'accessibility/index.html', context)