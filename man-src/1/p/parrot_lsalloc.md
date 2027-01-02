---
title: "parrot_lsalloc(1)"
name: "parrot_lsalloc"
section: "1"
letter: "p"
url: "/docs/linux/man/1-parrot_lsalloc/"
description: "parrot_lsalloc – list current status of a space allocation"
---

<p><b>parrot_lsalloc</b> - list current status of a space allocation</p>
 <h2>SYNOPSIS</h2>
<pre><code>parrot_lsalloc [path]</code></pre><h2>DESCRIPTION</h2>
<p>parrot_lsalloc examines a given directory, determines if it is contained within a space allocation, and then displays the allocation size and the current usage. As the name suggests, the command only runs correctly inside of the Parrot virtual file system, on file servers where space allocation is enabled.</p>
<p>The <b>path</b> argument gives the directory to examine. If none is given, the current directory is assumed.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b> -h</b></dt> 
<dd>Show help text.    </dd>
</dl> <h2>EXIT STATUS</h2>
<p>On success, returns zero. On failure, returns non-zero. If the command is attempted on a filesystem that does not support space allocation, it will give the following error:</p>

<dl> 
 
<dd> <pre>parrot_lsalloc: This filesystem does not support allocations.</pre> </dd>
</dl> <h2>EXAMPLES</h2>
<p>To list a space allocation on a Chirp server:</p>

<dl> 
 
<dd> <pre>% parrot_run bash
% cd /chirp/myserver.somewhere.edu
% parrot_lsalloc bigdir
/chirp/myserver.somewhere.edu/bigdir
10 GB TOTAL
1 GB INUSE
9 GB AVAIL
% exit</pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>

<ul> <li><b>Cooperative Computing Tools Documentation</b></li> <li><b>Parrot User Manual</b></li> <li><b>parrot_run(1)</b> <b>parrot_cp(1)</b> <b>parrot_getacl(1)</b> <b>parrot_setacl(1)</b> <b>parrot_mkalloc(1)</b> <b>parrot_lsalloc(1)</b> <b>parrot_locate(1)</b> <b>parrot_timeout(1)</b> <b>parrot_whoami(1)</b> <b>parrot_mount(1)</b> <b>parrot_md5(1)</b> <b>parrot_package_create(1)</b> <b>parrot_package_run(1)</b> <b>chroot_package_run(1)</b>    </li>
</ul>
