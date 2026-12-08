Name "API"
OutFile "api_installer.exe"
InstallDir "$PROFILE\OneDrive - Innlandet fylkeskommune\Yana\MP1\deploy\deploy1"

Page directory
Page instfiles

Section
  SetOutPath $INSTDIR
  File "dist\api.exe"
SectionEnd
