---

title: "flatpak-remotes(1)"
name: "flatpak-remotes"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-remotes/"
description: "flatpak-remotes – List remote repositories"
---

<p>flatpak-remotes – List remote repositories</p> <h2>SYNOPSIS</h2>
<pre><code>flatpak remotes [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p>Lists the known remote repositories, in priority order.</p>
<p>By default, both per-user and system-wide installations are shown. Use the <b>--user</b>, <b>--system</b> or <b>--installation</b> options to change this.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show help options and exit.</p>
<p><b>-u</b>, <b>--user</b></p>
<p>Show the per-user configuration.</p>
<p><b>--system</b></p>
<p>Show the default system-wide configuration.</p>
<p><b>--installation=NAME</b></p>
<p>Show a system-wide installation by NAME among those defined in /etc/flatpak/installations.d/. Using <b>--installation=default</b> is equivalent to using <b>--system</b>.</p>
<p><b>-d</b>, <b>--show-details</b></p>
<p>Show more information for each repository in addition to the name. Equivalent to <b>--columns=all</b>.</p>
<p><b>--show-disabled</b></p>
<p>Show disabled repos.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Print debug information during command processing.</p>
<p><b>--ostree-verbose</b></p>
<p>Print OSTree debug information during command processing.</p>
<p><b>--columns=FIELD,...</b></p>
<p>Specify what information to show about each ref. You can list multiple fields, or use this option multiple times.</p><p>Append :s[tart], :m[iddle], :e[nd] or :f[ull] to column names to change ellipsization.</p> <h2>FIELDS</h2>
<p>The following fields are understood by the <b>--columns</b> option:</p>
<p>name</p>
<p>Show the name of the remote</p>
<p>title</p>
<p>Show the title of the remote</p>
<p>url</p>
<p>Show the URL of the remote</p>
<p>filter</p>
<p>Show the path to the client-side filter of the remote.</p>
<p>collection</p>
<p>Show the collection ID of the remote</p>
<p>priority</p>
<p>Show the priority of the remote</p>
<p>options</p>
<p>Show options</p>
<p>comment</p>
<p>Show comment</p>
<p>description</p>
<p>Show description</p>
<p>homepage</p>
<p>Show homepage</p>
<p>icon</p>
<p>Show icon</p>
<p>all</p>
<p>Show all columns</p>
<p>help</p>
<p>Show the list of available columns</p>
<p>Note that field names can be abbreviated to a unique prefix.</p> <h2>EXAMPLES</h2>
<p><b>$ flatpak remotes --user --show-details</b></p>
 <pre>testrepo	Test Repository	 http://209.132.179.91/repo/ no-gpg-verify</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-flatpak/">flatpak</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-remote-add/">flatpak-remote-add</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-remote-delete/">flatpak-remote-delete</a></b>(1)</p>
