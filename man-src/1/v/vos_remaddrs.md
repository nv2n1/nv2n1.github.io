---
title: "vos_remaddrs(1)"
name: "vos_remaddrs"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vos_remaddrs/"
description: "vos_remaddrs – removes a file server machine's entry from the VLDB"
---

<p>vos_remaddrs – removes a file server machine's entry from the VLDB</p> <h2>SYNOPSIS</h2>
<p>vos remaddrs -uuid &lt;UUID of server&gt; [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-verbose] [-encrypt] [-noresolve] [-config &lt;config directory&gt;] [-help]</p><p>vos rema -u &lt;UUID of server&gt; [-c &lt;cell name&gt;] [-noa] [-l] [-v] [-e] [-nor] [-co &lt;config directory&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>vos remaddrs</b> command removes a server entry from the Volume Location Database (VLDB). There must be no VLDB entries that list the machine as a site for any version of a volume. If necessary, use the <b>vos move</b> or <b>vos remove</b> command to move or remove volumes. It is appropriate to remove a VLDB server entry when removing the corresponding file server machine from service.</p>
<p>To display all VLDB server entries, use the <b>vos listaddrs</b> command.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-uuid</b> &lt;<i>UUID of server</i>&gt;</dt> 
<dd>The unique ID as provided by the &quot;vos listaddrs -printuuid&quot; command.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command removes the VLDB server entry for the file server with the addresses 192.12.107.214 and 10.47.11.17.</p>

<pre>   $ vos remaddrs -uuid 008f157e-bad0-157c-0ffee-357c4d1faa77 -verbose
   vos: Removing UUID with addresses:
   UUID: 008f157e-bad0-157c-0ffee-357c4d1faa77
   192.12.107.214
   10.47.11.17
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>Issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on each database server machine.</p> <h2>SEE ALSO</h2>
<p><b>CellServDB</b>(5), <b>UserList</b>(5), <b>fileserver</b>(8), <b>vos</b>(1), <b>vos_listaddrs</b>(1), <b>vos_setaddrs</b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2014 Sine Nomine Associates. All Rights Reserved.</p>
<p>This documentation is covered by the BSD License as written in the doc/LICENSE file. This man page was written by Michael Meffie for OpenAFS.</p>
