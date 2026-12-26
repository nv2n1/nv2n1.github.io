---

title: "dh_icons(1)"
name: "dh_icons"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_icons/"
description: "dh_icons – Update caches of Freedesktop icons"
---

<p>dh_icons – Update caches of Freedesktop icons</p> <h2>SYNOPSIS</h2>
<pre><code>dh_icons [debhelper options] [-n]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_icons</b> is a debhelper program that updates caches of Freedesktop icons when needed, using the <b>update-icon-caches</b> program provided by GTK+2.12. Currently this program does not handle installation of the files, though it may do so at a later date, so should be run after icons are installed in the package build directories.</p>
<p>It takes care of adding maintainer script fragments to call <b>update-icon-caches</b> for icon directories. (This is not done for gnome and hicolor icons, as those are handled by triggers.) These commands are inserted into the maintainer scripts by <b><a href="/docs/linux/man/1-dh_installdeb/">dh_installdeb</a></b>(1).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b>, <b>--no-scripts</b></dt> 
<dd>Do not modify maintainer scripts.</dd>
</dl> <h2>SEE ALSO</h2>
<p>debhelper</p>
<p>This program is a part of debhelper.</p> <h2>AUTHOR</h2>
<p>Ross Burton &lt;ross@burtonini.com&gt; Jordi Mallach &lt;jordi@debian.org&gt; Josselin Mouette &lt;joss@debian.org&gt;</p>
