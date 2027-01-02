---
title: "oarprint(1)"
name: "oarprint"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oarprint/"
description: "oarprint – pretty print of a job resources"
---

<p>oarprint – pretty print of a job resources</p> <h2>SYNOPSIS</h2>
<pre><code>oarprint [options] &lt;key property name&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Print a sorted output of the resources of a job with regard to a key property, with a customisable format.</p> <h2>OPTION</h2>
<dl> 
<dt><b>-f, --file</b></dt> 
<dd>Input file, default is $OAR_RESOURCE_PROPERTIES_FILE (available within a job). See the EXAMPLES section below for more details.</dd> 
<dt><b>-P, --properties</b></dt> 
<dd>Property to display separated by commas, default: key property.</dd> 
<dt><b>-F,--format</b></dt> 
<dd>Customised output format, default: &quot;%&quot; .</dd> 
<dt><b>-T, --token</b></dt> 
<dd>Substitution token to replace in the format string, default: % .</dd> 
<dt><b>-C, --comma</b></dt> 
<dd>Separator to use when displaying lists, default: , .</dd> 
<dt><b>-l, --list</b></dt> 
<dd>List available properties and exit.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show help usage.</dd>
</dl> <h2>EXAMPLES</h2>
<p>On the job connection node (where $OAR_RESOURCE_PROPERTIES_FILE is defined):</p>

<pre> oarprint host -P host,cpu,core -F &quot;host: % cpu: % core: %&quot; -C+
</pre>
<p>On the submission frontend:</p>

<pre> oarstat -j 42 -p | oarprint core -P host,cpuset,mem -F &quot;%[%] (%)&quot; -f -
</pre> <h2>SEE ALSO</h2>
<p><b>oarstat</b>(1), <b>oarnodes</b>(1), <b>oarsub</b>(1), <b>oardel</b>(1), <b>oarhold</b>(1), <b>oarresume</b>(1)</p> <h2>COPYRIGHTS</h2>
<pre> Copyright 2003-2016 Laboratoire d'Informatique de Grenoble (http://www.liglab.fr). This software is licensed under the GNU General Public License Version 2 or above. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
</pre>
