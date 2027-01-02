---
title: "oaraccounting(8)"
name: "oaraccounting"
section: "8"
letter: "o"
url: "/docs/linux/man/8-oaraccounting/"
description: "oaraccounting – Fill the database with the summary of the resource usage."
---

<p>oaraccounting – Fill the database with the summary of the resource usage.</p> <h2>SYNOPSIS</h2>
<pre><code>oarstat [-h] [--reinitialize | --delete_before]</code></pre><h2>DESCRIPTION</h2>
<p>This command is used to summarize information about the jobs. Hence this can be used by the scheduler with the faire sharing algorithm.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--reinitialize</b></dt> 
<dd>Delete everything and recheck every jobs and feed the table.</dd> 
<dt><b>--delete-before=number_of_seconds</b></dt> 
<dd>Delete every records number_of_seconds ago.</dd>
</dl> <h2>COPYRIGHTS</h2>
<pre> Copyright 2003-2016 Laboratoire d'Informatique de Grenoble (http://www.liglab.fr). This software is licensed under the GNU General Public License Version 2 or above. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
</pre>
