---
title: "snmpsim-pcap2dev(1)"
name: "snmpsim-pcap2dev"
section: "1"
letter: "s"
url: "/docs/linux/man/1-snmpsim-pcap2dev/"
description: "snmpsim-pcap2dev – converts PCAP captures into SNMP Simulator data files"
---

<p><code>snmpsim-pcap2dev</code> – converts PCAP captures into SNMP Simulator data files</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>snmpsim-pcap2dev</code></td> <td>[<code>--help</code>] [...]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>snmpsim-pcap2dev</code> takes a PCAP file containing a capture of SNMP traffic between a manager and an agent and produces data file for SNMP Simulator to playback. It is also able to do a live capture on a chosen interface. The produced data files can then be used with snmpsimd(1)</p> <h2>SEE ALSO</h2>
<p>snmpsimd(1), snmprec(1), snmpsim-datafile(1).</p>
<p>For more documentation about <code>snmpsim-pcap2dev</code>, have a look at /usr/share/doc/snmpsim/README.txt or <a href="http://snmpsim.sourceforge.net/simulation-based-on-captured-traffic.html">Simulation based on captured network traffic</a>.</p>
