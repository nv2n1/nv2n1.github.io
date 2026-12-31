---

title: "flatpak-search(1)"
name: "flatpak-search"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-search/"
description: "flatpak-search – Search for applications and runtimes"
---

<p>flatpak-search – Search for applications and runtimes</p> <h2>SYNOPSIS</h2>
<pre><code>flatpak search TEXT</code></pre><h2>DESCRIPTION</h2>
<p>Searches for applications and runtimes matching TEXT. Note that this uses appstream data that can be updated with the <b>flatpak update</b> command. The appstream data is updated automatically only if it's at least a day old.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-u</b>, <b>--user</b></p>
<p>Only search through remotes in the per-user installation.</p>
<p><b>--system</b></p>
<p>Only search through remotes in the default system-wide installation.</p>
<p><b>--installation=NAME</b></p>
<p>Show a system-wide installation by NAME among those defined in /etc/flatpak/installations.d/. Using <b>--installation=default</b> is equivalent to using <b>--system</b>.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show help options and exit.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Print debug information during command processing.</p>
<p><b>--ostree-verbose</b></p>
<p>Print OSTree debug information during command processing.</p>
<p><b>--columns=FIELD,...</b></p>
<p>Specify what information to show about each result. You can list multiple fields, or use this option multiple times.</p><p>Append :s[tart], :m[iddle], :e[nd] or :f[ull] to column names to change ellipsization.</p> <h2>FIELDS</h2>
<p>The following fields are understood by the <b>--columns</b> option:</p>
<p>name</p>
<p>Show the name</p>
<p>description</p>
<p>Show the description</p>
<p>application</p>
<p>Show the application ID</p>
<p>version</p>
<p>Show the version</p>
<p>branch</p>
<p>Show the branch</p>
<p>remotes</p>
<p>Show the remotes</p>
<p>all</p>
<p>Show all columns</p>
<p>help</p>
<p>Show the list of available columns</p>
<p>Note that field names can be abbreviated to a unique prefix.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-flatpak/">flatpak</a></b>(1)</p>
