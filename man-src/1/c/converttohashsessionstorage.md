---
title: "convertToHashSessionStorage(1)"
name: "converttohashsessionstorage"
section: "1"
letter: "c"
url: "/docs/linux/man/1-converttohashsessionstorage/"
description: "convertToHashSessionStorage – A tool to migrate sessions to hashed storage."
---

<p>convertToHashSessionStorage – A tool to migrate sessions to hashed storage.</p> <h2>SYNOPSIS</h2>
<pre><code>    /usr/share/lemonldap-ng/scripts/convertToHashSessionStorage</code></pre><h2>DESCRIPTION</h2>
<p><b>This tool should be used only when an existing Lemonldap::NG installation</b> <b>migrates from standard session storage to hashed session storage</b>.</p>
<p><b>Do not use it a second time</b>.</p>
<p>convertToHashSessionStorage converts all unhashed sessions into hashed session.</p> <h2>OPTIONS</h2>
<dl> 
<dt>•</dt> 
<dd><b>--keep</b> duplicate sessions <i>(keep old ones unhashed)</i></dd>
</dl> <h2>SEE ALSO</h2>
<p>&lt;http://lemonldap-ng.org/&gt;</p> <h2>AUTHORS</h2>
<dl> 
<dt>Xavier Guimard, &lt;yadd@debian.org&gt;</dt> 

</dl> <h2>BUG REPORT</h2>
<p>Use OW2 system to report bug or ask for features: &lt;https://gitlab.ow2.org/lemonldap-ng/lemonldap-ng/issues&gt;</p> <h2>DOWNLOAD</h2>
<p>Lemonldap::NG is available at &lt;https://lemonldap-ng.org/download&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<dl> 
<dt>Copyright (C) 2024 by Xavier Guimard, &lt;yadd@debian.org&gt;</dt> 

</dl>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
