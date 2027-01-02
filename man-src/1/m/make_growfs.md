---
title: "make_growfs(1)"
name: "make_growfs"
section: "1"
letter: "m"
url: "/docs/linux/man/1-make_growfs/"
description: "make_growfs – generate directory listings for the GROW filesystem"
---

<p><b>make_growfs</b> - generate directory listings for the GROW filesystem</p>
 <h2>SYNOPSIS</h2>
<pre><code>make_growfs [options] &lt;directory&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>make_growfs</b> prepares a local filesystem to be exported as a GROW filesystem which can be accessed by <b>parrot_run(1)</b>. Given a directory as an argument, it recursively visits all of the directories underneath and creates files named .__growfsdir that summarize the metadata of all files in that directory.</p>
<p>Once the directory files are generated, the files may be accessed through a web server as if there were on a full-fledged filesystem with complete metadata.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b> -v</b></dt> 
<dd>Give verbose messages.</dd> 
<dt><b> -K</b></dt> 
<dd>Create checksums for files. (default)</dd> 
<dt><b> -k</b></dt> 
<dd>Disable checksums for files.</dd> 
<dt><b> -f</b></dt> 
<dd>Follow all symbolic links.</dd> 
<dt><b> -F</b></dt> 
<dd>Do not follow any symbolic links.</dd> 
<dt><b> -a</b></dt> 
<dd>Only follow links that fall outside the root. (default)</dd> 
<dt><b> -h</b></dt> 
<dd>Show help text.   </dd>
</dl> <h2>EXIT STATUS</h2>
<p>On success, returns zero. On failure, returns non-zero.</p>
 <h2>EXAMPLES</h2>
<p>Suppose that your university web server exports the directory /home/fred/www as http://www.somewhere.edu/fred. To create a GROW filesystem, put whatever files and directories you like into /home/fred/www. Then, run the following to generate the GROW data:</p>

<dl> 
 
<dd> <pre>% make_growfs /home/fred/www</pre> </dd>
</dl>
<p>Now that the GROW data is generated, you can use <b>parrot_run(1)</b> to treat the web address as a read-only filesystem:</p>

<dl> 
 
<dd> <pre>% parrot_run bash
% cd /growfs/www.somewhere.edu/fred
% ls -la</pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>

<ul> <li>The Cooperative Computing Tools (<b>&quot;http://ccl.cse.nd.edu/software/manuals&quot;</b>)</li> <li>Parrot User Manual (<b>&quot;http://ccl.cse.nd.edu/software/manuals/parrot.html&quot;</b>)</li> <li><b>parrot_run(1)</b>    </li>
</ul>
