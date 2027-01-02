---
title: "snmpsim-mib2dev(1)"
name: "snmpsim-mib2dev"
section: "1"
letter: "s"
url: "/docs/linux/man/1-snmpsim-mib2dev/"
description: "snmpsim-mib2dev – converts MIB modules into SNMP Simulator data files"
---

<p><code>snmpsim-mib2dev</code> – converts MIB modules into SNMP Simulator data files</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>snmpsim-mib2dev</code></td> <td>[<code>--help</code>] [...]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>snmpsim-mib2dev</code> takes MIB module in PySNMP format and produces data file for SNMP Simulator to playback. It chooses random values or can ask for them interactively. It is able to fill SNMP conceptual tables with consistent indices. The produced data files can then be used with snmpsimd(1)</p> <h2>SEE ALSO</h2>
<p>snmpsimd(1), snmprec(1), snmpsim-datafile(1).</p>
<p>For more documentation about <code>snmpsim-mib2dev</code>, have a look at /usr/share/doc/snmpsim/README.txt or <a href="http://snmpsim.sourceforge.net/simulation-based-on-mibs.html">Simulation based on MIBs</a>.</p>
