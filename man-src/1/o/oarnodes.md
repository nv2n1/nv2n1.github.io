---
title: "oarnodes(1)"
name: "oarnodes"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oarnodes/"
description: "oarnodes – show information about the nodes managed by OAR."
---

<p>oarnodes – show information about the nodes managed by OAR.</p> <h2>SYNOPSIS</h2>
<p>oarnodes [ -r &lt;resource id&gt; | --sql &lt;sql_properties&gt; | -s | -l | -h | -V ] [ -X | -Y | -D] [list of nodes] [ -e [&lt;date&gt;] ]</p><p>OR</p><p>oarnodes oarnodes [ -r &lt;resource id&gt; | --sql &lt;sql_properties&gt; | -s | -l | -h | -V ] [ -X | -Y | -D] [ -e [&lt;date&gt;] ] -- [list of nodes]</p><h2>DESCRIPTION</h2>
<p>Display information about the nodes managed by OAR.</p> <h2>OPTION</h2>
<dl> 
<dt><b>-r, --resource</b></dt> 
<dd>Show only the resource whose id is given as parameter with its properties.</dd> 
<dt><b>-s, --state</b></dt> 
<dd>Show the states of the resources.</dd> 
<dt><b>-l, --list</b></dt> 
<dd>Show the nodes list.</dd> 
<dt><b>-e, --events</b></dt> 
<dd>Print events related to a node: either since the date given as parameter or the last 30.</dd> 
<dt><b>--sql</b></dt> 
<dd>Select the resources which match the SQL where clause given as parameter (e.g. &quot;state = 'Suspected'&quot;) and display them.</dd> 
<dt><b>-D, --DUMPER</b></dt> 
<dd>Print result in Perl Data::Dumper format.</dd> 
<dt><b>-X, --XML</b></dt> 
<dd>Print result in XML format.</dd> 
<dt><b>-Y, --YAML</b></dt> 
<dd>Print result in YAML format.</dd> 
<dt><b>-J, --JSON</b></dt> 
<dd>Print result in JSON format.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Print OAR version number.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show the help message.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>oarsub</b>(1), <b>oardel</b>(1), <b>oarstat</b>(1), <b>oarhold</b>(1), <b>oarresume</b>(1)</p> <h2>COPYRIGHTS</h2>
<pre> Copyright 2003-2016 Laboratoire d'Informatique de Grenoble (http://www.liglab.fr). This software is licensed under the GNU General Public License Version 2 or above. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
</pre>
