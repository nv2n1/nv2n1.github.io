---

title: "flatpak-remote-ls(1)"
name: "flatpak-remote-ls"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-remote-ls/"
description: "flatpak-remote-ls – Show available runtimes and applications"
---

<p> flatpak-remote-ls &#8211; Show available runtimes and applications </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>flatpak remote-ls</code> [OPTION&#8230;] [REMOTE]</dt></dl>
<h2>DESCRIPTION</h2>
<dd>Shows runtimes and applications that are available in the remote repository with the name REMOTE, or all remotes if one isn&#8217;t specified. You can find all configured remote repositories with <code>flatpak remotes</code>. </dd>
<p> REMOTE can be a file:// URI pointing to a local repository instead of a remote name. </p>
<p> Unless overridden with the <code>--system</code>, <code>--user</code>, or <code>--installation</code> options, this command uses either the default system-wide installation or the per-user one, depending on which has the specified REMOTE.</p>
<h2>OPTIONS</h2>
<p> The following options are understood: </p>
<p> <code>-h</code>, <code>--help</code></p>
<dl>
<dd> Show help options and exit.</dd></dl>
<p> <code>--user</code></p>
<dl>
<dd> Use the per-user configuration.</dd></dl>
<p> <code>--system</code></p>
<dl>
<dd> Use the default system-wide configuration.</dd></dl>
<p> <code>--installation=NAME</code></p>
<dl>
<dd> Use a system-wide installation specified by NAME among those defined in /etc/flatpak/installations.d/. Using <code>--installation=default</code> is equivalent to using <code>--system</code>.</dd></dl>
<p> <code>--cached</code></p>
<dl>
<dd> Prefer to use locally cached information if possible, even though it may be out of date. This is faster, but risks returning stale information.</dd></dl>
<p> <code>-d</code>, <code>--show-details</code></p>
<dl>
<dd> Show arches, branches and commit ids, in addition to the names. Equivalent to <code>--columns=all</code>.</dd></dl>
<p> <code>--runtime</code></p>
<dl>
<dd> Show only runtimes, omit applications.</dd></dl>
<p> <code>--app</code></p>
<dl>
<dd> Show only applications, omit runtimes.</dd></dl>
<p> <code>--all</code>, <code>-a</code></p>
<dl>
<dd> Show everything. By default locale and debug extensions as well as secondary arches when the primary arch is available are hidden.</dd></dl>
<p> <code>--updates</code></p>
<dl>
<dd> Show only those which have updates available.</dd></dl>
<p> <code>--arch=ARCH</code></p>
<dl>
<dd> Show only those matching the specified architecture. By default, only supported architectures are shown. Use <code>--arch=*</code> to show all architectures. See <code>flatpak --supported-arches</code> for architectures supported by the host.</dd></dl>
<p> <code>-v</code>, <code>--verbose</code></p>
<dl>
<dd> Print debug information during command processing.</dd></dl>
<p> <code>--ostree-verbose</code></p>
<dl>
<dd> Print OSTree debug information during command processing.</dd></dl>
<p> <code>--app-runtime=RUNTIME</code></p>
<dl>
<dd> List applications that use the given runtime</dd></dl>
<p> <code>--columns=FIELD,&#8230;</code></p>
<dl>
<dd> Specify what information to show about each ref. You can list multiple fields, or use this option multiple times. </dd>
<p> Append :s[tart], :m[iddle], :e[nd] or :f[ull] to column names to change ellipsization.</dl>
<h2>FIELDS</h2>
<p> The following fields are understood by the <code>--columns</code> option: </p>
<p> name</p>
<dl>
<dd> Show the name</dd></dl>
<p> description</p>
<dl>
<dd> Show the application description</dd></dl>
<p> application</p>
<dl>
<dd> Show the application ID</dd></dl>
<p> arch</p>
<dl>
<dd> Show the arch</dd></dl>
<p> branch</p>
<dl>
<dd> Show the branch</dd></dl>
<p> version</p>
<dl>
<dd> Show the version</dd></dl>
<p> ref</p>
<dl>
<dd> Show the ref</dd></dl>
<p> origin</p>
<dl>
<dd> Show the origin remote</dd></dl>
<p> commit</p>
<dl>
<dd> Show the active commit</dd></dl>
<p> installed-size</p>
<dl>
<dd> Show the installed size</dd></dl>
<p> download-size</p>
<dl>
<dd> Show the download size</dd></dl>
<p> options</p>
<dl>
<dd> Show options</dd></dl>
<p> all</p>
<dl>
<dd> Show all columns</dd></dl>
<p> help</p>
<dl>
<dd> Show the list of available columns</dd></dl>
<p> Note that field names can be abbreviated to a unique prefix.</p>
<h2>EXAMPLES</h2>
<p> <code>$ flatpak --user remote-ls --app testrepo</code> </p>
<dl>
<dd>
<pre>
Ref
org.gnome.Builder
org.freedesktop.glxgears
</pre>
</dd></dl>
<p> <code>$ flatpak remote-ls file:///run/media/mwleeds/d4d37026-cde2-4e5e-8bcc-d23ebbf231f9/.ostree/repo</code> </p>
<dl>
<dd>
<pre>
Ref
org.kde.Khangman
</pre>
</dd></dl>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-flatpak/">flatpak</a></code>(1), <code><a href="/docs/linux/man/1-flatpak-remotes/">flatpak-remotes</a></code>(1) </p>
