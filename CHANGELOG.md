# Changelog - CertProof Generator

## Version 2.0.0 - December 2025

### 🎉 Major Enhancements

#### New Features
- ✅ **PDF Generation**: Download proof cards as PDF files (`/api/proofs/<id>/pdf`)
- ✅ **Enhanced Security**: Input sanitization and URL validation
- ✅ **Expiry Date Tracking**: Automatic validation of certificate expiry dates
- ✅ **LinkedIn Verification**: Support for LinkedIn profile verification URLs
- ✅ **Skills Tagging**: Add and categorize skills with each certification
- ✅ **Better Error Handling**: Improved error messages and 413 (file too large) handling

#### Technical Improvements
- Updated to version 2.0.0
- Enhanced input validation with `sanitize_input()` function
- URL validation with regex pattern matching
- Better file upload handling (5MB limit)
- Improved health check endpoint with feature list

#### Deployment Updates
- ✅ Removed all PowerShell (.ps1) deployment scripts
- ✅ Updated all documentation to use Bash/Azure CLI commands
- ✅ Central India (centralindia) as default deployment region
- ✅ Updated deployment commands documentation

### 📝 Documentation Updates

- Updated README.md with v2.0.0 features
- Removed PowerShell script references
- Added PDF endpoint to API documentation
- Updated project structure to include `pdf_generator.py`
- Updated AZURE_SETUP.md with bash commands
- Updated AZURE_DEPLOYMENT_COMMANDS.txt

### 🗑️ Removed Files

- `deploy-now.ps1` - Removed (use bash script or Azure CLI)
- `deploy-simple.ps1` - Removed (use bash script or Azure CLI)
- `scripts/deploy-azure.ps1` - Removed (use `scripts/deploy-azure.sh`)

### 📦 Dependencies

No new dependencies added - PDF generation uses existing Pillow library.

---

## Version 1.0.0 - Initial Release

- Basic certification proof card generation
- QR code generation
- View count tracking
- PNG proof card downloads
- Dashboard for viewing all proofs
- Azure App Service deployment

