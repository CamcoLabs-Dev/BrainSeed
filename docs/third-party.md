# Third-party attribution

BrainSeed uses the MIT license already present in the public repository. The core draws on architectural observations and uses original code, documentation, and examples. The desktop interface archive records its source separately.

| Component | Role and license |
| --- | --- |
| Python 3.11+ | User-provided interpreter and standard library. The Python distribution carries the PSF License Version 2 and the notices documented in its [license history](https://docs.python.org/3.11/license.html). |
| SQLite | Optional database engine supplied through Python's `sqlite3` module. The SQLite authors have dedicated its code and documentation to the [public domain](https://sqlite.org/copyright.html). BrainSeed uses the library provided by the user's Python environment. |
| setuptools 77+ | Build-time tool for source installation. Its [MIT license](https://github.com/pypa/setuptools/blob/v80.10.2/LICENSE) stays with the setuptools distribution. |

The BrainSeed package includes its own license. It declares no third-party Python packages for runtime use and bundles no third-party code. For future additions, record the component, role, license, and any notices required for redistribution.

## Desktop interface reference

The [archived HTML](desktop-interface/index.html.txt) references the following assets by URL. The archive contains no copies of the libraries or font files.

| Asset | Role and license |
| --- | --- |
| Three.js r128 | 3D rendering, [MIT](https://github.com/mrdoob/three.js/blob/r128/LICENSE) |
| Marked 12.0.2 | Markdown rendering, [MIT and original Markdown attribution](https://github.com/markedjs/marked/blob/v12.0.2/LICENSE.md) |
| DOMPurify 3.1.6 | HTML sanitization, [Apache-2.0 or MPL-2.0](https://github.com/cure53/DOMPurify/blob/3.1.6/LICENSE) |
| Chakra Petch, IBM Plex Sans, JetBrains Mono | Fonts, SIL Open Font License 1.1 ([Chakra Petch](https://github.com/google/fonts/blob/main/ofl/chakrapetch/OFL.txt), [IBM Plex Sans](https://github.com/google/fonts/blob/main/ofl/ibmplexsans/OFL.txt), [JetBrains Mono](https://github.com/google/fonts/blob/main/ofl/jetbrainsmono/OFL.txt)) |
