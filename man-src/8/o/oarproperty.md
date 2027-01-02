---
title: "oarproperty(8)"
name: "oarproperty"
section: "8"
letter: "o"
url: "/docs/linux/man/8-oarproperty/"
description: "oarproperty – add or remove resource properties"
---

<p>oarproperty – add or remove resource properties</p> <h2>SYNOPSIS</h2>
<pre><code>oarproperty [ -l | [ -a | -d ] ] [ -q ]</code></pre><h2>DESCRIPTION</h2>
<p>This command is used to add or remove resource properties in the resource table.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-l, --list</b></dt> 
<dd>List properties.</dd> 
<dt><b>-a NAME, --add NAME</b></dt> 
<dd>Add property</dd> 
<dt><b>-c, --varchar</b></dt> 
<dd>Ask for a new Sql field of type VARCHAR(255) (default is integer).</dd> 
<dt><b>-d NAME, --delete</b> NAME</dt> 
<dd>Delete property.</dd> 
<dt><b>-r &quot;OLD_NAME,NEW_NAME&quot;, --rename ...</b></dt> 
<dd>Rename property OLD_NAME into NEW_NAME.</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>Quiet mode (no extra output).</dd>
</dl> <h2>COPYRIGHTS</h2>
<pre> Copyright 2003-2016 Laboratoire d'Informatique de Grenoble (http://www.liglab.fr). This software is licensed under the GNU General Public License Version 2 or above. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
</pre>
