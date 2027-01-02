---
title: "dzfgrep(1)"
name: "dzfgrep"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dzfgrep/"
description: "dgrep, degrep, dfgrep, dzgrep – grep through files belonging to an installed Debian package"
---

<p>dgrep, degrep, dfgrep, dzgrep -- grep through files belonging to an installed Debian package</p> <h2>SYNOPSIS</h2>
<p>dgrep [most grep options] pattern package...</p><p>dgrep --help</p><h2>DESCRIPTION</h2>
<p><b>dgrep</b> invokes <b><a href="/docs/linux/man/1-grep/">grep</a></b>(1) on each file in one or more installed Debian packages.</p>
<p>It passes the <i>package</i> argument(s) to <b>dglob</b>(1) to retrieve a list of files in those packages. It uses dglob's substring pattern matching for the package names.</p>
<p>If <b>dgrep</b> is invoked as <b>degrep</b>, <b>dfgrep</b> or <b>dzgrep</b>, etc. then <b><a href="/docs/linux/man/1-grep/">grep</a></b>(1) with option &quot;-E&quot; or &quot;-F&quot; respectively the command <b><a href="/docs/linux/man/1-zgrep/">zgrep</a></b>(1) is used instead of <b><a href="/docs/linux/man/1-grep/">grep</a></b>(1).</p> <h2>OPTIONS</h2>
<p><b>dgrep</b> supports most of <b><a href="/docs/linux/man/1-grep/">grep</a></b>(1)'s options. Please refer to your <b><a href="/docs/linux/man/1-grep/">grep</a></b>(1) documentation (i.e. the manpage or the texinfo manual) for a complete listing. Only a few options are excluded because they do not conform with the intended behaviour, see the list below.</p> <h3>Options of grep that are not supported by dgrep</h3>
<dl> 
<dt><b>-r</b>, <b>--recursive</b>, <b>-d</b> <i>recurse</i>, <b>--directories</b>=<i>recurse</i></dt> 
 
<dt><b>-d</b> <i>read</i>, <b>--directories</b>=<i>read</i></dt> 
<dd><b>dgrep</b> searches only in the &quot;normal&quot; files of a package. It skips all directories and symlinks. Therefore the options of grep that are specific to directories are not supported.</dd>
</dl> <h2>AUTHOR</h2>
<p>Matt Zimmerman &lt;mdz@debian.org&gt;</p>
<p>This manpage was written by Frank Lichtenheld &lt;frank@lichtenheld.de&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright (C) 2001 Matt Zimmerman &lt;mdz@debian.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>On Debian systems, a copy of the GNU General Public License version 2 can be found in <i>/usr/share/common-licenses/GPL-2</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-grep/">grep</a></b>(1), <b><a href="/docs/linux/man/1-zgrep/">zgrep</a></b>(1), <b>dglob</b>(1), <b><a href="/docs/linux/man/7-regex/">regex</a></b>(7), <b>dpkg</b>(8)</p>
