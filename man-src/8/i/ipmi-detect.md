---
title: "ipmi-detect(8)"
name: "ipmi-detect"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ipmi-detect/"
description: "ipmidetect – list detected and/or undetected IPMI interfaces in a cluster"
---

<p>ipmidetect – list detected and/or undetected IPMI interfaces in a cluster</p> <h2>SYNOPSIS</h2>
<pre><code>ipmidetect [OPTION...] [NODES...]</code></pre><h2>DESCRIPTION</h2>
<p><b>ipmidetect</b> lists which IPMI nodes have been detected or undetected in a cluster. This information is provided by the <b><a href="/docs/linux/man/3-libipmidetect/">libipmidetect</a>(3)</b> library and <b><a href="/docs/linux/man/8-ipmidetectd/">ipmidetectd</a>(8)</b> daemon.</p>
<p><b>ipmidetect</b> will output the status of each IPMI node configured with <b><a href="/docs/linux/man/8-ipmidetectd/">ipmidetectd</a>(8)</b> unless they are specified on the command line. If the first node listed is &quot;-&quot;, nodes will be read in from standard input. The nodes can be listed in hostrange format, comma separated lists, or space separated lists. See the section below on HOSTRANGED SUPPORT for instructions on how to list hosts in range format. The hostnames listed must be the shortened names of hostnames.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b> <i>STRING</i>, <b>--hostname</b>=<i>STRING</i></dt> 
<dd>server hostname (default=localhost)</dd> 
<dt><b>-p</b> <i>INT</i>, <b>--port</b>=<i>INT</i></dt> 
<dd>server port (default=8649)</dd> 
<dt><b>-d</b>, <b>--detected</b></dt> 
<dd>List only detected nodes</dd> 
<dt><b>-u</b>, <b>--undetected</b></dt> 
<dd>List only undetected nodes</dd> 
<dt><b>-q</b>, <b>--hostrange</b></dt> 
<dd>List nodes in hostrange format (default)</dd> 
<dt><b>-c</b>, <b>--comma</b></dt> 
<dd>List nodes in comma separated list</dd> 
<dt><b>-n</b>, <b>--newline</b></dt> 
<dd>List nodes in newline separated list</dd> 
<dt><b>-s</b>, <b>--space</b></dt> 
<dd>List nodes in space separated list</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version and exit</dd>
</dl> <h2>HOSTRANGED SUPPORT</h2>
<p>Multiple hosts can be input either as an explicit comma separated lists of hosts or a range of hostnames in the general form: prefix[n-m,l-k,...], where n &lt; m and l &lt; k, etc. The later form should not be confused with regular expression character classes (also denoted by []). For example, foo[19] does not represent foo1 or foo9, but rather represents a degenerate range: foo19.</p>
<p>This range syntax is meant only as a convenience on clusters with a prefixNN naming convention and specification of ranges should not be considered necessary -- the list foo1,foo9 could be specified as such, or by the range foo[1,9].</p>
<p>Some examples of range usage follow:</p>
<pre>    foo[01-05] instead of foo01,foo02,foo03,foo04,foo05
    foo[7,9-10] instead of foo7,foo9,foo10
    foo[0-3] instead of foo0,foo1,foo2,foo3</pre>
<p>As a reminder to the reader, some shells will interpret brackets ([ and ]) for pattern matching. Depending on your shell, it may be necessary to enclose ranged lists within quotes.</p> <h2>DIAGNOSTICS</h2>
<p>The exit value of <b>ipmidetect</b> depends on the options performed on the command line. If the default output is used, the exit value will be 0 if the command succeeds without error. If the --detected option is used and no undetected nodes have been discovered, the exit value will be 0. If undetected nodes are found, the exit value will be 1. If the --undetected option is used and no detected nodes have been discovered, the exit value will be 0. If detected nodes are found, the exit value will be 1. On errors, the exit value will be 2.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;freeipmi-users@gnu.org&gt; or &lt;freeipmi-devel@gnu.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2007-2015 Lawrence Livermore National Security, LLC. <br/> Copyright (C) 2007 The Regents of the University of California.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-libipmidetect/">libipmidetect</a>(3), <a href="/docs/linux/man/5-ipmidetect-conf/">ipmidetect.conf</a>(5), <a href="/docs/linux/man/8-ipmidetectd/">ipmidetectd</a>(8)</p>
<p>http://www.gnu.org/software/freeipmi/</p>
