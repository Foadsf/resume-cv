# Resumes and CVs - Foad S. Farimani, PhD

One-page resumes and full CVs for eleven kinds of jobs, written in AsciiDoc and built as PDF, plus matching text for LinkedIn (`docs/linkedin-profile.md`).

More about me: https://foadsf.github.io/

| Folder | For | Focus |
|---|---|---|
| `v1-systems-rd/` | System architect, principal systems engineer, R&D lead | Whole systems, from requirements to release |
| `v2-software/` | Engineering software, C#/.NET and Python developer | CAD automation, engineering tools, open source |
| `v3-program-mgr/` | Technical program manager, project manager | Leading teams, suppliers and a Horizon 2020 project |
| `v4-mechanical-lead/` | Lead mechanical engineer | Precision mechanics and tooling |
| `v5-mechatronics-systems/` | Mechatronics, integration and test engineer | Test equipment, sensors, hardware-in-the-loop |
| `v6-surface-treatment-materials/` | Surface treatment, materials and process engineer | Failure analysis, finishing processes, suppliers |
| `v7-semiconductor-equipment/` | Semiconductor equipment engineer | DUV and EUV machines, tooling, qualification |
| `v8-rd-innovation-manager/` | R&D and innovation manager | Research funding, new competences |
| `v9-medical-robotics-research/` | Surgical robotics, medical device R&D | Robots and motors for MRI scanners |
| `v10-robotics-hardware/` | Robotics hardware engineer | Motors, mechanisms, prototyping |
| `v11-independent-consultant/` | Independent consultant | Fixed-scope engineering work |

Edit the `.adoc` files. The `.tex` files are written from them:

```cmd
python tools\adoc_to_tex.py
```

## Build & Quality Gates

Run both validators and compile all 11 variants (AsciiDoc + LaTeX PDFs):

```cmd
build_all.cmd
```

Build a single variant:

```cmd
cd v7-semiconductor-equipment
build.cmd
```

Run quality gates only:

```cmd
python tools\detect_cv_slop.py v1-systems-rd v2-software v3-program-mgr v4-mechanical-lead v5-mechatronics-systems v6-surface-treatment-materials v7-semiconductor-equipment v8-rd-innovation-manager v9-medical-robotics-research v10-robotics-hardware v11-independent-consultant
python tools\validate_claims.py v1-systems-rd v2-software v3-program-mgr v4-mechanical-lead v5-mechatronics-systems v6-surface-treatment-materials v7-semiconductor-equipment v8-rd-innovation-manager v9-medical-robotics-research v10-robotics-hardware v11-independent-consultant
```

## License

This work is licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
