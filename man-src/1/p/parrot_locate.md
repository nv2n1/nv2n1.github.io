---
title: "parrot_locate(1)"
name: "parrot_locate"
section: "1"
letter: "p"
url: "/docs/linux/man/1-parrot_locate/"
description: "parrot_locate – provides the true location of the data stored in a named file."
---

<p><b>parrot_locate</b> - provides the true location of the data stored in a named file.</p>
 <h2>SYNOPSIS</h2>
<pre><code>parrot_locate path</code></pre><h2>DESCRIPTION</h2>
<p>parrot_locate utilises <b>parrot</b> system calls to identify where the data stored as the file at <i>&lt;path&gt;</i> is actually located. For example, running parrot_locate on a file stored in a <b>chirp</b> multi-volume will return the server name and file path on the server where the data is. Running it on a file stored in <b>hdfs</b> will return the list of chunk servers storing the file.</p>
<p>Note that parrot_locate varies depending on the underlying system. Most systems return output in the form &quot;<i>&lt;server&gt;</i>:<i>&lt;real path&gt;</i>&quot;, but that output is not guaranteed.</p>

 <h2>OPTIONS</h2>
<p>parrot_locate has no options.</p>

 <h2>ENVIRONMENT VARIABLES</h2>
<p>Environment variables required by parrot_locate are system dependent. Most systems do not use or require any. Refer to the specific system's documentation for more information.</p>

 <h2>EXIT STATUS</h2>
<p>On success, returns zero. On failure, returns non-zero.</p>
 <h2>EXAMPLES</h2>
<p>To check the location of a file stored in chirp:</p>

<dl> 
 
<dd> <pre>% parrot_run parrot_locate /chirp/server.nd.edu/joe/data
	server.nd.edu:/chirp/server.nd.edu/joe/data</pre> </dd>
</dl>
<p>or a file stored in a chirp multi-volume</p>

<dl> 
 
<dd> <pre>% parrot_run parrot_locate /multi/server.nd.edu@multivol/data
	datastore01.nd.edu:multivol/data/ttmtteotsznxewoj</pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>

<ul> <li><b>Cooperative Computing Tools Documentation</b></li> <li><b>Parrot User Manual</b></li> <li><b>parrot_run(1)</b> <b>parrot_cp(1)</b> <b>parrot_getacl(1)</b> <b>parrot_setacl(1)</b> <b>parrot_mkalloc(1)</b> <b>parrot_lsalloc(1)</b> <b>parrot_locate(1)</b> <b>parrot_timeout(1)</b> <b>parrot_whoami(1)</b> <b>parrot_mount(1)</b> <b>parrot_md5(1)</b> <b>parrot_package_create(1)</b> <b>parrot_package_run(1)</b> <b>chroot_package_run(1)</b>    </li>
</ul>
