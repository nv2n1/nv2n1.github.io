---
title: "parrot_getacl(1)"
name: "parrot_getacl"
section: "1"
letter: "p"
url: "/docs/linux/man/1-parrot_getacl/"
description: "parrot_getacl – get ACL information for Parrot filesystem"
---

<p><b>parrot_getacl</b> - get ACL information for Parrot filesystem</p>
 <h2>SYNOPSIS</h2>
<pre><code>parrot_getacl &lt;path&gt;</code></pre><h2>DESCRIPTION</h2>
<p>parrot_getacl utilizes <b>Parrot</b> system calls to retrieve the access control list (ACL) information for the filesystem located at the specified <i>&lt;path&gt;</i>.</p>
<p>Note, this program only works if it is executed under <b>Parrot</b> and if the underlying filesystem supports ACLs.</p>
 <h2>EXIT STATUS</h2>
<p>On success, returns zero. On failure, returns non-zero.</p>
 <h2>EXAMPLES</h2>
<p>Get ACL for <b>Chirp</b> directory:</p>

<dl> 
 
<dd> <pre>% parrot_run parrot_getacl /chirp/student00.cse.nd.edu/</pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>
<ul> <li><b>Cooperative Computing Tools Documentation</b></li> <li><b>Parrot User Manual</b></li> <li><b>parrot_run(1)</b> <b>parrot_cp(1)</b> <b>parrot_getacl(1)</b> <b>parrot_setacl(1)</b> <b>parrot_mkalloc(1)</b> <b>parrot_lsalloc(1)</b> <b>parrot_locate(1)</b> <b>parrot_timeout(1)</b> <b>parrot_whoami(1)</b> <b>parrot_mount(1)</b> <b>parrot_md5(1)</b> <b>parrot_package_create(1)</b> <b>parrot_package_run(1)</b> <b>chroot_package_run(1)</b>    </li>
</ul>
