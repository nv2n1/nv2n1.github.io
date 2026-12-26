---
title: "radsniff(8)"
name: "radsniff"
section: "8"
letter: "r"
url: "/docs/linux/man/8-radsniff/"
description: "radsniff – dump radius protocol"
---

<p>radsniff – dump radius protocol</p> <h2>SYNOPSIS</h2>
<pre><code>radsniff [-c count] [-d directory] [-F] [-f filter] [-h] [-i interface] [-I filename] [-m] [-p port] [-r requestfilter] [-R responsefilter] [-s secret] [-S] [-w file] [-x]</code></pre><h2>DESCRIPTION</h2>
<p><b>radsniff</b> is a simple wrapper around libpcap. It can also print out the contents of RADIUS packets using the FreeRADIUS dictionaries.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-c <i>count</i></dt> 
<dd>Number of packets to capture.</dd> 
<dt>-d <i>directory</i></dt> 
<dd>Directory where the dictionaries are found.</dd> 
<dt>-F</dt> 
<dd>Filter PCAP file from stdin to stdout. Output file will contain RADIUS packets.</dd> 
<dt>-f <i>filter</i></dt> 
<dd>PCAP filter. (default is udp port 1812 or 1813)</dd> 
<dt>-h</dt> 
<dd>Print usage help information.</dd> 
<dt>-i <i>interface</i></dt> 
<dd>Interface to capture.</dd> 
<dt>-I <i>filename</i></dt> 
<dd>Read packets from filename.</dd> 
<dt>-m</dt> 
<dd>Print packet headers only, not contents.</dd> 
<dt>-p <i>port</i></dt> 
<dd>Listen for packets on port.</dd> 
<dt>-r <i>attribute-filter</i></dt> 
<dd>RADIUS attribute request filter.</dd> 
<dt>-R <i>attribute-filter</i></dt> 
<dd>RADIUS attribute response filter.</dd> 
<dt>-s <i>secret</i></dt> 
<dd>RADIUS secret.</dd> 
<dt>-S</dt> 
<dd>Sort attributes in the packet. Used to compare server results.</dd> 
<dt>-w <i>file</i></dt> 
<dd>Write output packets to file.</dd> 
<dt>-x</dt> 
<dd>Print out debugging information.   </dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-radiusd/">radiusd</a>(8),pcap(3)</p> <h2>AUTHORS</h2>
<p>Nicolas Baradakis &lt;nicolas.baradakis@cegetel.net&gt;</p>
