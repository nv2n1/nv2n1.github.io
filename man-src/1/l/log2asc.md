---
title: "log2asc(1)"
name: "log2asc"
section: "1"
letter: "l"
url: "/docs/linux/man/1-log2asc/"
description: "log2asc – manual page for log2asc 2023.03-1build1"
---

<p>log2asc – manual page for log2asc 2023.03-1build1</p> <h2>SYNOPSIS</h2>
<pre><code>log2asc &lt;options&gt; [can-interfaces]</code></pre><h2>DESCRIPTION</h2>
<p>log2asc - convert compact CAN frame logfile to ASC logfile.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-I</b> &lt;infile&gt;</dt> 
<dd>(default stdin)</dd> 
<dt><b>-O</b> &lt;outfile&gt;</dt> 
<dd>(default stdout)</dd> 
<dt><b>-4</b></dt> 
<dd>(reduce decimal place to 4 digits)</dd> 
<dt><b>-n</b></dt> 
<dd>(set newline to cr/lf - default lf)</dd> 
<dt><b>-f</b></dt> 
<dd>(use CANFD format also for Classic CAN)</dd> 
<dt><b>-r</b></dt> 
<dd>(suppress dlc for RTR frames - pre v8.5 tools)</dd>
</dl>
