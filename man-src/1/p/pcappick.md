---
title: "pcappick(1)"
name: "pcappick"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcappick/"
description: "pcappick – pick specific frames out of a pcap file by number"
---

<p>pcappick – pick specific frames out of a pcap file by number</p> <h2>SYNOPSIS</h2>
<pre><code>pcappick
[OPTIONS]...</code></pre><h2>DESCRIPTION</h2>
<p><b>pcappick</b> reads an input pcap file and picks a specific frame to output.</p> <h2>PCAPNET OPTIONS</h2>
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
<dt><b>-c </b><i>number</i></dt> 
<dd>Frame number to pick.</dd>
</dl>
