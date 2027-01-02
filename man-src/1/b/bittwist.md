---
title: "bittwist(1)"
name: "bittwist"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bittwist/"
description: "bittwist – pcap based ethernet packet generator"
---

<p><b>bittwist</b> -- pcap based ethernet packet generator</p> <h2>SYNOPSIS</h2>
<pre><code>bittwist [ -djvh ] [ -i interface ] [ -s len ] [ -l loop ] [ -c count ] [ -p pps ] [ -r rate ] [ -t gap ] pcap-file(s)</code></pre><h2>DESCRIPTION</h2>
<p>This document describes the <i>bittwist</i> program, the <i><a href="/docs/linux/man/3-pcap/">pcap</a></i>(3) based Ethernet packet generator. <i>Bittwist</i> is designed to work under Ethernet II (IEEE 802.3) network with an MTU of up to 1500 bytes on 10Mbps (10Base-T), 100Mbps (100BASE-TX), 1Gbps (1000BASE-T), or 10Gbps (10GBASE-T) link speed. Packets are generated from saved <i>tcpdump</i>(1) capture file referred to as trace file in this document. Some familiarity with <i>tcpdump</i>(1) and its basic options are assumed in this document. Since <i>bittwist</i> uses functions provided by <i><a href="/docs/linux/man/3-pcap/">pcap</a></i>(3) library, e.g. <b>pcap_open_live()</b> and <b>pcap_sendpacket()</b>, to write packets onto the network, it may require that you have special privileges, e.g. read access to <i>/dev/bpf*</i> on BSD or root access on Linux, to generate packets or to enumerate network devices with, for example, the <b>-d</b> flag.</p>
<p><i>Bittwist</i> will, if not run with the <b>-s</b> flag, inject each packet up to its actual length (on-wire) instead of its captured length. If the captured length is less than the actual length, <i>bittwist</i> will pad the packet with zeros up to its actual length prior to injection. <i>Bittwist</i> will, if not run with the <b>-p</b>, <b>-r</b>, or <b>-t</b> flag, inject packets from a trace file based on the captured intervals, in particular, the timestamp difference between two adjacent packets, except for the first packet in a trace file, which is always injected immediately. <i>Bittwist</i> is designed to not to interfere with the packet data; it merely read a packet and inject it as is onto the network. If modification is desired prior to injection of a packet, you can use the <i>bittwiste</i>(1) program, which does just that.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>Print a list of network interfaces available.</dd> 
<dt><b>-j</b></dt> 
<dd>Enable jumbo frame with an MTU of up to 9000 bytes. Specify this flag if you wish to send packets with length greater than the typical MTU of 1500 bytes.</dd> 
<dt><b>-v</b></dt> 
<dd>Print timestamp for each packet.</dd> 
<dt><b>-vv</b></dt> 
<dd>Print timestamp and hex data for each packet.</dd> 
<dt><b>-i <i>interface</i></b></dt> 
<dd>Send <i>pcap-file(s)</i> out onto the network through <i>interface</i>.</dd> 
<dt><b>-s <i>len</i></b></dt> 
<dd>Packet length to send (in bytes). Set <i>len</i> to:</dd>
<dd><b> 0</b> : Send the actual packet length. This is the default. <br/> <b>-1</b> : Send the captured length.</dd> 
 
<dd>or any other value from 14 to 9014. Value greater than 1514 requires -j flag to be specified.</dd></dl>
<dl> 
<dt><b>-l <i>loop</i></b></dt> 
<dd>Send <i>pcap-file(s)</i> out onto the network for <i>loop</i> times. Set <i>loop</i> to 0 to send <i>pcap-file(s)</i> until stopped. To stop, type Control-C.</dd> 
<dt><b>-c <i>count</i></b></dt> 
<dd>Send up to <i>count</i> packets. Default is to send all packets from <i>pcap-file(s)</i>.</dd> 
<dt><b>-p <i>pps</i></b></dt> 
<dd>Send <i>pps</i> packets per second. Value for <i>pps</i> must be between 1 to 1000000. This flag takes precedence over the <b>-r</b> flag.</dd> 
<dt><b>-r <i>rate</i></b></dt> 
<dd>Limit the sending to <i>rate</i> Mbps. Value for <i>rate</i> must be between 0 to 10000. This flag is intended to set the desired packet throughput. If you want to send packets at line rate of 1000 Mbps, try <b>-r</b> 1000. If you want to send packets without rate limit, try <b>-r</b> 0. This flag is typically used with <b>-l</b> 0 to send <i>pcap-file(s)</i> until stopped. This flag takes precedence over the <b>-t</b> flag.</dd> 
<dt><b>-t <i>gap</i></b></dt> 
<dd>Set inter-packet <i>gap</i> in seconds, ignoring the captured interval between packets in <i>pcap-file(s)</i>. Value for <i>gap</i> must be between 1 to 86400.</dd> 
<dt><b>-h</b></dt> 
<dd>Print version information and usage.</dd>
</dl> <h2>SEE ALSO</h2>
<p>bittwiste(1), <a href="/docs/linux/man/3-pcap/">pcap</a>(3), tcpdump(1)</p> <h2>BUGS</h2>
<p>File your bug report and send to:</p>
<dl> 
 
<dd>Addy Yeow &lt;ayeowch@gmail.com&gt;</dd>
</dl>
<p>Make sure you are using the latest stable version before submitting your bug report.</p>
<p>If you run <i>bittwist</i> with <b>-r</b> flag, <b>pcap_sendpacket</b>() may return an error with the following error string:</p>
<dl> 
 
<dd>send: No buffer space available</dd>
</dl>
<p>We recommend that you adjust the value for <b>-r</b> flag to limit the packet throughput to a lower level that is supported by your interface, e.g. start from <b>-r</b> 10 to inject packets at a maximum rate of 10Mbps and adjust the value accordingly.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006 - 2024 Addy Yeow &lt;ayeowch@gmail.com&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301, USA.</p> <h2>AUTHORS</h2>
<p>Original author and current maintainer:</p>
<dl> 
 
<dd>Addy Yeow</dd>
</dl>
<p>The current version is available from https://bittwist.sourceforge.io</p>
