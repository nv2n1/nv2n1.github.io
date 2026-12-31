---

title: "flatpak-remote-info(1)"
name: "flatpak-remote-info"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-remote-info/"
description: "flatpak-remote-info – Show information about an application or runtime in a remote"
---

<p>flatpak-remote-info – Show information about an application or runtime in a remote</p> <h2>SYNOPSIS</h2>
<pre><code>flatpak remote-info [OPTION...] REMOTE REF</code></pre><h2>DESCRIPTION</h2>
<p>Shows information about the runtime or application REF from the remote repository with the name REMOTE. You can find all configured remote repositories with flatpak remotes.</p>
<p>By default, the output is formatted in a friendly format. If you specify one of the <b>--show-...</b> options, the output is instead formatted in a machine-readable format.</p>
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
<p>Prefer to use locally cached information if possible, even though it may be out of date. This is faster, but risks returning stale information. Also, some information is not cached so will not be available.</p>
<p><b>--runtime</b></p>
<p>Assume that REF is a runtime if not explicitly specified.</p>
<p><b>--app</b></p>
<p>Assume that REF is an app if not explicitly specified.</p>
<p><b>--arch=ARCH</b></p>
<p>The default architecture to look for, if not given explicitly in the REF. See <b>flatpak --supported-arches</b> for architectures supported by the host.</p>
<p><b>--commit=COMMIT</b></p>
<p>Show information about the specific commit, rather than the latest version.</p>
<p><b>--log</b></p>
<p>Display a log of previous versions.</p>
<p><b>-r</b>, <b>--show-ref</b></p>
<p>Show the matched ref.</p>
<p><b>-c</b>, <b>--show-commit</b></p>
<p>Show the commit id.</p>
<p><b>-p</b>, <b>--show-parent</b></p>
<p>Show the parent commit id.</p>
<p><b>-m</b>, <b>--show-metadata</b></p>
<p>Show the metadata.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Print debug information during command processing.</p>
<p><b>--ostree-verbose</b></p>
<p>Print OSTree debug information during command processing.</p> <h2>EXAMPLES</h2>
<p><b>$ flatpak --user remote-info flathub org.gnome.gedit</b></p>
 <pre>Ref: app/org.gnome.gedit/x86_64/stable
ID: org.gnome.gedit
Arch: x86_64
Branch: stable
Date: 2017-07-31 16:05:22 +0000
Subject: Build org.gnome.gedit at 3ec291fc1ce4d78220527fa79576f4cc1481ebe5
Commit: 3de7e9dde3bb8382aad9dfbbff20eccd9bf2100bc1887a3619ec0372e8066bf7
Parent: -
Download size: 3,4 MB
Installed size: 11,1 MB
Runtime: org.gnome.Platform/x86_64/3.24</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-flatpak/">flatpak</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-remotes/">flatpak-remotes</a></b>(1) <b><a href="/docs/linux/man/1-flatpak-remote-ls/">flatpak-remote-ls</a></b>(1)</p>
