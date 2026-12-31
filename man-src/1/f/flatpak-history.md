---

title: "flatpak-history(1)"
name: "flatpak-history"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-history/"
description: "flatpak-history – Show history"
---

<p>flatpak-history – Show history</p> <h2>SYNOPSIS</h2>
<pre><code>flatpak history [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p>Shows changes to the flatpak installations on the system. This includes installs, updates and removals of applications and runtimes.</p>
<p>By default, both per-user and system-wide installations are shown. Use the <b>--user</b>, <b>--installation</b> or <b>--system</b> options to change this.</p>
<p>The information for the history command is taken from the systemd journal, and can also be accessed using e.g. <b>journalctl MESSAGE_ID=c7b39b1e006b464599465e105b361485</b></p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show help options and exit.</p>
<p><b>-u</b>, <b>--user</b></p>
<p>Show changes to the user installation.</p>
<p><b>--system</b></p>
<p>Show changes to the default system-wide installation.</p>
<p><b>--installation=NAME</b></p>
<p>Show changes to the installation specified by NAME among those defined in /etc/flatpak/installations.d/. Using <b>--installation=default</b> is equivalent to using <b>--system</b>.</p>
<p><b>--since=TIME</b></p>
<p>Only show changes that are newer than the time specified by TIME.</p><p>TIME can be either an absolute time in a format like YYYY-MM-DD HH:MM:SS, or a relative time like &quot;2h&quot;, &quot;7days&quot;, &quot;4days 2hours&quot;.</p> <p><b>--until=TIME</b></p>
<p>Only show changes that are older than the time specified by TIME.</p>
<p><b>--reverse</b></p>
<p>Show newest entries first.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Print debug information during command processing.</p>
<p><b>--ostree-verbose</b></p>
<p>Print OSTree debug information during command processing.</p>
<p><b>--columns=FIELD,...</b></p>
<p>Specify what information to show about each ref. You can list multiple fields, or use this option multiple times.</p><p>Append :s[tart], :m[iddle], :e[nd] or :f[ull] to column names to change ellipsization.</p> <h2>FIELDS</h2>
<p>The following fields are understood by the <b>--columns</b> option:</p>
<p>time</p>
<p>Show when the change happened</p>
<p>change</p>
<p>Show the kind of change</p>
<p>ref</p>
<p>Show the ref</p>
<p>application</p>
<p>Show the application/runtime ID</p>
<p>arch</p>
<p>Show the architecture</p>
<p>branch</p>
<p>Show the branch</p>
<p>installation</p>
<p>Show the affected installation.</p><p>This will be either the ID of a Flatpak installation, or the path to a temporary OSTree repository.</p> <p>remote</p>
<p>Show the remote that is used.</p><p>This will be either the name of a configured remote, or the path to a temporary OSTree repository.</p> <p>old-commit</p>
<p>Show the previous commit. For pulls, this is the previous HEAD of the branch. For deploys, it is the previously active commit</p>
<p>commit</p>
<p>Show the current commit. For pulls, this is the HEAD of the branch. For deploys, it is the active commit</p>
<p>url</p>
<p>Show the remote url</p>
<p>user</p>
<p>Show the user doing the change.</p><p>If this is the system helper operating as root, also show which user triggered the change.</p> <p>tool</p>
<p>Show the tool that was used.</p><p>If this is the system helper, also show which tool was used to triggered the change.</p> <p>all</p>
<p>Show all columns</p>
<p>help</p>
<p>Show the list of available columns</p>
<p>Note that field names can be abbreviated to a unique prefix.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-flatpak/">flatpak</a></b>(1), <b><a href="/docs/linux/man/1-journalctl/">journalctl</a></b>(1)</p>
