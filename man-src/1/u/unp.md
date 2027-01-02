---
title: "unp(1)"
name: "unp"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unp/"
description: "unp – unpack everything"
---

<p>unp – unpack everything</p> <h2>SYNOPSIS</h2>
<pre><code>unp [OPTION]... [FILE]... -- [TOOL-OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>file: compressed file(s) to expand/extract</p>
<p>Use <b>--</b> [ ARGUMENTS ] to pass arguments to external programs, eg. some tar options: unp fastgl.tgz xmnt.tgz <b>--</b> <b>-C</b> <i>/tmp</i></p> <h2>OPTIONS</h2>
<p><b>-f</b> Continue even if program availability checks fail or directory collision occurs</p>
<p><b>-u</b> Special helper mode.</p>
<dl> 
 
<dd>For most archive types: a) create directory &lt;filename without suffix&gt;/, b) extract contents there.</dd> 
 
<dd>For Debian/Ubuntu packages: a) extract data.tar.gz after each operation in local directory, b) extract control.tar.gz into control/&lt;package_version_arch&gt;/.</dd>
</dl>
<p><b>-U</b> Smart mode, acts like <b>-u</b> (see above) if archive contains multiple elements but if there is only one file/directory element then it's stored in the current directory.</p>
<p><b>-s</b> Show the list of supported formats</p>
<p><b>-n</b>, <b>--dry-run</b> Display the calculated commands, don't run them. NOTE: the printed commands shall be carefully examined for malicious filenames.</p>
<p><b>-v</b> More verbosity</p>
<p><b>--version</b> Show the tool version</p>
<p><b>-h</b> Show this help</p> <h2>AUTHOR</h2>
<p>Written by Eduard Bloch, originally by Andre Karwath.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2024 Eduard Bloch License GPLv2: GNU GPL version 2 &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
