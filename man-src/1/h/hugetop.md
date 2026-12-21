---
title: "hugetop(1)"
name: "hugetop"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hugetop/"
description: "hugetop – report huge page information"
---

<p>hugetop – report huge page information</p> <h2>SYNOPSIS</h2>
<pre><code>hugetop [option ...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>hugetop</b> command reports the huge page information of system and processes. It displays a summary of the system huge page status. For each process that has at least one huge page, the number of private and shared pages, along with the process PID and command name are displayed.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b>, <b>--delay</b>=<i>N</i></dt> 
<dd>Refresh the display every <i>n</i> in seconds. By default, <b>hugetop</b> refreshes the display every three seconds. To exit the program, hit <b>q</b>. This cannot be combined with the <b>-o</b> option.</dd> 
<dt><b>-n</b>, <b>--numa</b></dt> 
<dd>Display per NUMA node huge page information.</dd> 
<dt><b>-o</b>, <b>--once</b></dt> 
<dd>Display the output once and then exit.</dd> 
<dt><b>-H</b>, <b>--human</b></dt> 
<dd>Display human-readable output.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help text and exit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version information and exit.</dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>Success.</dd> 
<dt><b>Others</b></dt> 
<dd>Errno.</dd>
</dl> <h2>AUTHOR</h2>
<p>zhenwei pi &lt;pizhenwei@bytedance.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmap/">pmap</a></b>(1)</p> <h2>STANDARDS</h2>
<p>No standards apply.</p> <h2>REPORTING BUGS</h2>
<p>Please send bug reports to <a href="mailto:procps@freelists.org">procps@freelists.org</a>.</p>
