---
title: "parrot_namespace(1)"
name: "parrot_namespace"
section: "1"
letter: "p"
url: "/docs/linux/man/1-parrot_namespace/"
description: "parrot_namespace – run a command in a modified namespace."
---

<p><b>parrot_namespace</b> - run a command in a modified namespace.</p>
 <h2>SYNOPSIS</h2>
<pre><code>parrot_cp [options] &lt;command&gt;</code></pre><h2>DESCRIPTION</h2>
<p>parrot_namespace detects whether it is already running under Parrot and either forks a new mount namespace in the existing Parrot session or simply executes parrot_run. For applications that only need to make mount-related changes, parrot_namespace is a drop-in replacement for parrot_run that automatically handles nested invocations.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b> -M,--mount=<i>&lt;/foo=/bar&gt;</i></b></dt> 
<dd>Mount (redirect) <i>&lt;/foo&gt;</i> to <i>&lt;/bar&gt;</i> (PARROT_MOUNT_STRING)</dd> 
<dt><b> -m,--ftab-file=<i>&lt;path&gt;</i></b></dt> 
<dd>Use <i>&lt;path&gt;</i> as a mountlist (PARROT_MOUNT_FILE)</dd> 
<dt><b> -l,--ld-path=<i>&lt;path&gt;</i></b></dt> 
<dd>Path to ld.so to use.</dd> 
<dt><b> --parrot-path</b></dt> 
<dd>Path to parrot_run (PARROT_PATH)</dd> 
<dt><b> -v,--version</b></dt> 
<dd>Show version number</dd> 
<dt><b> -h,--help</b></dt> 
<dd>Help: Show these options   </dd>
</dl> <h2>EXIT STATUS</h2>
<p>On success, returns zero. On failure, returns non-zero.</p>
 <h2>EXAMPLES</h2>
<p>To run Parrot under Parrot with a modified mount environment, use parrot_namespace</p>

<dl> 
 
<dd> <pre>% parrot_namespace -M /tmp=/tmp/job01 sh
% parrot_mount --unmount /tmp    # not allowed</pre> </dd>
</dl>
<p>Now in the same shell, we can call parrot_namespace regardless of whether we're already running under Parrot or not.</p>

<dl> 
 
<dd> <pre>% parrot_namespace -m mountfile foo</pre> </dd>
</dl>

 <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>

<ul> <li><b>Cooperative Computing Tools Documentation</b></li> <li><b>Parrot User Manual</b></li> <li><b>parrot_run(1)</b> <b>parrot_cp(1)</b> <b>parrot_getacl(1)</b> <b>parrot_setacl(1)</b> <b>parrot_mkalloc(1)</b> <b>parrot_lsalloc(1)</b> <b>parrot_locate(1)</b> <b>parrot_timeout(1)</b> <b>parrot_whoami(1)</b> <b>parrot_mount(1)</b> <b>parrot_md5(1)</b> <b>parrot_package_create(1)</b> <b>parrot_package_run(1)</b> <b>chroot_package_run(1)</b>    </li>
</ul>
