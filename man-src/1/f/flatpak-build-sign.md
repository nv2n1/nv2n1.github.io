---

title: "flatpak-build-sign(1)"
name: "flatpak-build-sign"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-build-sign/"
description: "flatpak-build-sign – Sign an application or runtime"
---

<p>flatpak-build-sign – Sign an application or runtime</p> <h2>SYNOPSIS</h2>
<pre><code>flatpak build-sign [OPTION...] LOCATION ID [BRANCH]</code></pre><h2>DESCRIPTION</h2>
<p>Signs the commit for a specified application or runtime in a local repository. LOCATION is the location of the repository. ID is the name of the application, or runtime if --runtime is specified. If BRANCH is not specified, it is assumed to be &quot;master&quot;.</p>
<p>Applications can also be signed during build-export, but it is sometimes useful to add additional signatures later.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show help options and exit.</p>
<p><b>--gpg-sign=KEYID</b></p>
<p>Sign the commit with this GPG key. This option can be used multiple times.</p>
<p><b>--gpg-homedir=PATH</b></p>
<p>GPG Homedir to use when looking for keyrings</p>
<p><b>--runtime</b></p>
<p>Sign a runtime instead of an app.</p>
<p><b>--arch=ARCH</b></p>
<p>The architecture to use. See <b>flatpak --supported-arches</b> for architectures supported by the host.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Print debug information during command processing.</p>
<p><b>--ostree-verbose</b></p>
<p>Print OSTree debug information during command processing.</p> <h2>EXAMPLES</h2>
<p><b>$ flatpak build-sign --gpg-sign=D8BA6573DDD2418027736F1BC33B315E53C1E9D6 /some/repo org.my.App</b></p> <h2>SEE ALSO</h2>
<p><b>ostree</b>(1), <b><a href="/docs/linux/man/1-flatpak/">flatpak</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-build-export/">flatpak-build-export</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-build/">flatpak-build</a></b>(1),</p>
