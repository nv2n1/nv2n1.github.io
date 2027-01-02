---
title: "drbd(8)"
name: "drbd"
section: "8"
letter: "d"
url: "/docs/linux/man/8-drbd/"
description: "drbd – The start and stop script for DRBD"
---

<p>drbd – The start and stop script for DRBD</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/init.d/drbd [resource] {{start} | {stop} | {status} | {reload} | {restart} | {force-reload}}</code></pre><h2>INTRODUCTION</h2>
<p>The <b>/etc/init.d/drbd</b> script is used to start and stop drbd on a system V style init system.</p>
<p>In order to use <b>/etc/init.d/drbd</b> you must define a resource, a host, and any other configuration options in the drbd configuration file. See <b>/etc/drbd.conf</b> for details. If <i>resource</i> is omitted, then all of the resources listed in the config file are configured.</p>
<p>This script might ask you “Do you want to abort waiting for other server and make this one primary?”</p>
<p>Only answer this question with “yes” if you are sure that it is impossible to repair the other node.</p> <h2>VERSION</h2>
<p>This document was revised for version 8.4.11 of the DRBD distribution.</p> <h2>AUTHOR</h2>
<p>Written by Philipp Reisner &lt;philipp.reisner@linbit.com&gt; and Lars Ellenberg &lt;lars.ellenberg@linbit.com&gt;.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;drbd-user@lists.linbit.com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001-2008 LINBIT Information Technologies, Philipp Reisner, Lars Ellenberg. This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>drbd.conf</b>(5), <b>drbddisk</b>(8), <b>drbdsetup</b>(8)<b>drbdadm</b>(8)<b>DRBD Homepage</b>[1]</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>DRBD Homepage</dd>
</dl>
<p>http://www.drbd.org/</p>
