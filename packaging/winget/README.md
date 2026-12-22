# ROMarrNG for winget

The draft multi-file manifest is at
`manifests/m/Snapetech/ROMarrNG/0.16.2/`. It targets the path used by
[microsoft/winget-pkgs](https://github.com/microsoft/winget-pkgs), installs
`ROMarrNG-0.16.2-win-x64.zip`, and adds the fork-specific `romarrng` command.

> **Release published:** The 0.16.2 ZIP is available from the
> [ROMarrNG v0.16.2 release](https://github.com/snapetech-org/ROMarrNG/releases/tag/v0.16.2).
> The manifest URL and checksum were filled from the published release assets.
> Validate the manifest before submitting it to winget-pkgs.

Validate with:

```powershell
winget validate --manifest packaging\winget\manifests\m\Snapetech\ROMarrNG\0.16.2
```

Then submit with `wingetcreate` or copy the folder to the matching path in a
fork of `microsoft/winget-pkgs`. The winget-pkgs CI validates and installs the
submission in a clean VM. The Microsoft Store is a separate package and remains
unavailable until ROMarrNG has its own registered product ID.
