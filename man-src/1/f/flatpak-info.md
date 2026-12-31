---

title: "flatpak-info(1)"
name: "flatpak-info"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-info/"
description: "flatpak-info – Show information about an installed application or runtime"
---

<p>flatpak-info – Show information about an installed application or runtime</p> <h2>SYNOPSIS</h2>
<pre><code>flatpak info [OPTION...] NAME [BRANCH]</code></pre><h2>DESCRIPTION</h2>
<p>Show info about an installed application or runtime.</p>
<p>By default, the output is formatted in a friendly format. If you specify any of the <b>--show-...</b> or <b>--file-access</b> options, the output is instead formatted in a machine-readable format.</p>
<p>By default, both per-user and system-wide installations are queried. Use the <b>--user</b>, <b>--system</b> or <b>--installation</b> options to change this.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show help options and exit.</p>
<p><b>-u</b>, <b>--user</b></p>
<p>Query per-user installations.</p>
<p><b>--system</b></p>
<p>Query the default system-wide installation.</p>
<p><b>--installation=NAME</b></p>
<p>Query a system-wide installation by NAME among those defined in /etc/flatpak/installations.d/. Using <b>--installation=default</b> is equivalent to using <b>--system</b>.</p>
<p><b>--arch=ARCH</b></p>
<p>Query for this architecture. See <b>flatpak --supported-arches</b> for architectures supported by the host.</p>
<p><b>-r</b>, <b>--show-ref</b></p>
<p>Show the installed ref.</p>
<p><b>-o</b>, <b>--show-origin</b></p>
<p>Show the remote the ref is installed from.</p>
<p><b>-c</b>, <b>--show-commit</b></p>
<p>Show the installed commit id.</p>
<p><b>-s</b>, <b>--show-size</b></p>
<p>Show the installed size.</p>
<p><b>-m</b>, <b>--show-metadata</b></p>
<p>Show the metadata.</p>
<p><b>--show-runtime</b></p>
<p>Show the runtime.</p>
<p><b>--show-sdk</b></p>
<p>Show the SDK.</p>
<p><b>-M</b>, <b>--show-permissions</b></p>
<p>Show the permissions.</p>
<p><b>--file-access=PATH</b></p>
<p>Show the level of access to the given path.</p>
<p><b>-e</b>, <b>--show-extensions</b></p>
<p>Show the matching extensions.</p>
<p><b>-l</b>, <b>--show-location</b></p>
<p>Show the on-disk location of the app or runtime. See the examples below.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Print debug information during command processing.</p>
<p><b>--ostree-verbose</b></p>
<p>Print OSTree debug information during command processing.</p> <h2>EXAMPLES</h2>
<p><b>$ flatpak info org.gnome.Builder//master</b></p>
<p><b>$ tree `flatpak info -l org.gnome.Builder//master`/files</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-flatpak/">flatpak</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-install/">flatpak-install</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-update/">flatpak-update</a></b>(1)</p>
