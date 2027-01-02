---
title: "oarmonitor(8)"
name: "oarmonitor"
section: "8"
letter: "o"
url: "/docs/linux/man/8-oarmonitor/"
description: "oarmonitor – Launch the monitoring of a job."
---

<p>oarmonitor – Launch the monitoring of a job.</p> <h2>SYNOPSIS</h2>
<pre><code>oarmonitor [-h] [-f seconds] -j jobid</code></pre><h2>DESCRIPTION</h2>
<p>This command is used to retrieve data from process on every job nodes.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-j, --job_id</b></dt> 
<dd>Job id to monitor.</dd> 
<dt><b>-f, --frequency</b></dt> 
<dd>Number of seconds between each data collect (default is 60s).</dd>
</dl> <h2>COPYRIGHTS</h2>
<pre> Copyright 2003-2016 Laboratoire d'Informatique de Grenoble (http://www.liglab.fr). This software is licensed under the GNU General Public License Version 2 or above. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
</pre>
