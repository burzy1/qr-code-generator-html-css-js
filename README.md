# QR Code Generator

Browser-based QR code utility with text and URL input, validation and image previews powered by an external QR API.

![Language](https://img.shields.io/badge/Project-HTML%20%2F%20JavaScript-2563eb) ![Scope](https://img.shields.io/badge/Scope-Academic%20project-64748b)

## Features

- Text or URL input.
- generated image preview.
- empty-input feedback.
- CSS presentation..

## Architecture

```mermaid
flowchart TD
    Input --> Validate[Check nonempty input] --> API[External QR image API] --> Image[Display image]
```

`index.html` includes GenerateQRCode(); `style.css` styles the page. Additional saved HTML and resource are legacy artifacts.

## Getting started

Clone the repository and open its root in a terminal. Windows commands below assume Python, Node.js or a GCC C++ compiler is available as appropriate.

```powershell
git clone https://github.com/burzy1/qr-code-generator-html-css-js.git
cd qr-code-generator-html-css-js
python -m http.server 8000
```

Open http://localhost:8000 in your browser.

## Verification

**Source snapshot result:** Source reviewed; external service and browser interaction not verified.

To reproduce the relevant check (run from the appropriate source directory):

```text
Open index.html and test a non-sensitive URL and an empty input.
```

## Limitations and future improvements

The input is sent to api.qrserver.com. Do not enter confidential data. Input is not URL-encoded correctly; reserved characters can change query interpretation. No offline generation.

## Author

[Burhan Ahmad](https://github.com/burzy1) — Software Engineering student.

## License

No new license is granted by this documentation. Check the repository for existing licensing terms before redistribution.

<!-- verified-visuals -->
## Application preview

![Application preview](docs/browser.png)

Initial application view, captured locally. QR generation and other interactions are not verified by this image.

<!-- project-insights:begin -->
## Project Insights

![Repository analytics: language distribution and weekly commits](docs/project-insights/dashboard.svg)

Statistics are refreshed weekly using GitHub repository data and default-branch commit history. Language percentages are based on GitHub-reported bytes; activity includes documentation changes and excludes automated analytics refresh commits. These are activity metrics, not code coverage or production-readiness scores.

[View repository activity](https://github.com/burzy1/qr-code-generator-html-css-js/graphs/commit-activity) | [Refresh workflow](https://github.com/burzy1/qr-code-generator-html-css-js/actions/workflows/project-insights.yml)
<!-- project-insights:end -->

<!-- engineering-quality:begin -->
## Engineering Quality

[![Engineering Quality](https://github.com/burzy1/qr-code-generator-html-css-js/actions/workflows/engineering-quality.yml/badge.svg?branch=main)](https://github.com/burzy1/qr-code-generator-html-css-js/actions/workflows/engineering-quality.yml)

JavaScript syntax validation only. Browser interaction, external QR service and end-to-end functionality are not verified. See [quality checks and limitations](docs/QUALITY.md). A green badge indicates the required CI checks passed, not production readiness.
<!-- engineering-quality:end -->
