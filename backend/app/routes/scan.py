from flask import Blueprint, request, jsonify
from ..models.scan_result import ScanResult
from ..services.scanner import run_scan_async
from ..utils.helpers import sanitize_target

scan_bp = Blueprint('scan', __name__)

@scan_bp.route('/scan/start', methods=['POST'])
def start_scan():
    data = request.get_json()
    try:
        target = sanitize_target(data.get('target', ''))
    except ValueError as e:
        return jsonify({"error": str(e)}), 400

    scan_type = data.get('scan_type', 'quick')
    if scan_type not in ('quick', 'full', 'vuln', 'stealth'):
        scan_type = 'quick'

    result = ScanResult(target=target, scan_type=scan_type).save()
    run_scan_async(result.id, target, scan_type)

    return jsonify({"scan_id": result.id, "status": "started"}), 202


@scan_bp.route('/scan/status/<scan_id>', methods=['GET'])
def scan_status(scan_id):
    result = ScanResult.get(scan_id)
    if not result:
        return jsonify({"error": "Scan not found"}), 404

    return jsonify({
        "scan_id": result.id,
        "status":  result.status,
        "message": result.message
    })


@scan_bp.route('/scan/results/<scan_id>', methods=['GET'])
def scan_results(scan_id):
    result = ScanResult.get(scan_id)
    if not result:
        return jsonify({"error": "Scan not found"}), 404

    return jsonify(result.to_dict())


@scan_bp.route('/history', methods=['GET'])
def scan_history():
    scans = ScanResult.all_scans()
    return jsonify({
        "scans":          [s.to_dict() for s in scans],
        "total":          len(scans),
        "total_critical": sum(s.critical_count for s in scans),
        "unique_hosts":   len(set(s.target for s in scans))
    })