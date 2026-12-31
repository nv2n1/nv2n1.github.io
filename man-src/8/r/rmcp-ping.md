---
title: "rmcp-ping(8)"
name: "rmcp-ping"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rmcp-ping/"
description: "rmcpping – send RMCP Ping to network hosts"
---

<p>rmcpping – send RMCP Ping to network hosts</p> <h2>SYNOPSIS</h2>
<pre><code>rmcpping [OPTION...] destination</code></pre><h2>DESCRIPTION</h2>
<p><b>rmcpping</b> uses the RMCP Ping request datagram to elicit an RMCP Pong response from a remote host. The utility can be used to verify if a remote host supports RMCP or IPMI. The initial starting sequence number will be randomized. <b>rmcpping</b> will return 0 to the environment if it receives atleast 1 response from the remote host. Otherwise, it exits with a value of 1.</p> <h2>OPTIONS</h2>
<p>The following options are available</p>
<dl> 
<dt><b>-h</b></dt> 
<dd>Output help menu.</dd> 
<dt><b>-V</b></dt> 
<dd>Output version.</dd> 
<dt><b>-c</b> <i>count</i></dt> 
<dd>Stop after sending <i>count</i> packets.</dd> 
<dt><b>-i</b> <i>interval</i></dt> 
<dd>Wait <i>interval</i> seconds between sending each packet. The default is to wait for one second between each packet.</dd> 
<dt><b>-I</b> <i>interface address</i></dt> 
<dd>Set source address to specified interface address. Argument may be numeric IP address or name of device.</dd> 
<dt><b>-t</b> <i>timeout</i></dt> 
<dd>Time to wait for a response, in seconds. Default is five seconds.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose output.</dd> 
<dt><b>-s</b> <i>num</i></dt> 
<dd>Specify an initial starting sequence number. The default is to use a random initial sequence number.</dd> 
<dt><b>-d</b></dt> 
<dd>Turn on debugging.</dd>
</dl> <h2>KNOWN ISSUES</h2>
<p>It has been observed that some remote BMCs can get &quot;confused&quot; and delay packet responses if duplicate packets (with duplicate sequence numbers) are sent in succession very quickly. There is no known way to cleanly deal with a &quot;confused&quot; BMC other than the wait awhile.</p>
<p>Unlike <b><a href="/docs/linux/man/8-ping/">ping</a>(8),</b> local network devices (e.g. 127.0.0.1) cannot be &quot;pinged&quot;.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;freeipmi-users@gnu.org&gt; or &lt;freeipmi-devel@gnu.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2007-2015 Lawrence Livermore National Security, LLC. <br/> Copyright (C) 2003-2007 The Regents of the University of California.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.</p> <h2>ORIGIN</h2>
<p>Command and manpage based off <b><a href="/docs/linux/man/8-ping/">ping</a>(8).</b></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-freeipmi/">freeipmi</a>(7), <a href="/docs/linux/man/8-ping/">ping</a>(8), <a href="/docs/linux/man/8-ipmiping/">ipmiping</a>(8)</p>
<p>http://www.gnu.org/software/freeipmi/</p>
