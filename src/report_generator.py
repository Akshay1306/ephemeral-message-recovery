"""
Forensic Report Generator
Creates professional reports for legal/investigation use
"""

from datetime import datetime
import json
import hashlib
import os

class ForensicReportGenerator:
    """
    Generate comprehensive forensic reports
    Includes chain of custody, findings, and evidence integrity
    """
    
    def __init__(self):
        self.case_info = {}
        self.evidence_items = []
        self.findings = []
        self.metadata = {
            'tool_name': 'Ephemeral Message Recovery Tool',
            'tool_version': '0.1',
            'generated_at': datetime.now(),
            'analyst': 'Unknown'
        }
    
    def set_case_info(self, case_number, description, analyst):
        """Set case information"""
        self.case_info = {
            'case_number': case_number,
            'description': description,
            'analyst': analyst,
            'date': datetime.now()
        }
        self.metadata['analyst'] = analyst
    
    def add_evidence_item(self, item_type, source_path, description, hash_value=None):
        """
        Add evidence item with chain of custody
        
        Args:
            item_type: Type of evidence (database, cache_file, etc.)
            source_path: Original location
            description: Description of evidence
            hash_value: SHA256 hash for integrity
        """
        if not hash_value and os.path.exists(source_path):
            # Calculate hash
            hash_value = self._calculate_file_hash(source_path)
        
        evidence = {
            'id': f"EVIDENCE_{len(self.evidence_items) + 1:03d}",
            'type': item_type,
            'source_path': source_path,
            'description': description,
            'hash_sha256': hash_value,
            'collected_at': datetime.now(),
            'collected_by': self.metadata['analyst']
        }
        
        self.evidence_items.append(evidence)
        return evidence['id']
    
    def add_finding(self, finding_type, description, evidence_ids, confidence):
        """
        Add a finding to the report
        
        Args:
            finding_type: Type of finding (recovered_message, deleted_media, etc.)
            description: Detailed description
            evidence_ids: List of evidence IDs supporting this finding
            confidence: Confidence level (0-100)
        """
        finding = {
            'id': f"FINDING_{len(self.findings) + 1:03d}",
            'type': finding_type,
            'description': description,
            'evidence_ids': evidence_ids,
            'confidence': confidence,
            'timestamp': datetime.now()
        }
        
        self.findings.append(finding)
        return finding['id']
    
    def _calculate_file_hash(self, filepath):
        """Calculate SHA256 hash of file"""
        sha256 = hashlib.sha256()
        try:
            with open(filepath, 'rb') as f:
                for chunk in iter(lambda: f.read(4096), b''):
                    sha256.update(chunk)
            return sha256.hexdigest()
        except:
            return None
    
    def generate_text_report(self, output_path):
        """Generate text-based report"""
        report_lines = []
        
        # Header
        report_lines.append("=" * 80)
        report_lines.append("FORENSIC ANALYSIS REPORT")
        report_lines.append("Ephemeral Message Recovery Tool")
        report_lines.append("=" * 80)
        report_lines.append("")
        
        # Case Information
        report_lines.append("CASE INFORMATION")
        report_lines.append("-" * 80)
        report_lines.append(f"Case Number:    {self.case_info.get('case_number', 'N/A')}")
        report_lines.append(f"Description:    {self.case_info.get('description', 'N/A')}")
        report_lines.append(f"Analyst:        {self.case_info.get('analyst', 'N/A')}")
        report_lines.append(f"Analysis Date:  {self.metadata['generated_at'].strftime('%Y-%m-%d %H:%M:%S')}")
        report_lines.append("")
        
        # Evidence Items
        report_lines.append("EVIDENCE ITEMS")
        report_lines.append("-" * 80)
        for evidence in self.evidence_items:
            report_lines.append(f"\n{evidence['id']}:")
            report_lines.append(f"  Type:         {evidence['type']}")
            report_lines.append(f"  Source:       {evidence['source_path']}")
            report_lines.append(f"  Description:  {evidence['description']}")
            report_lines.append(f"  SHA256:       {evidence['hash_sha256']}")
            report_lines.append(f"  Collected:    {evidence['collected_at'].strftime('%Y-%m-%d %H:%M:%S')}")
        report_lines.append("")
        
        # Findings
        report_lines.append("FINDINGS")
        report_lines.append("-" * 80)
        for finding in self.findings:
            report_lines.append(f"\n{finding['id']}:")
            report_lines.append(f"  Type:         {finding['type']}")
            report_lines.append(f"  Confidence:   {finding['confidence']}%")
            report_lines.append(f"  Description:  {finding['description']}")
            report_lines.append(f"  Evidence:     {', '.join(finding['evidence_ids'])}")
        report_lines.append("")
        
        # Summary
        report_lines.append("SUMMARY")
        report_lines.append("-" * 80)
        report_lines.append(f"Total Evidence Items: {len(self.evidence_items)}")
        report_lines.append(f"Total Findings:       {len(self.findings)}")
        high_conf = sum(1 for f in self.findings if f['confidence'] >= 80)
        report_lines.append(f"High-Confidence:      {high_conf}")
        report_lines.append("")
        
        # Footer
        report_lines.append("=" * 80)
        report_lines.append("END OF REPORT")
        report_lines.append("=" * 80)
        
        # Write to file
        report_text = "\n".join(report_lines)
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(report_text)
        
        print(f"[+] Text report saved to: {output_path}")
        return report_text
    
    def generate_json_report(self, output_path):
        """Generate JSON report for programmatic use"""
        report_data = {
            'metadata': {
                'tool_name': self.metadata['tool_name'],
                'tool_version': self.metadata['tool_version'],
                'generated_at': self.metadata['generated_at'].isoformat(),
                'analyst': self.metadata['analyst']
            },
            'case_info': {
                'case_number': self.case_info.get('case_number'),
                'description': self.case_info.get('description'),
                'analyst': self.case_info.get('analyst'),
                'date': self.case_info.get('date').isoformat() if self.case_info.get('date') else None
            },
            'evidence_items': [
                {
                    **item,
                    'collected_at': item['collected_at'].isoformat()
                }
                for item in self.evidence_items
            ],
            'findings': [
                {
                    **finding,
                    'timestamp': finding['timestamp'].isoformat()
                }
                for finding in self.findings
            ],
            'summary': {
                'total_evidence': len(self.evidence_items),
                'total_findings': len(self.findings),
                'high_confidence_findings': sum(1 for f in self.findings if f['confidence'] >= 80)
            }
        }
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(report_data, f, indent=2)
        
        print(f"[+] JSON report saved to: {output_path}")
        return report_data
    
    def generate_html_report(self, output_path):
        """Generate HTML report with styling"""
        html_template = """
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Forensic Analysis Report</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
            background-color: #f5f5f5;
        }}
        .header {{
            background-color: #2c3e50;
            color: white;
            padding: 20px;
            text-align: center;
            border-radius: 5px;
        }}
        .section {{
            background-color: white;
            margin: 20px 0;
            padding: 20px;
            border-radius: 5px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }}
        .section-title {{
            color: #2c3e50;
            border-bottom: 2px solid #3498db;
            padding-bottom: 10px;
            margin-bottom: 15px;
        }}
        .evidence-item {{
            margin: 15px 0;
            padding: 15px;
            background-color: #ecf0f1;
            border-left: 4px solid #3498db;
        }}
        .finding-item {{
            margin: 15px 0;
            padding: 15px;
            background-color: #e8f8f5;
            border-left: 4px solid #27ae60;
        }}
        .confidence-high {{ color: #27ae60; font-weight: bold; }}
        .confidence-medium {{ color: #f39c12; font-weight: bold; }}
        .confidence-low {{ color: #e74c3c; font-weight: bold; }}
        .hash {{ 
            font-family: monospace; 
            font-size: 0.8em;
            word-break: break-all;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
        }}
        th, td {{
            padding: 10px;
            text-align: left;
            border-bottom: 1px solid #ddd;
        }}
        th {{
            background-color: #3498db;
            color: white;
        }}
    </style>
</head>
<body>
    <div class="header">
        <h1>FORENSIC ANALYSIS REPORT</h1>
        <p>Ephemeral Message Recovery Tool v{version}</p>
        <p>Generated: {generated_at}</p>
    </div>
    
    <div class="section">
        <h2 class="section-title">Case Information</h2>
        <table>
            <tr><th>Case Number</th><td>{case_number}</td></tr>
            <tr><th>Description</th><td>{case_description}</td></tr>
            <tr><th>Analyst</th><td>{analyst}</td></tr>
            <tr><th>Analysis Date</th><td>{analysis_date}</td></tr>
        </table>
    </div>
    
    <div class="section">
        <h2 class="section-title">Evidence Items ({evidence_count})</h2>
        {evidence_items_html}
    </div>
    
    <div class="section">
        <h2 class="section-title">Findings ({findings_count})</h2>
        {findings_html}
    </div>
    
    <div class="section">
        <h2 class="section-title">Summary</h2>
        <table>
            <tr><th>Total Evidence Items</th><td>{evidence_count}</td></tr>
            <tr><th>Total Findings</th><td>{findings_count}</td></tr>
            <tr><th>High-Confidence Findings</th><td>{high_confidence_count}</td></tr>
        </table>
    </div>
</body>
</html>
"""
        
        # Build evidence items HTML
        evidence_html = ""
        for evidence in self.evidence_items:
            evidence_html += f"""
        <div class="evidence-item">
            <strong>{evidence['id']}</strong> - {evidence['type']}<br>
            <strong>Source:</strong> {evidence['source_path']}<br>
            <strong>Description:</strong> {evidence['description']}<br>
            <strong>SHA256:</strong> <span class="hash">{evidence['hash_sha256']}</span><br>
            <strong>Collected:</strong> {evidence['collected_at'].strftime('%Y-%m-%d %H:%M:%S')}
        </div>
"""
        
        # Build findings HTML
        findings_html = ""
        for finding in self.findings:
            confidence_class = 'high' if finding['confidence'] >= 80 else 'medium' if finding['confidence'] >= 60 else 'low'
            findings_html += f"""
        <div class="finding-item">
            <strong>{finding['id']}</strong> - {finding['type']}<br>
            <strong>Confidence:</strong> <span class="confidence-{confidence_class}">{finding['confidence']}%</span><br>
            <strong>Description:</strong> {finding['description']}<br>
            <strong>Supporting Evidence:</strong> {', '.join(finding['evidence_ids'])}
        </div>
"""
        
        # Fill template
        html_content = html_template.format(
            version=self.metadata['tool_version'],
            generated_at=self.metadata['generated_at'].strftime('%Y-%m-%d %H:%M:%S'),
            case_number=self.case_info.get('case_number', 'N/A'),
            case_description=self.case_info.get('description', 'N/A'),
            analyst=self.case_info.get('analyst', 'N/A'),
            analysis_date=self.case_info.get('date').strftime('%Y-%m-%d %H:%M:%S') if self.case_info.get('date') else 'N/A',
            evidence_count=len(self.evidence_items),
            findings_count=len(self.findings),
            high_confidence_count=sum(1 for f in self.findings if f['confidence'] >= 80),
            evidence_items_html=evidence_html,
            findings_html=findings_html
        )
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        print(f"[+] HTML report saved to: {output_path}")
        return html_content


