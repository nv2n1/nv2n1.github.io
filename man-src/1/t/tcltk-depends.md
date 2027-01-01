---
title: "tcltk-depends(1)"
name: "tcltk-depends"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tcltk-depends/"
description: "tcltk-depends – calculates Tcl/Tk dependencies"
---

<p>tcltk-depends – calculates Tcl/Tk dependencies</p>
 <h2>SYNOPSIS</h2>
<pre><code>tcltk-depends [debhelper options]</code></pre><h2>DESCRIPTION</h2>
<p>tcltk-depends is a debhelper-like program which is responsible for generating the ${libtclXY:Depends}, ${libtkXY:Depends}, ${libtcl:Depends}, ${libtk:Depends}, ${tclXY:Depends}, ${tkXY:Depends}, ${tcl:Depends} and ${tk:Depends} substitution variables and adding them to substvars files.</p>
<p>If you use this program, your package must build-depend on tcl-dev or tk-dev. If you use ${tclXY:Depends} or ${tkXY:Depends} variables, your package must build-depend on tcl-dev (&gt;= 8.6.0+7) or tk-dev (&gt;= 8.6.0+7). If you use ${libtclXY:Depends}, ${libtkXY:Depends}, ${libtcl:Depends} or {libtk:Depends} variables, your package must build-depend on tcl-dev (&gt;= 8.6.0+9) or tk-dev (&gt;= 8.6.0+9).</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/7-debhelper/">debhelper</a></i>(7), /usr/share/doc/tcl-doc/tcltk-policy.txt.gz</p>
<p>This program is not a part of debhelper.</p>
 <h2>AUTHOR</h2>
<p>Sergei Golovan &lt;sgolovan@debian.org&gt;</p>
