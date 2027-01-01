---
title: "update-canna-dics_dir(8)"
name: "update-canna-dics_dir"
section: "8"
letter: "u"
url: "/docs/linux/man/8-update-canna-dics_dir/"
description: "update-canna-dics_dir – compile dics.dir file"
---

<p>update-canna-dics_dir – compile dics.dir file</p>  <h2>DESCRIPTION</h2>
<p><b>update-canna-dics_dir</b> assembles a <i>dics.dir</i> file in the Canna dictionary using one or more alias files found in a subdirectory of <i>/etc/X11/fonts/</i>. It is typically invoked only from the post-installation and post-removal scripts of a <i>package</i> containing fonts (that provide aliases for their names) for the X Window System, but may be invoked at any time to reconstruct <i>fonts.alias</i> files. For each <i>directory</i>, which is either an absolute path to an X font directory or (preferably) simply the last component of its path (such as &quot;75dpi&quot; or &quot;misc&quot;), <b>update-canna-dics_dir</b> will assemble <i>/usr/lib/X11/fonts/</i>directory<i>/fonts.alias</i> from the files found in <i>/etc/X11/fonts/</i>directory<i>/</i>package<i>.alias</i>.</p>
<p>This enables multiple packages to provide aliases for fonts in the same directory. No font package actually provides the <i>fonts.alias</i> file in the X font directory itself, so there is no danger of overwriting one package's aliases with those of another.</p>
<p>For instance, the two packages &quot;xfonts-base&quot; and &quot;xfonts-cjk&quot; may both install fonts into the directory <i>/usr/lib/X11/fonts/misc</i>. They each place their <i>fonts.alias</i> files in <i>/etc/X11/fonts/misc/xfonts-base.alias</i> and <i>/etc/X11/fonts/misc/xfonts-cjk.alias</i> (respectively). <b>update-canna-dics_dir</b> concatenates these two files (as well as any others that match <i>/etc/X11/fonts/misc/*.alias</i>) into <i>/usr/lib/X11/fonts/misc/fonts.alias</i>.</p>
<p>The format for <i>fonts.alias</i> files is given in the <b><a href="/docs/linux/man/1-mkfontdir/">mkfontdir</a></b>(1) manual page.</p>
<p>An example of how to use <b>update-canna-dics_dir</b> in package maintainer scripts is provided in the Debian Policy Manual.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mkfontdir/">mkfontdir</a></b>(1)</p> <h2>DIAGNOSTICS</h2>
<p><b>update-canna-dics_dir</b> exits with status 1 if its arguments are absent or invalid.</p> <h2>BUGS</h2>
<p>See &lt;http://bugs.debian.org/canna&gt;. If you wish to report a bug in <b>update-canna-dics_dir</b>, please see <i>/usr/share/doc/debian/bug-reporting.txt</i>, the <b>bug</b>(1) command, or the <b>reportbug</b>(1) command.</p> <h2>AUTHOR</h2>
<p><b>update-canna-dics_dir</b> is written and copyrighted by ISHIKAWA Mutsumi. It is licensed under the GNU GPL, version 2.</p>
