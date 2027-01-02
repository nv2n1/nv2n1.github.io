---
title: "acr-wrap(1)"
name: "acr-wrap"
section: "1"
letter: "a"
url: "/docs/linux/man/1-acr-wrap/"
description: "acr-wrap – compile meson wrap files into makefiles"
---

<p><code>acr-wrap</code> – compile meson wrap files into makefiles</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>acr-wrap</code></td> <td>[<var>configure-script</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>acr-wrap is script that generates a makefile from a meson wrap file.</p>
<p>This way it is possible to use meson subprojects without depending on meson to work. Reducing maintenance costs when multiple build systems are in use, but also enabling make-based projects to use a cleaner syntax for external source projects.</p> <h2>SEE ALSO</h2>
<p>amr(1) acr(1) acr-cat(1) configure.acr(5)</p> <h2>AUTHOR</h2>
<p>Written by pancake &lt;pancake@nopcode.org&gt;</p>
