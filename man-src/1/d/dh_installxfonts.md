---

title: "dh_installxfonts(1)"
name: "dh_installxfonts"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_installxfonts/"
description: "dh_installxfonts – register X fonts"
---

<p>dh_installxfonts – register X fonts</p> <h2>SYNOPSIS</h2>
<pre><code>dh_installxfonts [debhelper options]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_installxfonts</b> is a debhelper program that is responsible for registering X fonts, so their corresponding <i>fonts.dir</i>, <i>fonts.alias</i>, and <i>fonts.scale</i> be rebuilt properly at install time.</p>
<p>Before calling this program, you should have installed any X fonts provided by your package into the appropriate location in the package build directory, and if you have <i>fonts.alias</i> or <i>fonts.scale</i> files, you should install them into the correct location under <i>etc/X11/fonts</i> in your package build directory.</p>
<p>Your package should depend on <b>xfonts-utils</b> so that the <b>update-fonts-</b><i>*</i> commands are available. (This program adds that dependency to <b>${misc:Depends}</b>.)</p>
<p>This program automatically generates the <i>postinst</i> and <i>postrm</i> commands needed to register X fonts. These commands are inserted into the maintainer scripts by <b>dh_installdeb</b>. See <b><a href="/docs/linux/man/1-dh_installdeb/">dh_installdeb</a></b>(1) for an explanation of how this works.</p> <h2>NOTES</h2>
<p>See <b><a href="/docs/linux/man/8-update-fonts-alias/">update-fonts-alias</a></b>(8), <b><a href="/docs/linux/man/8-update-fonts-scale/">update-fonts-scale</a></b>(8), and <b><a href="/docs/linux/man/8-update-fonts-dir/">update-fonts-dir</a></b>(8) for more information about X font installation.</p>
<p>See Debian policy, section 11.8.5. for details about doing fonts the Debian way.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of debhelper.</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joeyh@debian.org&gt;</p>
