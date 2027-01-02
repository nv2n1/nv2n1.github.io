---
title: "pkgjs(1)"
name: "pkgjs"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pkgjs/"
description: "pkgjs – Wrapper to pkgjs-* commands, used to replace yarn during Debian packages build."
---

<p>pkgjs – Wrapper to pkgjs-* commands, used to replace yarn during Debian packages build.</p> <h2>DESCRIPTION</h2>
<p>pkgjs is a wrapper to pkgjs-* commands. For example &quot;pkgjs ln yargs&quot; launches &quot;pkgjs-ln yargs&quot;. For some commands, it launches <b><a href="/docs/linux/man/1-yarnpkg/">yarnpkg</a></b>(1) or <b><a href="/docs/linux/man/1-npm/">npm</a></b>(1) if available.</p>
<ul> <li>Ignored commands <i>(do nothing)</i>: <b>cache</b>, <b>config</b>, <b>dedupe</b></li> <li>Commands passed to yarnpkg/npm: <b>explain</b>, <b>info</b>, <b>init</b></li> <li>Direct mappings <i>(launches the corresponding </i><i>&quot;pkgjs-*&quot;</i><i> command)</i>: depends, easy-to-update, install-minimal, lerna, ln, ls, main, pjson, run, utils</li> <li>More complex mappings:</li>
</ul> <ul> <li><b>bin</b>: launches <b><a href="/docs/linux/man/1-which/">which</a></b>(1)</li> <li><b>exec</b>: launches <b><a href="/docs/linux/man/1-nodejs/">nodejs</a></b>(1)</li> <li><b>install</b>:</li>
</ul> <ul> <li>if &quot;PKGJS_INSTALL_OPTS&quot; environment variable is set, launches <b>pkgjs-install</b>(1) with &quot;PKGJS_INSTALL_OPTS&quot; and given arguments</li> <li>else launches <b>pkgjs-install-minimal</b>(1)</li>
</ul>  
<p>All other commands will fail.</p> <h2>AUTHOR</h2>
<p>Yadd &lt;yadd@debian.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2021 by Yadd &lt;yadd@debian.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version. . On Debian systems, the complete text of version 2 of the GNU General Public License can be found in `/usr/share/common-licenses/GPL-2'</p>
