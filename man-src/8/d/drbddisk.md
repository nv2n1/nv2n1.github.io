---
title: "drbddisk(8)"
name: "drbddisk"
section: "8"
letter: "d"
url: "/docs/linux/man/8-drbddisk/"
description: "drbddisk – Script to mark devices as primary and mount file systems"
---

<p>drbddisk – Script to mark devices as primary and mount file systems</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/ha.d/resource.d/drbddisk [resource] {{start} | {stop} | {status}}</code></pre><h2>INTRODUCTION</h2>
<p>The <b>/etc/ha.d/resource.d/drbddisk</b> script brings the local device of <i>resource</i> into primary role. It is designed to be used by Heartbeat.</p>
<p>In order to use <b>/etc/ha.d/resource.d/drbddisk</b> you must define a resource, a host, and any other configuration options in the DRBD configuration file. See <b>/etc/drbd.conf</b> for details. If <i>resource</i> is omitted, then all of the resources listed in the config file are affected.</p> <h2>VERSION</h2>
<p>This document was revised for version 8.0.14 of the DRBD distribution.</p> <h2>AUTHOR</h2>
<p>Written by Philipp Reisner &lt;philipp.reisner@linbit.com&gt; and Lars Ellenberg &lt;lars.ellenberg@linbit.com&gt;.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;drbd-user@lists.linbit.com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001-2008 LINBIT Information Technologies, Philipp Reisner, Lars Ellenberg. This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>drbd.conf</b>(5), <b>drbd</b>(8), <b>drbdsetup</b>(8)<b>drbdadm</b>(8)<b>DRBD Homepage</b>[1]</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>DRBD Homepage</dd>
</dl>
<p>http://www.drbd.org/</p>
