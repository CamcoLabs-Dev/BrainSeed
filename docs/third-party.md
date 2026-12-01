# Third-party attribution

BrainSeed uses the MIT license already present in the public repository. The reference review found no tracked license or notice file in the system studied. The work draws on architectural observations and uses original code, documentation, and examples.

| Component | Role and license |
| --- | --- |
| Python 3.11+ | User-provided interpreter and standard library. The Python distribution carries the PSF License Version 2 and the notices documented in its [license history](https://docs.python.org/3.11/license.html). |
| SQLite | Optional database engine supplied through Python's `sqlite3` module. The SQLite authors have dedicated its code and documentation to the [public domain](https://sqlite.org/copyright.html). BrainSeed uses the library provided by the user's Python environment. |
| setuptools 77+ | Build-time tool for source installation. Its [MIT license](https://github.com/pypa/setuptools/blob/v80.10.2/LICENSE) stays with the setuptools distribution. |

The BrainSeed package includes its own license. It declares no third-party Python packages for runtime use and bundles no third-party code. For future additions, record the component, role, license, and any notices required for redistribution.
