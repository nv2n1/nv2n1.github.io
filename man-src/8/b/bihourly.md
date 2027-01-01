---
title: "bihourly(8)"
name: "bihourly"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bihourly/"
description: "bihourly – track ethernet/ip address pairs"
---

<p>bihourly – track ethernet/ip address pairs</p> <h2>SYNOPSIS</h2>
<pre><code>bihourly</code></pre><h2>DESCRIPTION</h2>
<p><b>bihourly</b> is a script that automates the operation of <b><a href="/docs/linux/man/8-arpsnmp/">arpsnmp</a>(8)</b> by executing <b>arpfetch(8)</b> on a series of hostnames and then sending the results to <b><a href="/docs/linux/man/8-arpsnmp/">arpsnmp</a>(8)</b> for analysis.</p>
<p>The result is a report of the current pairings between ip addresses and the corresponding ethernet address of the network hardware as reported by <b>snmpwalk(8).</b> Activity is logged and noted changes are reported by email.</p>
<p>In its working directory <b>bihourly</b> expects a file named <i>list</i> which contains a space separated list of hostnames to be queried and a file named <i>cname</i> which holds the SNMP community name by which to query these hosts.</p>
<p>Contrary to the name, <b>bihourly</b> does not run twice every hour. It runs once each time it is invoked. For repeated operation <b>bihourly</b> must be invoked on a periodic basis by a program like <b>cron(1).</b></p> <h2>FILES</h2>
<pre>/var/lib/arpwatch - default working directory
list - file containing names of hosts to query
cname - file containing the SNMP community name by which to query</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-arpsnmp/">arpsnmp</a></b>(8), <b>arpfetch(8),</b> <b>snmpwalk</b>(8), <b><a href="/docs/linux/man/8-cron/">cron</a></b>(8)</p> <h2>BUGS</h2>
<p>Please send bug reports to arpwatch@ee.lbl.gov.</p> <h2>AUTHORS</h2>
<p>Craig Leres of the Lawrence Berkeley National Laboratory Network Research Group, University of California, Berkeley, CA.</p>
<p>The current version is available via anonymous ftp:</p>

<p><i>ftp://ftp.ee.lbl.gov/arpwatch.tar.gz</i></p>
<p>This manual page was contributed by Hugo Graumann.</p>
