---

title: "debconf-loadtemplate(1)"
name: "debconf-loadtemplate"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debconf-loadtemplate/"
description: "debconf-loadtemplate – load template file into debconf database"
---

<p>debconf-loadtemplate – load template file into debconf database</p> <h2>SYNOPSIS</h2>
<pre><code> debconf-loadtemplate owner file [file ..]</code></pre><h2>DESCRIPTION</h2>
<p>Loads one or more template files into the debconf database. The first parameter specifies the owner of the templates (typically, the owner is the name of a debian package). The remaining parameters are template files to load.</p> <h2>WARNING</h2>
<p>This program should never be used from a maintainer script of a package that uses debconf! It may however, be useful in debugging, or to seed the debconf database.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-debconf-communicate/">debconf-communicate</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joeyh@debian.org&gt;</p>
