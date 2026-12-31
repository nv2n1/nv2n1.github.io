---

title: "flatpak-build-bundle(1)"
name: "flatpak-build-bundle"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-build-bundle/"
description: "flatpak-build-bundle – Create a single-file bundle from a local repository"
---

<p>flatpak-build-bundle – Create a single-file bundle from a local repository</p> <h2>SYNOPSIS</h2>
<pre><code>flatpak build-bundle [OPTION...] LOCATION FILENAME NAME [BRANCH]</code></pre><h2>DESCRIPTION</h2>
<p>Creates a single-file named FILENAME for the application (or runtime) named NAME in the repository at LOCATION. If a BRANCH is specified, this branch of the application is used.</p>
<p>The collection ID set on the repository at LOCATION (if set) will be used for the bundle.</p>
<p>Unless <b>--oci</b> is used, the format of the bundle file is that of an ostree static delta (against an empty base) with some flatpak specific metadata for the application icons and appdata.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show help options and exit.</p>
<p><b>--runtime</b></p>
<p>Export a runtime instead of an application.</p>
<p><b>--arch=ARCH</b></p>
<p>The arch to create a bundle for. See <b>flatpak --supported-arches</b> for architectures supported by the host.</p>
<p><b>--repo-url=URL</b></p>
<p>The URL for the repository from which the application can be updated. Installing the bundle will automatically configure a remote for this URL.</p>
<p><b>--runtime-repo=URL</b></p>
<p>The URL for a .flatpakrepo file that contains the information about the repository that supplies the runtimes required by the app.</p>
<p><b>--gpg-keys=FILE</b></p>
<p>Add the GPG key from FILE (use - for stdin).</p>
<p><b>--gpg-homedir=PATH</b></p>
<p>GPG Homedir to use when looking for keyrings.</p>
<p><b>--from-commit=COMMIT</b></p>
<p>The OSTree commit to create a delta bundle from.</p>
<p><b>--oci</b></p>
<p>Export to an OCI image instead of a Flatpak bundle.</p>
<p><b>--oci-layer-compress=gzip|zstd</b></p>
<p>Choose how to compress the layers in OCI images. gzip (the default) is universally supported, but zstd compresses faster and results in smaller images. As of 2023, zstd support is present in most major registries.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Print debug information during command processing.</p>
<p><b>--ostree-verbose</b></p>
<p>Print OSTree debug information during command processing.</p> <h2>EXAMPLES</h2>
<p><b>$ flatpak build-bundle /var/lib/flatpak/repo gnome-calculator.flatpak org.gnome.Calculator stable</b></p>
<p><b>$ flatpak build-bundle ~/.local/share/flatpak/repo gnome-calculator.flatpak org.gnome.Calculator stable</b></p> <h2>SEE ALSO</h2>
<p><b>ostree</b>(1), <b><a href="/docs/linux/man/1-flatpak/">flatpak</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-build-init/">flatpak-build-init</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-build/">flatpak-build</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-build-finish/">flatpak-build-finish</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-build-import-bundle/">flatpak-build-import-bundle</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-build-update-repo/">flatpak-build-update-repo</a></b>(1)</p>
