---
title: "parrot_timeout(1)"
name: "parrot_timeout"
section: "1"
letter: "p"
url: "/docs/linux/man/1-parrot_timeout/"
description: "parrot_timeout – changes or resets the main timeout for the current parrot session"
---

<p><b>parrot_timeout</b> - changes or resets the main timeout for the current <b>parrot</b> session</p>
 <h2>SYNOPSIS</h2>
<pre><code>parrot_timeout &lt;time&gt;</code></pre><h2>DESCRIPTION</h2>
<p>parrot_timeout changes the main timeout for the current <b>parrot</b> session to <i>&lt;time&gt;</i>. If <i>&lt;time&gt;</i> was not given, it resets it to the default value (5 minutes if an interactive session or 1 hour for a non-interactive session).</p>
 <h2>OPTIONS</h2>
<p>parrot_timeout has no options.</p>
 <h2>EXIT STATUS</h2>
<p>On success, returns zero. On failure, returns non-zero.</p>
 <h2>EXAMPLES</h2>
<p>To change the manager timeout to 5 hours:</p>

<dl> 
 
<dd> <pre>% parrot_run tcsh
% parrot_timeout 5h
% ./my_executable
% exit</pre> </dd>
</dl>
<p>To change it to 30 seconds for one program and then reset it to the default value</p>
<dl> 
 
<dd> <pre>% parrot_run tcsh
% parrot_timeout 40m
% ./my_executable
% parrot_timeout
% ./my_second_executable
% exit</pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>

<ul> <li><b>Cooperative Computing Tools Documentation</b></li> <li><b>Parrot User Manual</b></li> <li><b>parrot_run(1)</b> <b>parrot_cp(1)</b> <b>parrot_getacl(1)</b> <b>parrot_setacl(1)</b> <b>parrot_mkalloc(1)</b> <b>parrot_lsalloc(1)</b> <b>parrot_locate(1)</b> <b>parrot_timeout(1)</b> <b>parrot_whoami(1)</b> <b>parrot_mount(1)</b> <b>parrot_md5(1)</b> <b>parrot_package_create(1)</b> <b>parrot_package_run(1)</b> <b>chroot_package_run(1)</b>    </li>
</ul>
