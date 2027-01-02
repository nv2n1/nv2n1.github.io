---
title: "oardel(1)"
name: "oardel"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oardel/"
description: "oardel – delete or checkpoint job(s)."
---

<p>oardel – delete or checkpoint job(s).</p> <h2>SYNOPSIS</h2>
<pre><code>oardel [options] &lt;job_id&gt; [job_id [...] ] oardel [options] --sql &lt;SQL WHERE clause&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This command can be used to delete or checkpoint job(s). Jobs are passed by id.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c, --checkpoint</b></dt> 
<dd>Send the checkpoint signal designed from the &quot;--signal&quot; oarsub command option (default is SIGUSR2) to the process launched by the job &quot;job_id&quot;.</dd> 
<dt><b>-s, --signal SIG</b></dt> 
<dd>Send signal SIG to the process launched by the selected jobs.</dd> 
<dt><b>-b, --besteffort</b></dt> 
<dd>Change jobs to besteffort (or remove them if they are already besteffort)</dd> 
<dt><b>--array</b></dt> 
<dd>Handle array job ids, and their sub-jobs.</dd> 
<dt><b>--sql</b></dt> 
<dd>Select jobs using a SQL WHERE clause on table jobs (e.g. &quot;project = 'p1'&quot;)</dd> 
<dt><b>--force-terminate-finishing-job</b></dt> 
<dd>Force jobs stuck in the Finishing state to switch to Terminated (Warning: only use as a last resort) <p>Using this option indicates that something nasty happened: nodes where the jobs were executing will subsequently be turned into Suspected.</p> </dd> 
<dt><b>-V, --version</b></dt> 
<dd>Print OAR version number.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Print help command message.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>oarsub</b>(1), <b>oarstat</b>(1), <b>oarnodes</b>(1), <b>oarhold</b>(1), <b>oarresume</b>(1)</p> <h2>COPYRIGHTS</h2>
<pre> Copyright 2003-2016 Laboratoire d'Informatique de Grenoble (http://www.liglab.fr). This software is licensed under the GNU General Public License Version 2 or above. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
</pre>
