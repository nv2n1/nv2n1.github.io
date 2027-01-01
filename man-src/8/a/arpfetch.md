---
title: "arpfetch(8)"
name: "arpfetch"
section: "8"
letter: "a"
url: "/docs/linux/man/8-arpfetch/"
description: "arpfetch – obtain ethernet/ip address pairings via snmp"
---

<p>arpfetch – obtain ethernet/ip address pairings via snmp</p> <h2>SYNOPSIS</h2>
<pre><code>arpfetch host cname</code></pre><h2>DESCRIPTION</h2>
<p><b>arpfetch</b> gets pairings between ip addresses and the ethernet address of the corresponding network card. These pairings are retrieved from other network entities, like routers, by the SNMP protocol using <b><a href="/docs/linux/man/1-snmpwalk/">snmpwalk</a>(1)</b>. Mostly, this program is an agent that is used to get data for <b><a href="/docs/linux/man/8-arpsnmp/">arpsnmp</a>(8)</b>. This fetching of address mappings can be further automated by use of <b>bihourly(8)</b>.</p>
<p>Both command arguments must be present for proper operation. The <i>host</i> argument is the hostname of the network entity being queried and the <i>cname</i> argument is the SNMP community name of the network entity.</p>
<p>The information is presented on <i>stdout</i> in a format compatible with <b><a href="/docs/linux/man/8-arpsnmp/">arpsnmp</a>(8)</b> and <b><a href="/docs/linux/man/8-arpwatch/">arpwatch</a>(8)</b>.</p>
<p>Further information about SNMP can be found in <b><a href="/docs/linux/man/1-snmpcmd/">snmpcmd</a>(1)</b> and <b><a href="/docs/linux/man/5-variables/">variables</a>(5)</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-arpsnmp/">arpsnmp</a></b>(8), <b><a href="/docs/linux/man/8-arpwatch/">arpwatch</a>(8),</b> <b>bihourly</b>(8), <b><a href="/docs/linux/man/1-snmpwalk/">snmpwalk</a></b>(1), <b><a href="/docs/linux/man/1-snmpcmd/">snmpcmd</a></b>(1), <b><a href="/docs/linux/man/5-variables/">variables</a></b>(5)</p> <h2>BUGS</h2>
<p>Please send bug reports to arpwatch@ee.lbl.gov.</p> <h2>AUTHORS</h2>
<p>Craig Leres of the Lawrence Berkeley National Laboratory Network Research Group, University of California, Berkeley, CA.</p>
<p>The current version is available via anonymous ftp:</p>

<p><i>ftp://ftp.ee.lbl.gov/arpwatch.tar.gz</i></p>
<p>This manual page was contributed by Hugo Graumann.</p>
