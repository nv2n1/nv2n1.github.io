---
title: "ipmi-locate(8)"
name: "ipmi-locate"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ipmi-locate/"
description: "IPMI – IPMI probing utility"
---

<p>IPMI – IPMI probing utility</p> <h2>SYNOPSIS</h2>
<pre><code>ipmi-locate [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p><b>Ipmi-locate</b> probes and displays information about a BMC device, such as device addresses or IPMI version support. <b>Ipmi-locate</b> is sometimes used to determine if IPMI can be found on your system. Users are cautioned though, the failure to discover IPMI via <b>Ipmi-locate</b> is not sufficient to disprove that IPMI exists on your system. Your system may not publish such information or may expect clients to communicate at default locations.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Output a help list and exit.</dd> 
<dt><b>--usage</b></dt> 
<dd>Output a usage message and exit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Output the program version and exit.</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;freeipmi-users@gnu.org&gt; or &lt;freeipmi-devel@gnu.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2005-2015 FreeIPMI Core Team</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-freeipmi/">freeipmi</a>(7)</p>
<p>http://www.gnu.org/software/freeipmi/</p>
