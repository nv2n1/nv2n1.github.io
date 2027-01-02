---
title: "oarnotify(8)"
name: "oarnotify"
section: "8"
letter: "o"
url: "/docs/linux/man/8-oarnotify/"
description: "oarnotify – Multi usage command for queues and Almighty notification."
---

<p>oarnotify – Multi usage command for queues and Almighty notification.</p> <h2>SYNOPSIS</h2>
<pre><code>oarnotify [-e str] [-d str] [-E] [-D] [--add-queue str] [--remove-queue str] [-l] [tag_to_Almighty]</code></pre><h2>DESCRIPTION</h2>
<p>This command is used to manage scheduling queues and to notify the OAR server (Almighty).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-e, --enable-queue</b></dt> 
<dd>Active an existing queue.</dd> 
<dt><b>-d, --disable-queue</b></dt> 
<dd>Inactive an existing queue.</dd> 
<dt><b>-E, --Enable-all-queues</b></dt> 
<dd>Active all queues.</dd> 
<dt><b>-D, --Disable-all-queues</b></dt> 
<dd>Inactive all queues.</dd> 
<dt><b>--add-queue</b></dt> 
<dd>Add a new queue; syntax is name,priority,scheduler. (ex: &quot;name,3,oar_sched_gantt_with_timesharing&quot;)</dd> 
<dt><b>--remove-queue</b></dt> 
<dd>Remove an existing queue.</dd> 
<dt><b>-l, --list-queues</b></dt> 
<dd>List all queues and there status.</dd> 
<dt><b>tag_to_Almighty</b></dt> 
<dd>The non exhaustive list of these tags is: <br/> - &quot;Term&quot;: ask OAR server to launch the scheduler <br/> - &quot;Finaud&quot;: ask OAR server to launch the check of empty and Suspected nodes</dd>
</dl> <h2>COPYRIGHTS</h2>
<pre> Copyright 2003-2016 Laboratoire d'Informatique de Grenoble (http://www.liglab.fr). This software is licensed under the GNU General Public License Version 2 or above. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
</pre>
