---
title: "sc_warts2pcap(1)"
name: "sc_warts2pcap"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sc_warts2pcap/"
description: "sc_warts2pcap – write packets included in warts object to a pcap file."
---

<p><code>sc_warts2pcap</code> – write packets included in warts object to a pcap file.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sc_warts2pcap</code></td> <td>[<code>-o</code> <var>outfile</var>] [<code>-s</code> <var>sort</var>] [<var>file ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>sc_warts2pcap</code> utility provides the ability to extract packets embedded in the tbit, sting, and sniff warts objects and write them to a pcap file, which can be read by tcpdump and wireshark. The options are as follows:</p>
<dl> 
<dt><code>-o</code> <var>outfile</var></dt> 
<dd>specifies the name of the output file. If no output file is specified, it will be written to the standard output, provided that it is not a tty.</dd> 
<dt><code>-o</code> <var>sort</var></dt> 
<dd>specifies how the pcap records (packets) are sorted before being written out. By default, no sorting is applied; the packets are grouped as they are in the warts file. If packet sorting is specified, the packets are written out in timestamp order. Note that this operation requires the packets to be read into memory to be sorted, so it will require a corresponding amount of memory to complete.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The command:</p>
<p>sc_warts2pcap -o output.pcap file1.warts file2.warts</p>
<p>will read the packet objects from file1.warts, and then file2.warts, and write them to output.pcap.</p>
<p>The command:</p>
<p>gzcat file1.warts.gz | sc_warts2pcap -s packet &gt;file1.pcap</p>
<p>will read the contents of the uncompressed warts file supplied on stdin, sort the packets by their timestamp, and then write the output to file1.pcap.</p> <h2>SEE ALSO</h2>
<p>scamper(1), tcpdump(1)</p> <h2>AUTHORS</h2>
<p><code>sc_warts2pcap</code> was written by Stephen Eichler and Matthew Luckie.</p>
