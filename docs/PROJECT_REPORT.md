# AquaGuard AI — AI-Based Water Quality Risk Screening and Community Reporting

**Capstone project | SDG 6: Clean Water and Sanitation**

**Student name:** ____________________  
**Class / Division:** ____________________  
**Institute:** ____________________  
**Academic year:** ____________________

## Abstract
AquaGuard AI is a student-level prototype demonstrating how machine learning and a web application can help organise water-quality observations. Users enter measured sample parameters and receive an indicative low/high risk screening result with explanations. A separate form records community concerns such as unusual colour, odour or suspected contamination. The dashboard summarises checks and reports. The classifier is a Random Forest model trained on generated synthetic data and illustrative screening rules. It is intended for learning and demonstration only; it is not a laboratory instrument and cannot certify drinking-water safety.

## 1. Selected SDG and reason for selection
**Selected goal: SDG 6 — Clean Water and Sanitation.** SDG 6 focuses on ensuring availability and sustainable management of water and sanitation for all. Safe water is essential for health, education, household activity and community development. Water-quality concerns may go unreported or may not be followed up with clear records. A low-cost digital prototype can demonstrate how observations can be structured, screened and documented. This project connects an important community issue with practical applications of AI, data handling and web development.

## 2. Problem statement
Water sources used by households and community facilities can be affected by physical, chemical or microbiological contamination. Residents may notice unusual colour, odour or taste, or may have readings without an easy way to interpret and record them. The problem can occur in rural and urban settings, including wells, storage tanks and distribution points. Households, students and other people relying on the affected source may be impacted. Poorly understood or unreported concerns can delay investigation and appropriate testing. If concerns are not assessed, people may continue relying on a potentially unsuitable source. Actual contamination and potability must be determined by qualified testing, not by this prototype.

## 3. Proposed solution
AquaGuard AI is a browser-based screening and reporting application. A user enters a location and six readings: pH, turbidity, TDS, residual chlorine, temperature and a coliform indicator. The backend validates the input and passes the values to a Random Forest classifier. The interface displays a low/high model result, a model score, threshold flags and a cautious recommendation. Users can also submit a short report about a local water concern. Reports are stored in a local JSON Lines file and aggregate counts appear on the dashboard.

**How it helps:** it demonstrates a consistent way to enter readings, see possible warning indicators and record community observations. It does not replace laboratory analysis or public-health authorities.

**Intended users:** students, educators and community groups using the prototype for awareness and demonstration.

## 4. Project features
1. **Water sample input:** A form accepts six water-quality indicators and a sample location, with validation.
2. **ML-based screening:** A Random Forest classifier returns a low/high screening category and model score based on synthetic training examples.
3. **Explainable flags:** The result lists illustrative screening conditions that were triggered.
4. **Community issue reporting:** Users can record a location, issue category, description and optional contact detail.
5. **Dashboard:** Summary cards show the number of samples, high-risk flags and reports stored in the running demo.
6. **Responsive interface:** The layout adapts to desktop and mobile screens.

## 5. Technology stack
| Layer | Technology | Purpose |
|---|---|---|
| Programming language | Python | Backend and ML integration |
| API framework | FastAPI | HTTP endpoints and application server |
| Data validation | Pydantic | Validate sample and report inputs |
| Machine learning | scikit-learn RandomForestClassifier | Demonstration classification |
| Numerical processing | NumPy | Synthetic training data and feature arrays |
| Frontend | HTML5, CSS3, JavaScript | User interface and API requests |
| Storage | JSON Lines and CSV | Local demo reports and example dataset |

## 6. Project screenshots (proof of work)
The `screenshots/` folder is intended to contain screenshots captured from the running application: homepage, sample-analysis result and issue-report workflow. Refresh these screenshots after running the project with test data before final submission.

## 7. Open-source repository
**GitHub repository:** https://github.com/Kshitija843/AquaGuard-AI  
The repository contains the source code, requirements, README and project documentation. Add the report files and screenshots before final submission if they are not present in the repository.

## 8. Future scope
- Connect validated sensor hardware and calibrated measurement devices.
- Replace synthetic training data with quality-controlled and representative laboratory datasets.
- Evaluate the model using a held-out test set, documented metrics and expert review.
- Add user authentication, role-based access and secure cloud storage.
- Add multilingual support and map-based reporting.
- Provide an authorised workflow for forwarding reports to relevant local agencies.
- Deploy the application with monitoring, backups and privacy safeguards.

## Testing and sample cases
| Test | Input pattern | Expected prototype behaviour |
|---|---|---|
| Valid sample | pH 7.2, turbidity 2, TDS 250, chlorine 0.5, temperature 24, coliform 0 | Returns a screening category and saves the sample |
| Potential concern | pH 6.1, turbidity 8.5, TDS 620, chlorine 0.1, temperature 32, coliform 5 | Flags multiple indicators and gives cautious guidance |
| Invalid pH | pH 18 | API validation rejects the input |
| Community report | Valid location, category and description | Saves report and increments dashboard count |

## Conclusion
AquaGuard AI demonstrates a workflow combining a web interface, API, machine-learning classifier and community reporting. It aligns with SDG 6 by raising awareness of water-quality concerns and showing how digital tools can organise information. The current model uses synthetic training data and illustrative rules, so it is not suitable for real-world safety decisions. Reliable future development requires laboratory-verified data, technical validation and collaboration with water-quality professionals.

## Important limitation and responsible use
The application is not a certified water-quality assessment system. A low-risk output does not mean water is safe, and a high-risk output is not confirmed contamination. The model score is not a calibrated real-world probability. Use accredited laboratories and follow local public-health instructions for drinking-water decisions. Reports in this prototype remain on the local server and are not automatically transmitted to authorities.
