---
title: "parrot_mount(1)"
name: "parrot_mount"
section: "1"
letter: "p"
url: "/docs/linux/man/1-parrot_mount/"
description: "parrot_mount – mount new directories inside of a Parrot instance."
---

<p><b>parrot_mount</b> - mount new directories inside of a Parrot instance.</p>
 <h2>SYNOPSIS</h2>
<pre><code>parrot_mount &lt;path&gt; &lt;destination&gt; &lt;permissions&gt;</code></pre><h2>DESCRIPTION</h2>
<p>parrot_mount utilizes <b>Parrot</b> system calls to change the namespace of the parrot filesystem while it is running. New mount points can be added with read, write, or execute permissions, and existing mount points can be removed. The namespace can be locked down with the --disable option, which prevents any further changes in the current session.</p>

<dl> 
<dt><b> --unmount=<i>&lt;path&gt;</i></b></dt> 
<dd>Unmount a previously mounted path.</dd> 
<dt><b> --disable</b></dt> 
<dd>Disable any further mounting/unmounting in this parrot session.   </dd>
</dl> <h2>EXIT STATUS</h2>
<p>On success, returns zero. On failure, returns non-zero.</p>
 <h2>EXAMPLES</h2>
<p>Mount a remote Chirp filesystem as a read-only data directory:</p>

<dl> 
 
<dd> <pre>% parrot_run bash
% parrot_mount /chirp/fs.somewhere.edu/data /data R</pre> </dd>
</dl>
<p>Umount the same directory:</p>

<dl> 
 
<dd> <pre>parrot_mount --unmount /data</pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>
<ul> <li><b>Cooperative Computing Tools Documentation</b></li> <li><b>Parrot User Manual</b></li> <li><b>parrot_run(1)</b> <b>parrot_cp(1)</b> <b>parrot_getacl(1)</b> <b>parrot_setacl(1)</b> <b>parrot_mkalloc(1)</b> <b>parrot_lsalloc(1)</b> <b>parrot_locate(1)</b> <b>parrot_timeout(1)</b> <b>parrot_whoami(1)</b> <b>parrot_mount(1)</b> <b>parrot_md5(1)</b> <b>parrot_package_create(1)</b> <b>parrot_package_run(1)</b> <b>chroot_package_run(1)</b>    </li>
</ul>
