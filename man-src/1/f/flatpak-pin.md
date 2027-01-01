---
title: "flatpak-pin(1)"
name: "flatpak-pin"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-pin/"
description: "flatpak-pin – Pin runtimes to prevent automatic removal"
---

<p>flatpak-pin – Pin runtimes to prevent automatic removal</p> <h2>SYNOPSIS</h2>
<pre><code>flatpak pin [OPTION...] PATTERN...</code></pre><h2>DESCRIPTION</h2>
<p>Flatpak maintains a list of patterns that define which refs are pinned. A pinned ref will never be automatically uninstalled (as are unused runtimes periodically). This can be useful if for example you are using a runtime for development purposes.</p>
<p>Runtimes that are explicitly installed, rather than installed as a dependency of something else, are automatically pinned.</p>
<p>The patterns are just a partial ref, with the * character matching anything within that part of the ref. Only runtimes can be pinned, not apps. Here are some example patterns:</p>
 <pre>org.some.Runtime
org.some.Runtime//unstable
runtime/org.domain.*
org.some.Runtime/arm</pre> <p>To list the current set of pins, run this command without any patterns.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show help options and exit.</p>
<p><b>--remove</b></p>
<p>Instead of adding the patterns, remove matching patterns.</p>
<p><b>-u</b>, <b>--user</b></p>
<p>Pin refs in a per-user installation.</p>
<p><b>--system</b></p>
<p>Pin refs in the default system-wide installation.</p>
<p><b>--installation=NAME</b></p>
<p>Pin refs in a system-wide installation specified by NAME among those defined in /etc/flatpak/installations.d/. Using <b>--installation=default</b> is equivalent to using <b>--system</b>.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Print debug information during command processing.</p> <h2>EXAMPLES</h2>
<p><b>$ flatpak pin</b></p>
<p><b>$ flatpak pin org.freedesktop.Platform//19.08</b></p>
<p><b>$ flatpak pin --remove org.freedesktop.Platform//19.08</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-flatpak/">flatpak</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-uninstall/">flatpak-uninstall</a></b>(1),</p>
