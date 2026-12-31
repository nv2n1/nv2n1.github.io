---
title: "ipmidetectd(8)"
name: "ipmidetectd"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ipmidetectd/"
description: "ipmidetectd – IPMI node detection monitoring daemon"
---

<p>ipmidetectd – IPMI node detection monitoring daemon</p> <h2>SYNOPSIS</h2>
<pre><code>ipmidetectd [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ipmidetectd</b> daemon regularly sends out IPMI pings to determine if nodes have functioning IPMI interfaces or not. It is primarily used to determine those nodes in the cluster that are not functioning properly, allowing IPMI commands to be executed across the cluster faster by skipping those nodes that would automatically timeout.</p>
<p>The <b>ipmidetectd</b> daemon must be configured using the <b>ipmidetectd</b> configuration file. Until hosts to be pinged are configured, <b>ipmidetectd</b> will not function properly.</p>
<p>See the <b><a href="/docs/linux/man/5-ipmidetectd-conf/">ipmidetectd.conf</a>(5)</b> manpage for additional information.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b> <i>FILE</i>, <b>--config-file</b></dt> 
<dd>Specify alternate configuration file</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Turn on debugging and run daemon in foreground</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Output version</dd>
</dl> <h2>ERRORS</h2>
<p>Errors are logged to syslog.</p> <h2>FILES</h2>
<p>/etc/freeipmi//ipmidetectd.conf</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;freeipmi-users@gnu.org&gt; or &lt;freeipmi-devel@gnu.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2007-2015 Lawrence Livermore National Security, LLC. <br/> Copyright (C) 2007 The Regents of the University of California.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-ipmidetectd-conf/">ipmidetectd.conf</a>(5)</p>
<p>http://www.gnu.org/software/freeipmi/</p>
