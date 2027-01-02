---
title: "parrot_mkalloc(1)"
name: "parrot_mkalloc"
section: "1"
letter: "p"
url: "/docs/linux/man/1-parrot_mkalloc/"
description: "parrot_mkalloc – create a directory with a space allocation"
---

<p><b>parrot_mkalloc</b> - create a directory with a space allocation</p>
 <h2>SYNOPSIS</h2>
<pre><code>parrot_mkalloc &lt;path&gt; &lt;size&gt;</code></pre><h2>DESCRIPTION</h2>
<p>parrot_mkalloc creates a new directory with a space allocation. As the name suggests, the command only runs correctly inside of the Parrot virtual file system, on file servers where space allocation is enabled.</p>
<p>The <b>path</b> argument gives the new directory to create, and the <b>size</b> argument indicates how large the space allocation should be. The latter may use metric units such as K, M, B, etc to indicate kilobytes, megabytes, gigabytes, and so forth.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b> -h</b></dt> 
<dd>Show help text.    </dd>
</dl> <h2>EXIT STATUS</h2>
<p>On success, returns zero. On failure, returns non-zero. If the command is attempted on a filesystem that does not support space allocation, it will give the following error:</p>

<dl> 
 
<dd> <pre>parrot_mkalloc: This filesystem does not support allocations.</pre> </dd>
</dl> <h2>EXAMPLES</h2>
<p>To create a space allocation of ten gigabytes on a Chirp server:</p>

<dl> 
 
<dd> <pre>% parrot_run bash
% cd /chirp/myserver.somewhere.edu
% parrot_mkalloc bigdir 10G
% exit</pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>
<ul> <li><b>Cooperative Computing Tools Documentation</b></li> <li><b>Parrot User Manual</b></li> <li><b>parrot_run(1)</b> <b>parrot_cp(1)</b> <b>parrot_getacl(1)</b> <b>parrot_setacl(1)</b> <b>parrot_mkalloc(1)</b> <b>parrot_lsalloc(1)</b> <b>parrot_locate(1)</b> <b>parrot_timeout(1)</b> <b>parrot_whoami(1)</b> <b>parrot_mount(1)</b> <b>parrot_md5(1)</b> <b>parrot_package_create(1)</b> <b>parrot_package_run(1)</b> <b>chroot_package_run(1)</b>    </li>
</ul>
