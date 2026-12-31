---
title: "ipmi-ping(8)"
name: "ipmi-ping"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ipmi-ping/"
description: "ipmiping – send IPMI Get Authentication Capability request to network hosts"
---

<p>ipmiping – send IPMI Get Authentication Capability request to network hosts</p> <h2>SYNOPSIS</h2>
<pre><code>ipmiping [OPTION...] destination</code></pre><h2>DESCRIPTION</h2>
<p><b>ipmiping</b> uses the IPMI Get Channel Authentication Capabilities request datagram to elicit an IPMI Get Channel Authentication Capabilitiesl response from a remote host. The utility can be used to verify if a remote host supports IPMI. The initial starting sequence number will be randomized. <b>ipmiping</b> will return 0 to the environment if it receives atleast 1 response from the remote host. Otherwise, it exists with a value of 1.</p> <h2>OPTIONS</h2>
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
<dt><b>-r</b> <i>version</i></dt> 
<dd>Specify IPMI version. Available options are &quot;1.5&quot; and &quot;2.0&quot;. Default is to use &quot;1.5&quot;. Note that packets will always be sent with the IPMI 1.5 protocol, but IPMI 1.5 vs IPMI 2.0 relevant fields will be communicated in the Get Channel Authentication Capabilities datagram depending on user choice.</dd>
</dl> <h2>KNOWN ISSUES</h2>
<p>It has been observed that some remote BMCs can get &quot;confused&quot; and delay packet responses if duplicate packets (with duplicate sequence numbers) are sent in succession very quickly. There is no known way to cleanly deal with a &quot;confused&quot; BMC other than the wait awhile.</p>
<p>Unlike <b><a href="/docs/linux/man/8-ping/">ping</a>(8),</b> local network devices (e.g. 127.0.0.1) cannot be &quot;pinged&quot;.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;freeipmi-users@gnu.org&gt; or &lt;freeipmi-devel@gnu.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2007-2015 Lawrence Livermore National Security, LLC. <br/> Copyright (C) 2003-2007 The Regents of the University of California.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.</p> <h2>ORIGIN</h2>
<p>Command and manpage based off <b><a href="/docs/linux/man/8-ping/">ping</a>(8).</b></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-freeipmi/">freeipmi</a>(7), <a href="/docs/linux/man/8-ping/">ping</a>(8), <a href="/docs/linux/man/8-rmcpping/">rmcpping</a>(8)</p>
<p>http://www.gnu.org/software/freeipmi/</p>
