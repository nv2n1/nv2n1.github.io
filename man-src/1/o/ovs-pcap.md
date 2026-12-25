---
title: "ovs-pcap(1)"
name: "ovs-pcap"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ovs-pcap/"
description: "ovs-pcap – print packets from a pcap file as hex"
---

<p>ovs-pcap – print packets from a pcap file as hex</p> <h2>SYNOPSIS</h2>
<p>ovs-pcap file</p><dl> 
<dt>Common options:</dt> 
<dd>[<b>-h</b> | <b>--help</b>] [<b>-V</b> | <b>--version</b>]  </dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>ovs-pcap</b> program reads the pcap <i>file</i> named on the command line and prints each packet's contents as a sequence of hex digits on a line of its own. This format is suitable for use with the <b>ofproto/trace</b> command supported by <b><a href="/docs/linux/man/8-ovs-vswitchd/">ovs-vswitchd</a></b>(8).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd></dd> 
<dt><b>--help</b></dt> 
<dd>Prints a brief help message to the console.</dd> 
<dt><b>-V</b></dt> 
<dd></dd> 
<dt><b>--version</b></dt> 
<dd>Prints version information to the console.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ovs-vswitchd/">ovs-vswitchd</a></b>(8), <b>ovs-tcpundump</b>(1), <b><a href="/docs/linux/man/8-tcpdump/">tcpdump</a></b>(8), <b>wireshark</b>(8).</p>
