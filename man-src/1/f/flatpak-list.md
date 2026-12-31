---

title: "flatpak-list(1)"
name: "flatpak-list"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-list/"
description: "flatpak-list – List installed applications and/or runtimes"
---

<p>flatpak-list – List installed applications and/or runtimes</p> <h2>SYNOPSIS</h2>
<pre><code>flatpak list [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p>Lists the names of the installed applications and runtimes.</p>
<p>By default, both apps and runtimes are shown, but you can change this by using the <b>--app</b> or <b>--runtime</b> options.</p>
<p>By default, both per-user and system-wide installations are shown. Use the <b>--user</b>, <b>--installation</b> or <b>--system</b> options to change this.</p>
<p>The list command can also be used to find installed apps that use a certain runtime, with the <b>--app-runtime</b> option.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show help options and exit.</p>
<p><b>-u</b>, <b>--user</b></p>
<p>List per-user installations.</p>
<p><b>--system</b></p>
<p>List the default system-wide installations.</p>
<p><b>--installation=NAME</b></p>
<p>List a system-wide installation specified by NAME among those defined in /etc/flatpak/installations.d/. Using <b>--installation=default</b> is equivalent to using <b>--system</b>.</p>
<p><b>--arch=ARCH</b></p>
<p>List apps/runtimes for this architecture. See <b>flatpak --supported-arches</b> for architectures supported by the host.</p>
<p><b>-d</b>, <b>--show-details</b></p>
<p>Show origin, sizes and other extra information. Equivalent to <b>--columns=all</b>.</p>
<p><b>--app</b></p>
<p>List applications.</p>
<p><b>--runtime</b></p>
<p>List runtimes.</p>
<p><b>--all</b>, <b>-a</b></p>
<p>List all installed runtimes, including locale and debug extensions. These are hidden by default.</p>
<p><b>--app-runtime=RUNTIME</b></p>
<p>List applications that use the given runtime.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Print debug information during command processing.</p>
<p><b>--ostree-verbose</b></p>
<p>Print OSTree debug information during command processing.</p>
<p><b>--columns=FIELD,...</b></p>
<p>Specify what information to show about each ref. You can list multiple fields, or use this option multiple times.</p><p>Append :s[tart], :m[iddle], :e[nd] or :f[ull] to column names to change ellipsization.</p> <h2>FIELDS</h2>
<p>The following fields are understood by the <b>--columns</b> option:</p>
<p>name</p>
<p>Show the name</p>
<p>description</p>
<p>Show the description</p>
<p>application</p>
<p>Show the application or runtime ID</p>
<p>arch</p>
<p>Show the architecture</p>
<p>branch</p>
<p>Show the branch</p>
<p>runtime</p>
<p>Show the used runtime</p>
<p>version</p>
<p>Show the version</p>
<p>ref</p>
<p>Show the ref</p>
<p>origin</p>
<p>Show the origin remote</p>
<p>installation</p>
<p>Show the installation</p>
<p>active</p>
<p>Show the active commit</p>
<p>latest</p>
<p>Show the latest commit</p>
<p>size</p>
<p>Show the installed size</p>
<p>options</p>
<p>Show options</p>
<p>all</p>
<p>Show all columns</p>
<p>help</p>
<p>Show the list of available columns</p>
<p>Note that field names can be abbreviated to a unique prefix.</p> <h2>EXAMPLES</h2>
<p><b>$ flatpak --user --columns=app list</b></p>
 <pre><b>Application</b>
org.gnome.Builder
org.freedesktop.glxgears
org.gnome.MyApp
org.gnome.gedit</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-flatpak/">flatpak</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-install/">flatpak-install</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-update/">flatpak-update</a></b>(1)</p>
