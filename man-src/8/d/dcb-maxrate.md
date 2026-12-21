---
title: "dcb-maxrate(8)"
name: "dcb-maxrate"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dcb-maxrate/"
description: "dcb-maxrate – show / manipulate port maxrate settings of the DCB (Data Center Bridging) subsystem"
---

<p>dcb-maxrate – show / manipulate port maxrate settings of the DCB (Data Center Bridging) subsystem</p> <h2>SYNOPSIS</h2>
<p>dcb [ OPTIONS ] maxrate { COMMAND | help }</p><p>dcb maxrate show dev DEV [ tc-maxrate ]</p><p>dcb maxrate set dev DEV [ tc-maxrate RATE-MAP ]</p><p>RATE-MAP := [ RATE-MAP ] RATE-MAPPING</p><p>RATE-MAPPING := { TC | all }:RATE</p><p>TC := { 0 .. 7 }</p><p>RATE := { INTEGER[bit] | INTEGERKbit | INTEGERMib | ... }</p><h2>DESCRIPTION</h2>
<p><b>dcb maxrate</b> is used to configure and inspect maximum rate at which traffic is allowed to egress from a given traffic class.</p>
 <h2>PARAMETERS</h2>
<p>The following describes only the write direction, i.e. as used with the <b>set</b> command. For the <b>show</b> command, the parameter name is to be used as a simple keyword without further arguments. This instructs the tool to show the value of a given parameter. When no parameters are given, the tool shows the complete maxrate configuration.</p>

<dl> 
<dt><b>tc-maxrate <i>RATE-MAP</i></b></dt> 
<dd><i>RATE-MAP</i> uses the array parameter syntax, see <b><a href="/docs/linux/man/8-dcb/">dcb</a></b>(8) for details. Keys are TC indices, values are traffic rates in bits per second. The rates can use the notation documented in section PARAMETERS at <b><a href="/docs/linux/man/8-tc/">tc</a></b>(8). Note that under that notation, &quot;bit&quot; stands for bits per second whereas &quot;b&quot; stands for bytes per second. When showing, the command line option <b>-i</b> toggles between using decadic and ISO/IEC prefixes.  </dd>
</dl> <h2>EXAMPLE &amp; USAGE</h2>
<p>Set rates of all traffic classes to 25Gbps, except for TC 6, which will have the rate of 100Gbps:</p>

<p># dcb maxrate set dev eth0 tc-maxrate all:25Gbit 6:100Gbit</p>
<p>Show what was set:</p>

<p># dcb maxrate show dev eth0 <br/> tc-maxrate 0:25Gbit 1:25Gbit 2:25Gbit 3:25Gbit 4:25Gbit 5:25Gbit 6:100Gbit 7:25Gbit</p>
 <h2>EXIT STATUS</h2>
<p>Exit status is 0 if command was successful or a positive integer upon failure.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-dcb/">dcb</a></b>(8)</p>
 <h2>REPORTING BUGS</h2>
<p>Report any bugs to the Network Developers mailing list <b>&lt;netdev@vger.kernel.org&gt;</b> where the development and maintenance is primarily done. You do not have to be subscribed to the list to send a message there.</p>
 <h2>AUTHOR</h2>
<p>Petr Machata &lt;me@pmachata.org&gt;</p>
