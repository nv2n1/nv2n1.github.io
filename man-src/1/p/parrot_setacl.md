---
title: "parrot_setacl(1)"
name: "parrot_setacl"
section: "1"
letter: "p"
url: "/docs/linux/man/1-parrot_setacl/"
description: "parrot_setacl – set ACL information for Parrot filesystem"
---

<p><b>parrot_setacl</b> - set ACL information for Parrot filesystem</p>
 <h2>SYNOPSIS</h2>
<pre><code>parrot_setacl &lt;path&gt; &lt;subject&gt; &lt;rights&gt;</code></pre><h2>DESCRIPTION</h2>
<p>parrot_setacl utilizes <b>Parrot</b> system calls to set the access control list (ACL) information for the directory specified by <i>&lt;path&gt;</i>. The <i>&lt;subject&gt;</i> argument refers to the entity to authorize, while the <i>&lt;rights&gt;</i> argument is one of the following: read, write, admin, none.</p>
<p>Note, this program only works if it is executed under <b>parrot_run(1)</b> and if the underlying filesystem supports ACLs.</p>
 <h2>EXIT STATUS</h2>
<p>On success, returns zero. On failure, returns non-zero.</p>
 <h2>EXAMPLES</h2>
<p>Set read and list permissions for subject &quot;unix:user&quot; on a <b>Chirp</b> directory:</p>

<dl> 
 
<dd> <pre>% parrot_run parrot_setacl /chirp/student00.cse.nd.edu/user unix:user rl</pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>
<ul> <li><b>Cooperative Computing Tools Documentation</b></li> <li><b>Parrot User Manual</b></li> <li><b>parrot_run(1)</b> <b>parrot_cp(1)</b> <b>parrot_getacl(1)</b> <b>parrot_setacl(1)</b> <b>parrot_mkalloc(1)</b> <b>parrot_lsalloc(1)</b> <b>parrot_locate(1)</b> <b>parrot_timeout(1)</b> <b>parrot_whoami(1)</b> <b>parrot_mount(1)</b> <b>parrot_md5(1)</b> <b>parrot_package_create(1)</b> <b>parrot_package_run(1)</b> <b>chroot_package_run(1)</b>    </li>
</ul>
