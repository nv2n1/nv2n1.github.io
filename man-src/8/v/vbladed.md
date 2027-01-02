---
title: "vbladed(8)"
name: "vbladed"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vbladed/"
description: "vblade, vbladed – export data via ATA over Ethernet"
---

<p>vblade, vbladed – export data via ATA over Ethernet</p> <h2>SYNOPSIS</h2>
<pre><code>vblade [ -m mac[,mac...] ] shelf slot netif filename</code></pre><h2>DESCRIPTION</h2>
<p>The <i>vblade</i> command starts a process that uses raw sockets to perform ATA over Ethernet, acting like a virtual EtherDrive (R) blade.</p>
<p>The <i>vbladed</i> script can be used to daemonize the vblade process, detaching it from your terminal and sending its output to the system logs.</p> <h3>Arguments</h3>
<dl> 
<dt><b>shelf</b></dt> 
<dd>This should be the shelf address (major AoE address) of the AoE device to create.</dd> 
<dt><b>slot</b></dt> 
<dd>This should be the slot address (minor AoE address) of the AoE device to create.</dd> 
<dt><b>netif</b></dt> 
<dd>The name of the ethernet network interface to use for AoE communications.</dd> 
<dt><b>filename</b></dt> 
<dd>The name of the regular file or block device to export.</dd>
</dl> <h3>Options</h3>
<dl> 
<dt><b>-b</b></dt> 
<dd>The -b flag takes an argument, the advertised buffer count, specifying the maximum number of outstanding messages the server can queue for processing.</dd> 
<dt><b>-d</b></dt> 
<dd>The -d flag selects O_DIRECT mode for accessing the underlying block device.</dd> 
<dt><b>-s</b></dt> 
<dd>The -s flag selects O_SYNC mode for accessing the underlying block device, so all writes are committed to disk before returning to the client.</dd> 
<dt><b>-r</b></dt> 
<dd>The -r flag restricts the export of the device to be read-only.</dd> 
<dt><b>-m</b></dt> 
<dd>The -m flag takes an argument, a comma separated list of MAC addresses permitted access to the vblade. A MAC address can be specified in upper or lower case, with or without colons.</dd> 
<dt><b>-o</b></dt> 
<dd>The -o flag takes an argument, the number of sectors at the beginning of the exported file that are excluded from AoE export (default zero).</dd> 
<dt><b>-l</b></dt> 
<dd>The -l flag takes an argument, the number of sectors to export. Defaults to the file size in sectors minus the offset.</dd>
</dl> <h2>EXAMPLE</h2>
<p>In this example, the root user on a host named <i>nai</i> exports a file named &quot;3TB&quot; to the LAN on eth0 using AoE shelf address 11 and slot address 1. The process runs in the foreground. Using <i>vbladed</i> would have resulted in the process running as a daemon in the background.</p>
<dl> 
 
<dd> <pre>nai:~# vblade 11 1 eth0 /data/3TB</pre> </dd>
</dl> <h2>NOTES AND WARNINGS</h2>
<p>Users of Jumbo frames should read the README file distributed with <i>vblade</i> to learn about a workaround for kernel buffering limitations.</p>
<p>At least one AoE initiator (WinAoE) has been found to enforce legacy CHS geometry for drives by discarding sectors. You should ensure that the underlying regular file or block device size is a multiple of 8225280 bytes (255 heads, 63 sectors/track, 512 bytes/sector) if you encounter filesystem corruption.</p> <h2>REPORTING BUGS</h2>
<p>Please report bugs to the aoetools-discuss mailing list.</p> <h2>AUTHOR</h2>
<p>Brantley Coile (brantley@coraid.com)</p>
