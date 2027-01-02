---
title: "pcapdump(1)"
name: "pcapdump"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcapdump/"
description: "pcapdump – dedicated packet capture utility"
---

<p>pcapdump – dedicated packet capture utility</p> <h2>SYNOPSIS</h2>
<pre><code>pcapdump
[OPTIONS]...</code></pre><h2>DESCRIPTION</h2>
<p><b>pcapdump</b> captures packets from a network interface and writes them to a dumpfile. The filename argument given to <b>-w</b> will be formatted by <b><a href="/docs/linux/man/3-strftime/">strftime</a>(3)</b>.</p> <h2>PCAPNET OPTIONS</h2>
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
<dt><b>-u </b><i>owner</i></dt> 
<dd>Set the output file's owning user to <i>owner</i>.</dd> 
<dt><b>-g </b><i>group</i></dt> 
<dd>Set the output file's owning group to <i>group</i>.</dd> 
<dt><b>-m </b><i>mode</i></dt> 
<dd>Set the output file's mode to <i>mode</i>, specified in octal.</dd> 
<dt><b>-t </b><i>secs</i></dt> 
<dd>Dump file rotation interval in seconds.</dd> 
<dt><b>-c </b><i>count</i></dt> 
<dd>Exit after capturing <i>count</i> packets.</dd> 
<dt><b>-T </b><i>secs</i></dt> 
<dd>Exit after capturing during this amount of seconds.</dd> 
<dt><b>-H </b></dt> 
<dd>Only capture link, network, and transport headers; do not capture application-layer data.</dd> 
<dt><b>-S </b><i>sample value</i></dt> 
<dd>Sample the packet stream by only dumping 1 in every <i>sample value</i> packets.</dd> 
<dt><b>-R </b></dt> 
<dd>Together with -S, sample the packets randomly, not systematically.</dd> 
<dt><b>-P </b><i>pidfile</i></dt> 
<dd>Daemonize the process and write its PID to <i>pidfile</i>.</dd> 
<dt><b>-C </b><i>config file</i></dt> 
<dd>File to read configuration variables from. Instead of passing configuration through the command line, a file can be used to specify values for the <b>bpf</b>, <b>device</b>, <b>filefmt</b>, <b>group</b>, <b>interval</b>, <b>mode</b>, <b>owner</b>, <b>promisc</b>, and <b>snaplen</b> options (not all need to be specified; defaults will be used otherwise). See /usr/share/doc/pcaputils/examples/pcapdump/eth0 for an example.</dd>
</dl>