def test_report_generator():
    """Test report generator"""
    print("=" * 70)
    print("Forensic Report Generator Test")
    print("=" * 70)
    print()
    
    # Create reports directory
    os.makedirs("reports", exist_ok=True)
    
    # Initialize generator
    generator = ForensicReportGenerator()
    
    # Set case info
    generator.set_case_info(
        case_number="2024-001",
        description="WhatsApp View Once message recovery investigation",
        analyst="Test Analyst"
    )
    
    # Add evidence items
    evidence1 = generator.add_evidence_item(
        item_type="database",
        source_path="test_data/sample_msgstore.db",
        description="WhatsApp message database",
        hash_value="abc123def456..." # Placeholder
    )
    
    evidence2 = generator.add_evidence_item(
        item_type="cache_file",
        source_path="test_data/mock_cache/view_once_12345.jpg",
        description="Cached View Once thumbnail",
        hash_value="def789ghi012..." # Placeholder
    )
    
    # Add findings
    generator.add_finding(
        finding_type="recovered_message",
        description="Recovered View Once message marked as deleted in database",
        evidence_ids=[evidence1],
        confidence=95
    )
    
    generator.add_finding(
        finding_type="cached_media",
        description="Found cached thumbnail matching deleted View Once message",
        evidence_ids=[evidence1, evidence2],
        confidence=90
    )
    
    # Generate reports
    print("\nGenerating reports...")
    generator.generate_text_report("reports/forensic_report.txt")
    generator.generate_json_report("reports/forensic_report.json")
    generator.generate_html_report("reports/forensic_report.html")
    
    print("\n✓ All reports generated successfully")
    print("  Check the 'reports/' directory")


if __name__ == "__main__":
    test_report_generator()