---
title: "oarhold(1)"
name: "oarhold"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oarhold/"
description: "oarhold – hold a job in OAR batch scheduler."
---

<p>oarhold – hold a job in OAR batch scheduler.</p> <h2>SYNOPSIS</h2>
<pre><code>oarhold [--array][job_ids][--sql "sql syntax"][-r][-h][-V]</code></pre><h2>DESCRIPTION</h2>
<p>Ask OAR to not schedule jobs until oarresume command will be executed.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-r, --running</b></dt> 
<dd>Manage not only Waiting jobs but also Running one (can suspend the job)</dd> 
<dt><b>--array</b></dt> 
<dd>Hold array job(s) passed as parameter (all the sub-jobs of the given array job(s))</dd> 
<dt><b>--sql</b></dt> 
<dd>Hold jobs which respond to the SQL where clause on the table jobs (ex: &quot;project = 'p1'&quot;)</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Print OAR version number.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Print help command message.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>oarsub</b>(1), <b>oardel</b>(1) <b>oarstat</b>(1), <b>oarnodes</b>(1), <b>oarresume</b>(1)</p> <h2>COPYRIGHTS</h2>
<pre> Copyright 2003-2016 Laboratoire d'Informatique de Grenoble (http://www.liglab.fr). This software is licensed under the GNU General Public License Version 2 or above. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
</pre>
