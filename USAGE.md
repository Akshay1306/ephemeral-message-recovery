# Ephemeral Message Recovery Tool - Usage Guide

## 🚀 Quick Start

### Basic Usage
```bash
python ephemeral_tool.py chat.txt
```

This will:
- Analyze your WhatsApp chat export
- Display results in the console
- Auto-generate an HTML report in `reports/`

## 📖 Command Line Options

### Input File (Required)
```bash
python ephemeral_tool.py <chat-export-file>
```

### Generate HTML Report
```bash
python ephemeral_tool.py chat.txt -o report.html
```

### Generate JSON Report
```bash
python ephemeral_tool.py chat.txt -o report.json --format json
```

### Generate Both Reports
```bash
python ephemeral_tool.py chat.txt --format both
```

### Quiet Mode (Summary Only)
```bash
python ephemeral_tool.py chat.txt --quiet
```

### Specify Output Directory
```bash
python ephemeral_tool.py chat.txt -o reports/my_analysis.html
```

## 📱 Exporting WhatsApp Chats

### On Android:
1. Open WhatsApp
2. Open the chat you want to analyze
3. Tap the three dots (⋮) in the top right
4. Select **More** → **Export chat**
5. Choose **Without media**
6. Save the `chat.txt` file

### On iPhone:
1. Open WhatsApp
2. Open the chat you want to analyze
3. Tap the contact/group name at the top
4. Scroll down and tap **Export Chat**
5. Choose **Without Media**
6. Save the file

## 🔍 What the Tool Analyzes

### View Once Messages
- **Confirmed View Once**: Empty messages that were viewed and disappeared
- **Media Type Detection**: Identifies if content was image, video, audio, document, or archive
- **Timestamp Preservation**: Shows when the message was sent
- **Sender Information**: Who sent the ephemeral content

### Deleted Messages
- Messages with "This message was deleted" or "You deleted this message"
- Preserves timestamp and sender information

### Omitted Media
- Files marked as `<Media omitted>` in exports
- Could be View Once or privacy-restricted content
- Attempts to identify file type from filename

## 📊 Understanding the Reports

### HTML Report
Beautiful, interactive report with:
- **Summary Statistics**: Total counts of each message type
- **Color-Coded Sections**: Different colors for different media types
- **Chronological Order**: Most recent messages first
- **Detailed Metadata**: Date, time, sender, content description

### JSON Report
Machine-readable format for:
- Integration with other tools
- Automated processing
- Data analysis
- Custom reporting

## 💡 Use Cases

### Digital Forensics
- Evidence collection for legal cases
- Investigation of ephemeral communication
- Timeline reconstruction

### Personal Data Recovery
- Recovering information about lost View Once content
- Understanding what was shared in conversations
- Chat history analysis

### Privacy Auditing
- Understanding what data persists after "deletion"
- Analyzing ephemeral content traces
- Privacy research

## ⚠️ Important Notes

### What This Tool CAN Do:
✅ Identify that a View Once message was sent
✅ Show when it was sent and by whom
✅ Detect media type if filename is preserved
✅ Find deleted message indicators

### What This Tool CANNOT Do:
❌ Recover the actual View Once photo/video content
❌ Restore deleted message content
❌ Decrypt WhatsApp databases without keys
❌ Access messages not in the export file

## 🔧 Troubleshooting

### "File not found" Error
- Ensure you're providing the correct path to your chat export
- Use quotes if the path contains spaces: `python ephemeral_tool.py "my chat.txt"`

### "Could not parse messages" Error
- Verify the file is a valid WhatsApp chat export
- Check that the file isn't corrupted
- Ensure the file is in UTF-8 encoding

### No View Once Messages Found
- Your chat may not contain any View Once messages
- Empty messages might not have been exported
- Try a different date range or conversation

### HTML Report Not Opening
- Ensure you have a web browser installed
- Try opening the file manually from the `reports/` folder
- Check file permissions

## 📈 Advanced Usage

### Batch Processing
Process multiple chat exports:
```bash
for file in chats/*.txt; do
    python ephemeral_tool.py "$file" -o "reports/$(basename $file .txt).html"
done
```

### Automated Analysis
```bash
# Quick summary
python ephemeral_tool.py chat.txt --quiet > summary.txt

# Generate both report types
python ephemeral_tool.py chat.txt --format both -o analysis
```

### Integration with Other Tools
```bash
# Generate JSON for processing
python ephemeral_tool.py chat.txt --format json -o data.json

# Use with jq for filtering
cat data.json | jq '.view_once_messages[] | select(.sender=="John")'
```

## 🛡️ Privacy & Ethics

### Ethical Use Only
- This tool is for legitimate purposes only
- Respect privacy laws and regulations in your jurisdiction
- Obtain proper authorization before analyzing others' chats
- Handle evidence with appropriate chain of custody procedures

### Data Security
- Keep exported chat files secure
- Delete exports after analysis if they contain sensitive information
- Use appropriate encryption for report storage
- Follow your organization's data handling policies

## 🆘 Support

### Common Questions
- **Q: Can I recover the actual View Once photo?**
  - A: No, only metadata is available in chat exports. Actual content requires database access.

- **Q: Why are some messages showing as "unknown" type?**
  - A: The chat export didn't include filename information, so type cannot be determined.

- **Q: Can this work with Signal/Telegram?**
  - A: Currently only WhatsApp is supported. Other platforms may be added in future versions.

### Reporting Issues
If you encounter problems:
1. Check your WhatsApp chat export is valid
2. Verify you're using the latest version
3. Include error messages when reporting issues
4. Provide sample data (with sensitive info removed)

## 📚 Additional Resources

- [WhatsApp Chat Export Format Documentation](https://faq.whatsapp.com/android/chats/how-to-save-your-chat-history/)
- [Digital Forensics Best Practices](https://www.nist.gov/itl/ssd/software-quality-group/computer-forensics-tool-testing-program-cftt)
- [Tool Repository](https://github.com/Akshay1306/ephemeral-message-recovery)

## 🔄 Version History

### v1.0.0 (Current)
- Initial release
- WhatsApp chat export analysis
- View Once message detection
- HTML and JSON report generation
- Media type classification
- Chronological sorting (newest first)
