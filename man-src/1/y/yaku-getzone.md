---
title: "yaku-getzone(1)"
name: "yaku-getzone"
section: "1"
letter: "y"
url: "/docs/linux/man/1-yaku-getzone/"
description: "yaku-getzone – zone transfer (AXFR) tool for yaku-ns"
---

<p>yaku-getzone – zone transfer (AXFR) tool for yaku-ns</p> <h2>SYNOPSIS</h2>
<p>yaku-getzone -z &lt;zone&gt; -s &lt;server IP&gt; [-p &lt;port&gt;]</p><dl> 
<dt><b>-z</b></dt> 
<dd>The zone to download.</dd> 
<dt><b>-s</b></dt> 
<dd>The IP address of the master server.</dd> 
<dt><b>-p</b></dt> 
<dd>Specify a different destination port, the default is port 53.</dd>
</dl><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>yaku-getzone</b> zone transfer tool. This is a trivial utility that performs an AXFR request over TCP to some primary DNS server and produces as output the zone in a format compatible with the Yaku-NS configuration file. You can use it to create a rudimental secondary DNS (slave).</p>  <h2>Initiate zone transfer for the test.org zone from the DNS server 1.2.3.4</h2>
<p>yaku-getzone -z test.org -s 1.2.3.4 &gt; slave-db.test.org</p>
<p>Then you need to send a SIGHUP to Yaku-NS to force a local RRs reload. Obviously you need to add an include keyword in the yaku-ns.conf to include the zone. See the example configuration file for more information.</p> <h2>SEE ALSO</h2>
<p><b>yaku-ns</b>(1).</p> <h2>AUTHOR</h2>
<p>yaku-getzone was written by Salvatore Sanfilippo &lt;antirez@gmail.com&gt;.</p>
<p>This manual page was written by Gürkan Myczko &lt;alex@aiei.ch&gt;, for the Debian project (but may be used by others).</p>
