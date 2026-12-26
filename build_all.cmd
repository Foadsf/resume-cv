@echo off
setlocal

set "VARIANTS=v1-systems-rd v2-software v3-program-mgr v4-mechanical-lead v5-mechatronics-systems v6-surface-treatment-materials v7-semiconductor-equipment v8-rd-innovation-manager v9-medical-robotics-research v10-robotics-hardware v11-independent-consultant"

REM Validate wording and evidence hygiene before building PDFs.
python tools\adoc_to_tex.py --check
if errorlevel 1 exit /b 1

python tools\detect_cv_slop.py %VARIANTS% docs\linkedin-profile.md
if errorlevel 1 exit /b 1

python tools\validate_claims.py %VARIANTS%
if errorlevel 1 exit /b 1

for %%D in (%VARIANTS%) do (
  if exist "%%D\build.cmd" (
    echo.
    echo Building %%D ...
    pushd "%%D"
    call build.cmd
    if errorlevel 1 (
      popd
      exit /b 1
    )
    popd
  )
)

echo.
echo All 11 variants built successfully.
