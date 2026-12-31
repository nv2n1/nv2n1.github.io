---

title: "flatpak-kill(1)"
name: "flatpak-kill"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-kill/"
description: "flatpak-kill – Stop a running application"
---

<p>flatpak-kill – Stop a running application</p> <h2>SYNOPSIS</h2>
<pre><code>flatpak kill INSTANCE</code></pre><h2>DESCRIPTION</h2>
<p>Stop a running Flatpak instance.</p>
<p>INSTANCE can be either the numeric instance ID or the application ID of a running Flatpak. You can use <b>flatpak ps</b> to find the instance IDs of running flatpaks.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show help options and exit.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Print debug information during command processing.</p>
<p><b>--ostree-verbose</b></p>
<p>Print OSTree debug information during command processing.</p> <h2>EXAMPLES</h2>
<p><b>$ flatpak kill org.gnome.Todo</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-flatpak/">flatpak</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-run/">flatpak-run</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-ps/">flatpak-ps</a></b>(1)</p>
