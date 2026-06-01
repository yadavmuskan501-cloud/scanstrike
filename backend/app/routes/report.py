from flask import Blueprint, make_response, jsonify
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from ..models.scan_result import ScanResult
import io

report_bp = Blueprint('report', __name__)

@report_bp.route('/report/<scan_id>', methods=['GET'])
def download_report(scan_id):
    result = ScanResult.get(scan_id)
    if not result:
        return jsonify({"error": "Not found"}), 404

    buf    = io.BytesIO()
    doc    = SimpleDocTemplate(buf, pagesize=letter)
    styles = getSampleStyleSheet()
    story  = []

    story.append(Paragraph("ScanStrike — Vulnerability Report", styles['Title']))
    story.append(Paragraph(
        f"Target: {result.target}  |  Type: {result.scan_type}  |  Date: {result.timestamp}",
        styles['Normal']
    ))
    story.append(Spacer(1, 20))

    story.append(Paragraph("Summary", styles['Heading2']))
    t = Table(
        [["Critical", "High", "Medium", "Low", "Open Ports"],
         [result.critical_count, result.high_count, result.medium_count,
          result.low_count, len(result.open_ports)]],
        colWidths=[80] * 5
    )
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#1e2d45')),
        ('TEXTCOLOR',  (0,0), (-1,0), colors.white),
        ('FONTNAME',   (0,0), (-1,-1), 'Courier'),
        ('GRID',       (0,0), (-1,-1), 0.5, colors.grey),
        ('ALIGN',      (0,0), (-1,-1), 'CENTER'),
    ]))
    story.append(t)
    story.append(Spacer(1, 20))

    if result.vulnerabilities:
        story.append(Paragraph("Vulnerabilities", styles['Heading2']))
        rows = [["CVE ID", "Severity", "Port", "Service", "Description"]]
        for v in result.vulnerabilities:
            rows.append([
                v.get('cve_id', ''),
                v.get('severity', ''),
                str(v.get('port', '')),
                v.get('service', ''),
                v.get('description', '')[:60]
            ])
        vt = Table(rows, colWidths=[90, 65, 45, 65, 215])
        vt.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#1e2d45')),
            ('TEXTCOLOR',  (0,0), (-1,0), colors.white),
            ('FONTNAME',   (0,0), (-1,-1), 'Courier'),
            ('FONTSIZE',   (0,0), (-1,-1), 8),
            ('GRID',       (0,0), (-1,-1), 0.5, colors.grey),
        ]))
        story.append(vt)

    if result.open_ports:
        story.append(Spacer(1, 20))
        story.append(Paragraph("Open Ports", styles['Heading2']))
        rows = [["Port", "Protocol", "Service", "Version"]]
        for p in result.open_ports:
            rows.append([str(p['port']), p['protocol'], p['service'], p.get('version', '')])
        pt = Table(rows, colWidths=[60, 70, 100, 250])
        pt.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#1e2d45')),
            ('TEXTCOLOR',  (0,0), (-1,0), colors.white),
            ('FONTNAME',   (0,0), (-1,-1), 'Courier'),
            ('FONTSIZE',   (0,0), (-1,-1), 8),
            ('GRID',       (0,0), (-1,-1), 0.5, colors.grey),
        ]))
        story.append(pt)

    doc.build(story)
    buf.seek(0)

    resp = make_response(buf.read())
    resp.headers['Content-Type']        = 'application/pdf'
    resp.headers['Content-Disposition'] = f'attachment; filename=scanstrike_{scan_id}.pdf'
    return resp