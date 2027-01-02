---
title: "pkg-php-tools(7)"
name: "pkg-php-tools"
section: "7"
letter: "p"
url: "/docs/linux/man/7-pkg-php-tools/"
description: "pkg-php-tools – debhelper tool suite for PHP PEAR and Composer packages"
---

<p>pkg-php-tools – debhelper tool suite for PHP PEAR and Composer packages</p> <h2>DESCRIPTION</h2>
<p>For a quick start, read <i>/usr/share/doc/pkg-php-tools/README.PEAR</i> or <i>/usr/share/doc/pkg-php-tools/README.Composer</i>.</p>
<p><b>dh_phppear</b>(1) is a debhelper program that is responsible for generating the <b>${phppear:*}</b> substitutions and adding them to substvars files. See the corresponding manpage.</p>
<p><b>dh_phpcomposer</b>(1) is a debhelper program that is responsible for generating the <b>${phpcomposer:*}</b> substitutions and adding them to substvars files. See the corresponding manpage.</p>
<p><i>Debian::Debhelper::Buildsystem::phppear</i> is an additional build system targeted at PHP PEAR packages (with a <i>package.xml</i> or <i>package2.xml</i> file).</p>
<p>Please note that this tool suite is not part of debhelper.</p> <h2>SEE ALSO</h2>
<p><b>dh_phpcomposer</b>(1), <b>dh_phppear</b>(1), <b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7), <i>/usr/share/doc/pkg-php-tools/README.Composer</i>, <i>/usr/share/doc/pkg-php-tools/README.PEAR</i></p> <h2>AUTHOR</h2>
<p>Mathieu Parent &lt;sathieu@debian.org&gt;</p>
