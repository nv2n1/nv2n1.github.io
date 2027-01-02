---
title: "snmptrapfmthdlr(8)"
name: "snmptrapfmthdlr"
section: "8"
letter: "s"
url: "/docs/linux/man/8-snmptrapfmthdlr/"
description: "snmptrapfmthdlr – Trap handler for receiving SNMP Traps"
---

<p>snmptrapfmthdlr – Trap handler for receiving SNMP Traps</p> <h2>SYNOPSIS</h2>
<pre><code>snmptrapfmthdlr</code></pre><h2>DESCRIPTION</h2>
<p>Snmptrapfmthdlr is an application that receives SNMP traps from snmptrapd as a trap handler. The trap data is then forwarded to a local pipe from which a formatting application picks it up and does further processing. The formatting application is snmptrapfmt.</p> <h2>FILES</h2>
<p><b>/etc/snmp/snmptrapd.conf</b> is the configuration file of the snmptrapd daemon, which calls the trap handler snmptrapfmthdlr.</p>
<p><b>/usr/sbin/snmptrapfmt</b> is the executable of the formatting application.</p>
<p><b>/usr/sbin/snmptrapfmthdlr</b> is the executable of the trap handler.</p>
<p><b>/var/run/snmptrapfmt.p</b> is the communication pipe between the trap handler snmptrapfmthdlr and the formatter snmptrapfmt.</p>
<p><b>/var/tmp/snmptrapfmt.trc</b> is the error file of the application.</p> <h2>SEE ALSO</h2>
<p>snmptrapfmt(8)</p>
