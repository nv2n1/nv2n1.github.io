---

title: "flatpak-info(1)"
name: "flatpak-info"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-info/"
description: "flatpak-info – Show information about an installed application or runtime"
---

<p> flatpak-info &#8211; Show information about an installed application or runtime </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>flatpak info</code> [OPTION&#8230;] NAME [BRANCH]</dt></dl>
<h2>DESCRIPTION</h2>
<dd>Show info about an installed application or runtime. </dd>
<p> By default, the output is formatted in a friendly format. If you specify any of the <code>--show-&#8230;</code> or <code>--file-access</code> options, the output is instead formatted in a machine-readable format. </p>
<p> By default, both per-user and system-wide installations are queried. Use the <code>--user</code>, <code>--system</code> or <code>--installation</code> options to change this.</p>
<h2>OPTIONS</h2>
<p> The following options are understood: </p>
<p> <code>-h</code>, <code>--help</code></p>
<dl>
<dd> Show help options and exit.</dd></dl>
<p> <code>--user</code></p>
<dl>
<dd> Query per-user installations.</dd></dl>
<p> <code>--system</code></p>
<dl>
<dd> Query the default system-wide installation.</dd></dl>
<p> <code>--installation=NAME</code></p>
<dl>
<dd> Query a system-wide installation by NAME among those defined in /etc/flatpak/installations.d/. Using <code>--installation=default</code> is equivalent to using <code>--system</code>.</dd></dl>
<p> <code>--arch=ARCH</code></p>
<dl>
<dd> Query for this architecture. See <code>flatpak --supported-arches</code> for architectures supported by the host.</dd></dl>
<p> <code>-r</code>, <code>--show-ref</code></p>
<dl>
<dd> Show the installed ref.</dd></dl>
<p> <code>-o</code>, <code>--show-origin</code></p>
<dl>
<dd> Show the remote the ref is installed from.</dd></dl>
<p> <code>-c</code>, <code>--show-commit</code></p>
<dl>
<dd> Show the installed commit id.</dd></dl>
<p> <code>-s</code>, <code>--show-size</code></p>
<dl>
<dd> Show the installed size.</dd></dl>
<p> <code>-m</code>, <code>--show-metadata</code></p>
<dl>
<dd> Show the metadata.</dd></dl>
<p> <code>--show-runtime</code></p>
<dl>
<dd> Show the runtime.</dd></dl>
<p> <code>--show-sdk</code></p>
<dl>
<dd> Show the SDK.</dd></dl>
<p> <code>-M</code>, <code>--show-permissions</code></p>
<dl>
<dd> Show the permissions.</dd></dl>
<p> <code>--file-access=PATH</code></p>
<dl>
<dd> Show the level of access to the given path.</dd></dl>
<p> <code>-e</code>, <code>--show-extensions</code></p>
<dl>
<dd> Show the matching extensions.</dd></dl>
<p> <code>-v</code>, <code>--verbose</code></p>
<dl>
<dd> Print debug information during command processing.</dd></dl>
<p> <code>--ostree-verbose</code></p>
<dl>
<dd> Print OSTree debug information during command processing.</dd></dl>
<h2>EXAMPLES</h2>
<p> <code>$ flatpak info org.gnome.Builder//master</code> </p>
<p> <code>$ tree `flatpak info -l org.gnome.Builder//master`/files</code></p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-flatpak/">flatpak</a></code>(1), <code><a href="/docs/linux/man/1-flatpak-install/">flatpak-install</a></code>(1), <code><a href="/docs/linux/man/1-flatpak-update/">flatpak-update</a></code>(1) </p>
