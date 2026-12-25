# Resume, CV & LinkedIn Positioning Suite - Foad S. Farimani, PhD

Comprehensive, variant-based resume and CV system in **AsciiDoc** and **LaTeX** (11 role-targeted variants) paired with an evidence ledger (`data/claims.yml`), automated quality gates, and a ready-to-paste LinkedIn Profile Kit (`docs/linkedin-profile.md`).

Every one-page resume and full CV is built from synchronized `.adoc` and `.tex` sources, verified against slop and evidence validators, and compiled into styled PDFs using Latin Modern Roman typography.

## Role-Targeted Variants (11 Complete Suites)

| Variant | Target Roles | Lead Emphasis |
|---|---|---|
| `v1-systems-rd/` | System Architect, Principal Systems Engineer, R&D Lead | ASML 5-platform & KLA ownership, 2x E-pin fatigue, QTools, HIL, RFI, MURAB |
| `v2-software/` | Engineering Software Architect, C#/.NET & Python Developer | Safety PLC Emulator HIL, 634-triple RDF/OWL KG, NXOpen, 170+ GitHub repos, 14k+ SO |
| `v3-program-mgr/` | Technical Program Manager, Innovation Program Lead | RFI (~40 calls, 4 pilots), STC Chair, 14+ EU suppliers, EXE:5000 Cable Slab lead |
| `v4-mechanical-lead/` | Lead Mechanical Engineer, Precision Mechanics & Tooling Lead | EXE:5000 Cable Slab (E0127-E0273), YieldStar 500 leaf springs, NXE:3800, 2x fatigue |
| `v5-mechatronics-systems/` | Mechatronics System Engineer, Test/Validation & HIL Architect | QTools (NXT/EXE:5000/Golden Sample), Safety PLC HIL, SCFS, PneuAct 850 RPM |
| `v6-surface-treatment-materials/` | Surface Treatment Lead, Materials & Process Specialist | ASML TC2024 2x fatigue, STC Chair, 14+ EU shops, KLA ENP, Tribobond 55 PVD, YS500 recast, STL |
| `v7-semiconductor-equipment/` | Semiconductor Equipment Engineer, Supplier Technical Lead | 5 ASML platforms (NXT/NXE/EXE:5000/EXE:5200/YS500) + KLA, VDL+NTS, ASML Tech Angels, full PGP |
| `v8-rd-innovation-manager/` | R&D Manager, Innovation & Research Funding Lead | RFI Architect, 634-triple KG, 4 consortium pilots, STL business case, EUR 4.46M+ academic grants |
| `v9-medical-robotics-research/` | Surgical Robotics Engineer, Medical Device R&D Lead | PneuAct 850 RPM MRI actuator, 2 patents, IEEE ICRA/RA-L, H2020 MURAB, PneuARMM, PanoSurg |
| `v10-robotics-hardware/` | Robotics Hardware Engineer, Full-Stack Hardware Builder | Direct hardware-builder voice: PneuAct, ASML High-NA tooling, Safety PLC HIL, DFM |
| `v11-independent-consultant/` | Independent Systems & Mechatronics Consultant | Fixed-scope milestone SOW packages (QTools/V&V, root-cause failure, EU grants, CAD/CAE automation) |

## LinkedIn Profile Kit

- **`docs/linkedin-profile.md`** - Four tailored headline options, ready-to-paste About section, Featured pin strategy, synchronized Experience blocks (NTS, VDL ETG, UT, TU/e, Amirkabir), and Brainport/European recruiter SEO keyword matrix.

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
