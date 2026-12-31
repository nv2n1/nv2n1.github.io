---

title: "gnome-software(1)"
name: "gnome-software"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnome-software/"
description: "gnome-software – Install and update apps"
---

<p>gnome-software – Install and update apps</p> <h2>SYNOPSIS</h2>
<pre><code>gnome-software [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p><b>gnome-software</b> allows you to add and remove apps and update your system.</p> <h2>OPTIONS</h2>
<p><b>--mode</b>=<i>MODE</i></p>
<p>Start gnome-software in the given mode. <i>MODE</i> can be updates, updated, installed or overview. The default mode is overview.</p>
<p><b>--search</b>=<i>SEARCH</i></p>
<p>Search for apps.</p>
<p><b>--details</b>=<i>ID</i></p>
<p>Show app details (using app ID).</p>
<p><b>--details-pkg</b>=<i>PKGNAME</i></p>
<p>Show app details (using package name).</p>
<p><b>--install</b>=<i>ID</i></p>
<p>Install the app (using app ID).</p>
<p><b>--uninstall</b>=<i>ID</i></p>
<p>Uninstall the app (using app ID).</p>
<p><b>--local-filename</b>=<i>FILENAME</i></p>
<p>Open a local package file.</p>
<p><b>--interaction</b>=<i>INTERACTION</i></p>
<p>The kind of interaction expected for this action: either none, notify, or full.</p>
<p><b>--show-metainfo</b>=<i>FILENAME</i></p>
<p>Show a local metainfo or appdata file.</p>
<p><b>--verbose</b></p>
<p>Enable verbose debugging output (from the running instance, if already running).</p>
<p><b>--autoupdate</b></p>
<p>Install any pending updates in the background.</p>
<p><b>--prefs</b></p>
<p>Show preferences.</p>
<p><b>--quit</b></p>
<p>Quit the running instance.</p>
<p><b>--prefer-local</b></p>
<p>Prefer local file sources to AppStream.</p>
<p><b>--version</b></p>
<p>Print version and exit.</p>
<p><b>-?</b>, <b>--help</b></p>
<p>Display help and exit.</p>
<p>Other standard GNOME options not listed here are also supported.</p> <h2>BUGS</h2>
<p>The bug tracker can be reached by visiting the website <b>https://gitlab.gnome.org/GNOME/gnome-software/issues</b>.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Richard Hughes &lt;richard@hughsie.com&gt;.</p>
