---
title: "pcapip(1)"
name: "pcapip"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcapip/"
description: "pcapip – filter a pcap for IP addresses"
---

<p>pcapip – filter a pcap for IP addresses</p> <h2>SYNOPSIS</h2>
<pre><code>pcapip
[OPTIONS]...</code></pre><h2>DESCRIPTION</h2>
<p><b>pcapip</b> filters an input pcap file based on a file containing IP addresses to be matched.</p> <h2>PCAPNET OPTIONS</h2>
<dl> 
<dt><b>-i </b><i>interface</i></dt> 
<dd>Input interface to read packets from.</dd> 
<dt><b>-r </b><i>pcap file</i></dt> 
<dd>Dump file to read packets from.</dd> 
<dt><b>-w </b><i>pcap file</i></dt> 
<dd>Dump file to write filtered packets to.</dd> 
<dt><b>-f </b><i>expression</i></dt> 
<dd>BPF expression which selects packets to be filtered.</dd> 
<dt><b>-s </b><i>snaplen</i></dt> 
<dd>Capture <i>snaplen</i> bytes of data from each packet.</dd> 
<dt><b>-p</b></dt> 
<dd>Disable promiscuous mode sniffing.</dd>
</dl> <h2>PROGRAM OPTIONS</h2>
<dl> 
<dt><b>-l </b><i>file</i></dt> 
<dd>File containing list of IP addresses, one per line.</dd>
</dl>
