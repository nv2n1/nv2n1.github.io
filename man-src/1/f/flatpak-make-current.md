---

title: "flatpak-make-current(1)"
name: "flatpak-make-current"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-make-current/"
description: "flatpak-make-current – Make a specific version of an app current"
---

<p>flatpak-make-current – Make a specific version of an app current</p> <h2>SYNOPSIS</h2>
<pre><code>flatpak make-current [OPTION...] APP BRANCH</code></pre><h2>DESCRIPTION</h2>
<p>Makes a particular branch of an application current. Only the current branch of an app has its exported files (such as desktop files and icons) made visible to the host.</p>
<p>When a new branch is installed it will automatically be made current, so this command is often not needed.</p>
<p>Unless overridden with the <b>--user</b> or <b>--installation</b> options, this command changes the default system-wide installation.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show help options and exit.</p>
<p><b>-u</b>, <b>--user</b></p>
<p>Update a per-user installation.</p>
<p><b>--system</b></p>
<p>Update the default system-wide installation.</p>
<p><b>--installation=NAME</b></p>
<p>Updates a system-wide installation specified by NAME among those defined in /etc/flatpak/installations.d/. Using <b>--installation=default</b> is equivalent to using <b>--system</b>.</p>
<p><b>--arch=ARCH</b></p>
<p>The architecture to make current for. See <b>flatpak --supported-arches</b> for architectures supported by the host.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Print debug information during command processing.</p>
<p><b>--ostree-verbose</b></p>
<p>Print OSTree debug information during command processing.</p> <h2>EXAMPLES</h2>
<p><b>$ flatpak --user make-current org.gnome.gedit 3.14</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-flatpak/">flatpak</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-install/">flatpak-install</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-list/">flatpak-list</a></b>(1)</p>
