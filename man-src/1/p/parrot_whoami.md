---
title: "parrot_whoami(1)"
name: "parrot_whoami"
section: "1"
letter: "p"
url: "/docs/linux/man/1-parrot_whoami/"
description: "parrot_whoami – returns the user's credentials (id and authentication method) from the perspective of the system being accessed."
---

<p><b>parrot_whoami</b> - returns the user's credentials (id and authentication method) from the perspective of the system being accessed.</p>
 <h2>SYNOPSIS</h2>
<pre><code>parrot_whoami &lt;path&gt;</code></pre><h2>DESCRIPTION</h2>
<p>parrot_whoami interrogates the system being accessed at <i>&lt;path&gt;</i> and returns the user's id from the perspective of that system as well as the authentication method being used. The specific results depend on the system being accessed.</p>
<p>If <i>&lt;path&gt;</i> is not provided the current working directory is used.</p>
 <h2>OPTIONS</h2>
<p>parrot_whoami has no options.</p>
 <h2>EXIT STATUS</h2>
<p>On success, returns zero. On failure, returns non-zero.</p>
 <h2>EXAMPLES</h2>
<p>To get the user's credentials when accessing a remote chirp server:</p>
<dl> 
 
<dd> <pre>% parrot_run parrot_whoami /chirp/server.nd.edu/joe_data/data
unix:joe</pre> </dd>
</dl>
<p>If you're working within a remote directory, <i>&lt;path&gt;</i> is not necessary:</p>
<dl> 
 
<dd> <pre>% parrot_run tcsh
% cd /chirp/server.nd.edu/joe_data/data
% parrot_whoami
unix:joe
% exit</pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>

<ul> <li><b>Cooperative Computing Tools Documentation</b></li> <li><b>Parrot User Manual</b></li> <li><b>parrot_run(1)</b> <b>parrot_cp(1)</b> <b>parrot_getacl(1)</b> <b>parrot_setacl(1)</b> <b>parrot_mkalloc(1)</b> <b>parrot_lsalloc(1)</b> <b>parrot_locate(1)</b> <b>parrot_timeout(1)</b> <b>parrot_whoami(1)</b> <b>parrot_mount(1)</b> <b>parrot_md5(1)</b> <b>parrot_package_create(1)</b> <b>parrot_package_run(1)</b> <b>chroot_package_run(1)</b>    </li>
</ul>
