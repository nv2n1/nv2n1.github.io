---
title: "rlm_ippool_tool(8)"
name: "rlm_ippool_tool"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rlm_ippool_tool/"
description: "rlm_ippool_tool – dump the contents of the FreeRadius ippool database files"
---

<p>rlm_ippool_tool – dump the contents of the FreeRadius ippool database files</p> <h2>SYNOPSIS</h2>
<p>If an ipaddress is specified then that address is used to limit the actions or output.</p><p>rlm_ippool_tool [-a] [-c] [-o] [-v] session-db index-db [ipaddress]</p><p>Mark the entry nasIP/nasPort as having ipaddress</p><p>rlm_ippool_tool -n session-db index-db ipaddress nasIP nasPort</p><p>Update old format database to new.</p><p>rlm_ippool_tool -u session-db new-session-db</p><h2>DESCRIPTION</h2>
<p><b>rlm_ippool_tool</b> dumps the contents of the FreeRADIUS ippool databases for analyses or for removal of active (stuck?) entries.</p>
<p>Or with the <b>-n</b> argument adds a usage entry to the FreeRADIUS ippool databases.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt>-a</dt> 
<dd>Print all active entries.</dd> 
<dt>-c</dt> 
<dd>Report number of active entries.</dd> 
<dt>-r</dt> 
<dd>Remove active entries.</dd> 
<dt>-v</dt> 
<dd>Verbose report of all entries.</dd> 
<dt>-o</dt> 
<dd>Assume old database format (nas/port pair, not md5 output).</dd> 
<dt>-n</dt> 
<dd>Mark the entry nasIP/nasPort as having ipaddress.</dd> 
<dt>-u</dt> 
<dd>Update old format database to new.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Given the syntax in the FreeRadius radiusd.conf:</p>
<dl> 
 
<dd> <pre> ippool myippool {
	range-start = 192.0.2.0
	range-stop = 192.0.2.255
	[...]
	session-db = ${raddbdir}/ip-pool.db
	ip-index = ${raddbdir}/ip-index.db
 }</pre> </dd>
</dl>
<p>To see the number of active entries in this pool, use:</p>
<dl> 
 
<dd> <pre> $ rlm_ippool_tool -c ip-pool.db ip-index.db
 13</pre> </dd>
</dl>
<p>To see all active entries in this pool, use:</p>
<dl> 
 
<dd> <pre> $ rlm_ippool_tool -a ip-pool.db ip-index.db
 192.0.2.5
 192.0.2.82
 192.0.2.244
 192.0.2.57
 192.0.2.120
 192.0.2.27
 [...]</pre> </dd>
</dl>
<p>To see all information about the active entries in the use, use:</p>
<dl> 
 
<dd> <pre> $ rlm_ippool_tool -av ip-pool.db ip-index.db
 NAS:172.16.1.1 port:0x2e8 - ipaddr:192.0.2.5 active:1 cli:0 num:1
 NAS:172.16.1.1 port:0x17c - ipaddr:192.0.2.82 active:1 cli:0 num:1
 NAS:172.16.1.1 port:0x106 - ipaddr:192.0.2.244 active:1 cli:0 num:1
 NAS:172.16.1.1 port:0x157 - ipaddr:192.0.2.57 active:1 cli:0 num:1
 NAS:172.16.1.1 port:0x2d8 - ipaddr:192.0.2.120 active:1 cli:0 num:1
 NAS:172.16.1.1 port:0x162 - ipaddr:192.0.2.27 active:1 cli:0 num:1
 [...]</pre> </dd>
</dl>
<p>To see only information of one entry, use:</p>
<dl> 
 
<dd> <pre> $ rlm_ippool_tool -v ip-pool.db ip-index.db 192.0.2.1
 NAS:172.16.1.1 port:0x90 - ipaddr:192.0.2.1 active:0 cli:0 num:0</pre> </dd>
</dl>
<p>To add an IP address usage entry, use:</p>
<dl> 
 
<dd> <pre> $ rlm_ippool_tool -n ip-pool.db ip-index.db 192.0.0.1 172.16.1.1 0x90
 rlm_ippool_tool: Allocating ip to nas/port: 172.16.1.1/144
 rlm_ippool_tool: num: 1
 rlm_ippool_tool: Allocated ip 192.0.2.1 to client on nas 172.16.1.1,port 144</pre>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-radiusd/">radiusd</a>(8)</p> <h2>AUTHORS</h2>
<p>Currently part of the FreeRADIUS Project (http://www.freeradius.org) Originally by Edwin Groothuis, edwin@mavetju.org (http://www.mavetju.org)</p>
<p>Mailing list details are at http://www.freeradius.org/</p>
