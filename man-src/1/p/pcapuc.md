---
title: "pcapuc(1)"
name: "pcapuc"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcapuc/"
description: "pcapuc – filter a pcap for IP addresses"
---

<p>pcapuc – filter a pcap for IP addresses</p> <h2>SYNOPSIS</h2>
<pre><code>pcapuc
[OPTIONS]...</code></pre><h2>DESCRIPTION</h2>
<p><b>pcapuc</b> parses an input pcap file and prints unique IP addresses and the number of packets each IP address appeared in. Optionally, <b>pcapuc</b> can limit its output to addresses that only appear in the source address field of the IP header, addresses that only appear in the destination address field, or sets of IP addresses that appear in the source and destination address fields.</p> <h2>PCAPNET OPTIONS</h2>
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
<dt><b>-S</b></dt> 
<dd>count source IP addresses only</dd> 
<dt><b>-D</b></dt> 
<dd>count destination IP addresses only</dd> 
<dt><b>-P</b></dt> 
<dd>count pairs of IP addresses</dd> 
<dt><b>-C</b></dt> 
<dd>output only the number of unique IP addresses or IP address pairs</dd>
</dl>
