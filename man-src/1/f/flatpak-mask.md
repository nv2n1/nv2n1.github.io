---

title: "flatpak-mask(1)"
name: "flatpak-mask"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-mask/"
description: "flatpak-mask – Mask out updates and automatic installation"
---

<p>flatpak-mask – Mask out updates and automatic installation</p> <h2>SYNOPSIS</h2>
<pre><code>flatpak mask [OPTION...] PATTERN...</code></pre><h2>DESCRIPTION</h2>
<p>Flatpak maintains a list of patterns that define which refs are masked. A masked ref will never be updated or automatically installed (for example a masked extension marked auto-download will not be downloaded). You can still manually install such refs, but once they are installed the version will be pinned.</p>
<p>The patterns are just a partial ref, with the * character matching anything within that part of the ref. Here are some example patterns:</p>
 <pre>org.some.App
org.some.App//unstable
app/org.domain.*
org.some.App/arm</pre> <p>To list the current set of masks, run this command without any patterns.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show help options and exit.</p>
<p><b>--remove</b></p>
<p>Instead of adding the patterns, remove matching patterns.</p>
<p><b>-u</b>, <b>--user</b></p>
<p>Mask refs in a per-user installation.</p>
<p><b>--system</b></p>
<p>Mask refs in the default system-wide installation.</p>
<p><b>--installation=NAME</b></p>
<p>Mask refs in a system-wide installation specified by NAME among those defined in /etc/flatpak/installations.d/. Using <b>--installation=default</b> is equivalent to using <b>--system</b>.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Print debug information during command processing.</p> <h2>EXAMPLES</h2>
<p><b>$ flatpak mask</b></p>
<p><b>$ flatpak mask org.broken.App</b></p>
<p><b>$ flatpak mask --remove org.broken.App</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-flatpak/">flatpak</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-update/">flatpak-update</a></b>(1),</p>
