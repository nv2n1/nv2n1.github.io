---
title: "parrot_md5(1)"
name: "parrot_md5"
section: "1"
letter: "p"
url: "/docs/linux/man/1-parrot_md5/"
description: "parrot_md5 – returns the MD5 checksum of a file, generated on the remote system if possible."
---

<p><b>parrot_md5</b> - returns the <b>MD5</b> checksum of a file, generated on the remote system if possible.</p>
 <h2>SYNOPSIS</h2>
<pre><code>parrot_md5 &lt;path&gt;</code></pre><h2>DESCRIPTION</h2>
<p>parrot_md5 returns the <b>MD5</b> checksum of the file stored at <i>&lt;path&gt;</i>. If possible it calls a native function of the remote system to get the checksum, without requiring the transfer of the file's contents to the user's machine. If the filesystem does not support the checksum function internally, it is computed by the user-level program in the normal fashion.</p>
 <h2>OPTIONS</h2>
<p>parrot_md5 has no options.</p>
 <h2>EXIT STATUS</h2>
<p>On success, returns zero. On failure, returns non-zero.</p>
 <h2>EXAMPLES</h2>
<p>To retrieve the <b>MD5</b> checksum of a file stored on a <b>chirp</b> server:</p>

<dl> 
 
<dd> <pre>% parrot_run parrot_md5 /chirp/server.nd.edu/joe/data
	d41d8cd98f00b204e9800998ecf8427e data</pre> </dd>
</dl>

 <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>

<ul> <li><b>Cooperative Computing Tools Documentation</b></li> <li><b>Parrot User Manual</b></li> <li><b>parrot_run(1)</b> <b>parrot_cp(1)</b> <b>parrot_getacl(1)</b> <b>parrot_setacl(1)</b> <b>parrot_mkalloc(1)</b> <b>parrot_lsalloc(1)</b> <b>parrot_locate(1)</b> <b>parrot_timeout(1)</b> <b>parrot_whoami(1)</b> <b>parrot_mount(1)</b> <b>parrot_md5(1)</b> <b>parrot_package_create(1)</b> <b>parrot_package_run(1)</b> <b>chroot_package_run(1)</b>    </li>
</ul>
