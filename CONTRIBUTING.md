# Contributing to Ashen Core

The [renderer and shaders](Ashen%20Core/src/ashen_core/), [examples](Ashen%20Core/src/ashen_core/examples/) and [tests](Ashen%20Core/tests/) are all here. The starting point is the Windows 0.1.0rc6 Core download. Bridge is available separately in [Releases](https://github.com/nkieswetter/ashen-engine/releases/tag/v0.1.0rc6).

## Propose a change

1. For code changes, contact [support@ashenengine.com](mailto:support@ashenengine.com) first as described in the [Core contribution notes](Ashen%20Core/CONTRIBUTING.md). For a bug, a small example showing what happened and what you expected helps.
2. Fork this repository, create a branch from `main` and make one focused change. Keep your development copy separate from the verified kit you use for films.
3. Open a pull request against `nkieswetter/ashen-engine:main`. Explain what changed, how you tested it and what you couldn’t test. For rendering changes, include matching before and after frames and list the operating system, graphics device, OpenGL version, Python and dependencies.

## Testing and credits

Use [TESTING.md](Ashen%20Core/TESTING.md) for the unchanged Windows baseline. The launcher checks every source file. An edited checkout can fail those checks by design. Keep the release checks intact and describe how you tested your changes separately. A merged pull request changes the repository. It does not replace anyone’s download.

Keep [licences and credits](Ashen%20Core/NOTICES.md) with the files. Identify the source and permissions for new material and mark modified files. Leave out local environments, private logs and credentials. Report [security concerns](Ashen%20Core/SECURITY.md) privately.
