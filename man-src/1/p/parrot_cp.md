---
title: "parrot_cp(1)"
name: "parrot_cp"
section: "1"
letter: "p"
url: "/docs/linux/man/1-parrot_cp/"
description: "parrot_cp – a replacement for cp that provides higher performance when dealing with remote files via parrot_run."
---

<p><b>parrot_cp</b> - a replacement for cp that provides higher performance when dealing with remote files via parrot_run.</p>
 <h2>SYNOPSIS</h2>
<pre><code>parrot_cp [options] ... sources ... &lt;dest&gt;</code></pre><h2>DESCRIPTION</h2>
<p>parrot_cp is a drop-in replacement for the Unix cp command. It provides better performance when copying files to or from remote storage systems by taking advantage of whole-file transfer rather than copying files block-by-block.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b> -f,--force</b></dt> 
<dd>Forcibly remove target before copying.</dd> 
<dt><b> -i,--interactive</b></dt> 
<dd>Interactive mode: ask before overwriting.</dd> 
<dt><b> -r</b></dt> 
<dd>Same as -R</dd> 
<dt><b> -R,--recursive</b></dt> 
<dd>Recursively copy directories.</dd> 
<dt><b> -s,--symlinks</b></dt> 
<dd>Make symbolic links instead of copying files.</dd> 
<dt><b> -l,--hardlinks</b></dt> 
<dd>)Make hard links instead of copying files.</dd> 
<dt><b> -u,--update-only</b></dt> 
<dd>Update mode: Copy only if source is newer than target.</dd> 
<dt><b> -v,--version</b></dt> 
<dd>Verbose mode: Show names of files copied.</dd> 
<dt><b> -h,--help</b></dt> 
<dd>Help: Show these options.   </dd>
</dl> <h2>EXIT STATUS</h2>
<p>On success, returns zero. On failure, returns non-zero.</p>
 <h2>EXAMPLES</h2>
<p>To use parrot_cp you can either call the code directly:</p>

<dl> 
 
<dd> <pre>% parrot_run tcsh
% parrot_cp /tmp/mydata /chirp/server.nd.edu/joe/data
% exit</pre> </dd>
</dl>
<p>or alias calls to cp with calls to parrot_cp:</p>

<dl> 
 
<dd> <pre>% parrot_run bash
% alias cp parrot_cp
% cp -r /chirp/server.nd.edu/joe /tmp/joe
% exit</pre> </dd>
</dl>

 <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>

<ul> <li><b>Cooperative Computing Tools Documentation</b></li> <li><b>Parrot User Manual</b></li> <li><b>parrot_run(1)</b> <b>parrot_cp(1)</b> <b>parrot_getacl(1)</b> <b>parrot_setacl(1)</b> <b>parrot_mkalloc(1)</b> <b>parrot_lsalloc(1)</b> <b>parrot_locate(1)</b> <b>parrot_timeout(1)</b> <b>parrot_whoami(1)</b> <b>parrot_mount(1)</b> <b>parrot_md5(1)</b> <b>parrot_package_create(1)</b> <b>parrot_package_run(1)</b> <b>chroot_package_run(1)</b>    </li>
</ul>
