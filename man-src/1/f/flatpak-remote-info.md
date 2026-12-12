---

title: "flatpak-remote-info(1)"
name: "flatpak-remote-info"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-remote-info/"
description: "flatpak-remote-info – Show information about an application or runtime in a remote"
---

<p> flatpak-remote-info &#8211; Show information about an application or runtime in a remote </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>flatpak remote-info</code> [OPTION&#8230;] REMOTE REF</dt></dl>
<h2>DESCRIPTION</h2>
<dd>Shows information about the runtime or application REF from the remote repository with the name REMOTE. You can find all configured remote repositories with flatpak remotes. </dd>
<p> By default, the output is formatted in a friendly format. If you specify one of the <code>--show-&#8230;</code> options, the output is instead formatted in a machine-readable format. </p>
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
<dd> Prefer to use locally cached information if possible, even though it may be out of date. This is faster, but risks returning stale information. Also, some information is not cached so will not be available.</dd></dl>
<p> <code>--runtime</code></p>
<dl>
<dd> Assume that REF is a runtime if not explicitly specified.</dd></dl>
<p> <code>--app</code></p>
<dl>
<dd> Assume that REF is an app if not explicitly specified.</dd></dl>
<p> <code>--arch=ARCH</code></p>
<dl>
<dd> The default architecture to look for, if not given explicitly in the REF. See <code>flatpak --supported-arches</code> for architectures supported by the host.</dd></dl>
<p> <code>--commit=COMMIT</code></p>
<dl>
<dd> Show information about the specific commit, rather than the latest version.</dd></dl>
<p> <code>--log</code></p>
<dl>
<dd> Display a log of previous versions.</dd></dl>
<p> <code>-r</code>, <code>--show-ref</code></p>
<dl>
<dd> Show the matched ref.</dd></dl>
<p> <code>-c</code>, <code>--show-commit</code></p>
<dl>
<dd> Show the commit id.</dd></dl>
<p> <code>-p</code>, <code>--show-parent</code></p>
<dl>
<dd> Show the parent commit id.</dd></dl>
<p> <code>-m</code>, <code>--show-metadata</code></p>
<dl>
<dd> Show the metadata.</dd></dl>
<p> <code>-v</code>, <code>--verbose</code></p>
<dl>
<dd> Print debug information during command processing.</dd></dl>
<p> <code>--ostree-verbose</code></p>
<dl>
<dd> Print OSTree debug information during command processing.</dd></dl>
<h2>EXAMPLES</h2>
<p> <code>$ flatpak --user remote-info flathub org.gnome.gedit</code> </p>
<dl>
<dd>
<pre>
Ref: app/org.gnome.gedit/x86_64/stable
ID: org.gnome.gedit
Arch: x86_64
Branch: stable
Date: 2017-07-31 16:05:22 +0000
Subject: Build org.gnome.gedit at 3ec291fc1ce4d78220527fa79576f4cc1481ebe5
Commit: 3de7e9dde3bb8382aad9dfbbff20eccd9bf2100bc1887a3619ec0372e8066bf7
Parent: -
Download size: 3,4 MB
Installed size: 11,1 MB
Runtime: org.gnome.Platform/x86_64/3.24
</pre>
</dd></dl>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-flatpak/">flatpak</a></code>(1), <code><a href="/docs/linux/man/1-flatpak-remotes/">flatpak-remotes</a></code>(1) <code><a href="/docs/linux/man/1-flatpak-remote-ls/">flatpak-remote-ls</a></code>(1) </p>
