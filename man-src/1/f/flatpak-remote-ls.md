---

title: "flatpak-remote-ls(1)"
name: "flatpak-remote-ls"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-remote-ls/"
description: "flatpak-remote-ls – Show available runtimes and applications"
---

<p>flatpak-remote-ls – Show available runtimes and applications</p> <h2>SYNOPSIS</h2>
<pre><code>flatpak remote-ls [OPTION...] [REMOTE]</code></pre><h2>DESCRIPTION</h2>
<p>Shows runtimes and applications that are available in the remote repository with the name REMOTE, or all remotes if one isn't specified. You can find all configured remote repositories with <b>flatpak remotes</b>.</p>
<p>REMOTE can be a file:// URI pointing to a local repository instead of a remote name.</p>
<p>Unless overridden with the <b>--system</b>, <b>--user</b>, or <b>--installation</b> options, this command uses either the default system-wide installation or the per-user one, depending on which has the specified REMOTE.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show help options and exit.</p>
<p><b>-u</b>, <b>--user</b></p>
<p>Use the per-user configuration.</p>
<p><b>--system</b></p>
<p>Use the default system-wide configuration.</p>
<p><b>--installation=NAME</b></p>
<p>Use a system-wide installation specified by NAME among those defined in /etc/flatpak/installations.d/. Using <b>--installation=default</b> is equivalent to using <b>--system</b>.</p>
<p><b>--cached</b></p>
<p>Prefer to use locally cached information if possible, even though it may be out of date. This is faster, but risks returning stale information.</p>
<p><b>-d</b>, <b>--show-details</b></p>
<p>Show arches, branches and commit ids, in addition to the names. Equivalent to <b>--columns=all</b>.</p>
<p><b>--runtime</b></p>
<p>Show only runtimes, omit applications.</p>
<p><b>--app</b></p>
<p>Show only applications, omit runtimes.</p>
<p><b>--all</b>, <b>-a</b></p>
<p>Show everything. By default locale and debug extensions as well as secondary arches when the primary arch is available are hidden.</p>
<p><b>--updates</b></p>
<p>Show only those which have updates available.</p>
<p><b>--arch=ARCH</b></p>
<p>Show only those matching the specified architecture. By default, only supported architectures are shown. Use <b>--arch=*</b> to show all architectures. See <b>flatpak --supported-arches</b> for architectures supported by the host.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Print debug information during command processing.</p>
<p><b>--ostree-verbose</b></p>
<p>Print OSTree debug information during command processing.</p>
<p><b>--app-runtime=RUNTIME</b></p>
<p>List applications that use the given runtime</p>
<p><b>--columns=FIELD,...</b></p>
<p>Specify what information to show about each ref. You can list multiple fields, or use this option multiple times.</p><p>Append :s[tart], :m[iddle], :e[nd] or :f[ull] to column names to change ellipsization.</p> <h2>FIELDS</h2>
<p>The following fields are understood by the <b>--columns</b> option:</p>
<p>name</p>
<p>Show the name</p>
<p>description</p>
<p>Show the application description</p>
<p>application</p>
<p>Show the application or runtime ID</p>
<p>arch</p>
<p>Show the arch</p>
<p>branch</p>
<p>Show the branch</p>
<p>version</p>
<p>Show the version</p>
<p>ref</p>
<p>Show the ref</p>
<p>origin</p>
<p>Show the origin remote</p>
<p>commit</p>
<p>Show the active commit</p>
<p>runtime</p>
<p>Show the used runtime</p>
<p>installed-size</p>
<p>Show the installed size</p>
<p>download-size</p>
<p>Show the download size</p>
<p>options</p>
<p>Show options</p>
<p>all</p>
<p>Show all columns</p>
<p>help</p>
<p>Show the list of available columns</p>
<p>Note that field names can be abbreviated to a unique prefix.</p> <h2>EXAMPLES</h2>
<p><b>$ flatpak --user remote-ls --app testrepo</b></p>
 <pre>Ref
org.gnome.Builder
org.freedesktop.glxgears</pre> <p><b>$ flatpak remote-ls file:///run/media/mwleeds/d4d37026-cde2-4e5e-8bcc-d23ebbf231f9/.ostree/repo</b></p>
 <pre>Ref
org.kde.Khangman</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-flatpak/">flatpak</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-remotes/">flatpak-remotes</a></b>(1)</p>
