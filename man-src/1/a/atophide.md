---
title: "atophide(1)"
name: "atophide"
section: "1"
letter: "a"
url: "/docs/linux/man/1-atophide/"
description: "atophide – partly copy raw log file and/or anonymize raw log"
---

<p><b>atophide</b> - partly copy raw log file and/or anonymize raw log</p> <h2>SYNOPSIS</h2>
<pre><code>atophide [-a] [-b YYYYMMDDhhmm ] [-e YYYYMMDDhhmm ] rawinput rawoutput</code></pre><h2>DESCRIPTION</h2>
<p>The program <i>atophide</i> can be used to make an extraction from an input raw log to an output raw log, specifying a begin time with the <b>-b</b> and/or an end time with the <b>-e</b> flag.</p>
<p>With the <b>-a</b> flag the output rawlog will be anonymized:</p>
<dl> 
<dt><b>Host name</b></dt> 
<dd>The host name in the header line will be replaced by 'anonymized'.</dd> 
<dt><b>Command names</b></dt> 
<dd>Command names will be replaced by place holders, except the names of the standard commands and the names of kernel processes.</dd> 
<dt><b>Command arguments</b></dt> 
<dd>The command line arguments of <i>all</i> commands will be wiped.</dd> 
<dt><b>Logical volumes</b></dt> 
<dd>Logical volume names will be replaced by place holders.</dd> 
<dt><b>NFS shares</b></dt> 
<dd>NFS mounted shared volume names will be replaced by place holders.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-atop/">atop</a>(1),</b> <b><a href="/docs/linux/man/1-atopsar/">atopsar</a>(1),</b> <b>atopcat(1),</b> <b>atopconvert(1)</b> <br/> <b>https://www.atoptool.nl</b></p> <h2>AUTHOR</h2>
<p>Gerlof Langeveld (gerlof.langeveld@atoptool.nl)</p>
