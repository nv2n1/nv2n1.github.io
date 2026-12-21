---
title: "dcb-ets(8)"
name: "dcb-ets"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dcb-ets/"
description: "dcb-ets – show / manipulate ETS (Enhanced Transmission Selection) settings of the DCB (Data Center Bridging) subsystem"
---

<p>dcb-ets – show / manipulate ETS (Enhanced Transmission Selection) settings of the DCB (Data Center Bridging) subsystem</p> <h2>SYNOPSIS</h2>
<p>dcb [ OPTIONS ] ets { COMMAND | help }</p><p>dcb ets show dev DEV [ willing ] [ ets-cap ] [ cbs ] [ tc-tsa ] [ reco-tc-tsa ] [ pg-bw ] [ tc-bw ] [ reco-tc-bw ] [ prio-tc ] [ reco-prio-tc ]</p><p>dcb ets set dev DEV [ willing { on | off } ] [ { tc-tsa | reco-tc-tsa } TSA-MAP ] [ { pg-bw | tc-bw | reco-tc-bw } BW-MAP ] [ { prio-tc | reco-prio-tc } PRIO-MAP ]</p><p>TSA-MAP := [ TSA-MAP ] TSA-MAPPING</p><p>TSA-MAPPING := { TC | all }:{ strict | cbs | ets | vendor }</p><p>BW-MAP := [ BW-MAP ] BW-MAPPING</p><p>BW-MAPPING := { TC | all }:INTEGER</p><p>PRIO-MAP := [ PRIO-MAP ] PRIO-MAPPING</p><p>PRIO-MAPPING := { PRIO | all }:TC</p><p>TC := { 0 .. 7 }</p><p>PRIO := { 0 .. 7 }</p><h2>DESCRIPTION</h2>
<p><b>dcb ets</b> is used to configure Enhanced Transmission Selection attributes through Linux DCB (Data Center Bridging) interface. ETS permits configuration of mapping of priorities to traffic classes, traffic selection algorithm to use per traffic class, bandwidth allocation, etc.</p>
<p>Two DCB TLVs are related to the ETS feature: a configuration and recommendation values. Recommendation values are named with a prefix <b>reco-,</b> while the configuration ones have plain names.</p>
 <h2>PARAMETERS</h2>
<p>For read-write parameters, the following describes only the write direction, i.e. as used with the <b>set</b> command. For the <b>show</b> command, the parameter name is to be used as a simple keyword without further arguments. This instructs the tool to show the value of a given parameter. When no parameters are given, the tool shows the complete ETS configuration.</p>

<dl> 
<dt><b>ets-cap</b></dt> 
<dd>A read-only property that shows the number of supported ETS traffic classes.  </dd> 
<dt><b>cbs</b></dt> 
<dd>A read-only property that is enabled if the driver and the hardware support the CBS Transmission Selection Algorithm.  </dd> 
<dt><b>willing { <b>on</b> | <b>off</b> }</b></dt> 
<dd>Whether local host should accept configuration from peer TLVs.  </dd> 
<dt><b>prio-tc <i>PRIO-MAP</i></b></dt> 
 
<dt><b>reco-prio-tc <i>PRIO-MAP</i></b></dt> 
<dd><i>PRIO-MAP</i> uses the array parameter syntax, see <b><a href="/docs/linux/man/8-dcb/">dcb</a></b>(8) for details. Keys are priorities, values are traffic classes. For each priority, sets a TC where traffic with that priority is directed to.  </dd> 
<dt><b>tc-tsa <i>TSA-MAP</i></b></dt> 
 
<dt><b>reco-tc-tsa <i>TSA-MAP</i></b></dt> 
<dd><i>TSA-MAP</i> uses the array parameter syntax, see <b><a href="/docs/linux/man/8-dcb/">dcb</a></b>(8) for details. Keys are TCs, values are Transmission Selection Algorithm (TSA) keywords described below. For each TC, sets an algorithm used for deciding how traffic queued up at this TC is scheduled for transmission. Supported TSAs are: <p><b>strict</b> - for strict priority, where traffic in higher-numbered TCs always takes precedence over traffic in lower-numbered TCs. <br/> <b>ets</b> - for Enhanced Traffic Selection, where available bandwidth is distributed among the ETS-enabled TCs according to the weights set by <b>tc-bw</b> and <b>reco-tc-bw,</b> respectively. <br/> <b>cbs</b> - for Credit Based Shaper, where traffic is scheduled in a strict manner up to the limit set by a shaper. <br/> <b>vendor</b> - for vendor-specific traffic selection algorithm.</p>  </dd> 
<dt><b>tc-bw <i>BW-MAP</i></b></dt> 
 
<dt><b>reco-tc-bw <i>BW-MAP</i></b></dt> 
<dd><i>BW-MAP</i> uses the array parameter syntax, see <b><a href="/docs/linux/man/8-dcb/">dcb</a></b>(8) for details. Keys are TCs, values are integers representing percent of available bandwidth given to the traffic class in question. The value should be 0 for TCs whose TSA is not <b>ets</b>, and the sum of all values shall be 100. As an exception to the standard wording, a configuration with no <b>ets</b> TCs is permitted to sum up to 0 instead.  </dd> 
<dt><b>pg-bw <i>BW-MAP</i></b></dt> 
<dd>The precise meaning of <b>pg-bw</b> is not standardized, but the assumption seems to be that the same scheduling process as on the transmit side is applicable on receive side as well, and configures receive bandwidth allocation for <b>ets</b> ingress traffic classes (priority groups).  </dd>
</dl> <h2>EXAMPLE &amp; USAGE</h2>
<p>Configure ETS priomap in a one-to-one fashion:</p>

<p># dcb ets set dev eth0 prio-tc 0:0 1:1 2:2 3:3 4:4 5:5 6:6 7:7</p>
<p>Set TSA and transmit bandwidth configuration:</p>

<p># dcb ets set dev eth0 tc-tsa all:strict 0:ets 1:ets 2:ets \ <br/> tc-bw all:0 0:33 1:33 2:34</p>
<p>Show what was set:</p>

<p># dcb ets show dev eth0 prio-tc tc-tsa tc-bw <br/> prio-tc 0:0 1:1 2:2 3:3 4:4 5:5 6:6 7:7 <br/> tc-tsa 0:ets 1:ets 2:ets 3:strict 4:strict 5:strict 6:strict 7:strict <br/> tc-bw 0:33 1:33 2:34 3:0 4:0 5:0 6:0 7:0</p>
 <h2>EXIT STATUS</h2>
<p>Exit status is 0 if command was successful or a positive integer upon failure.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-dcb/">dcb</a></b>(8)</p>
 <h2>REPORTING BUGS</h2>
<p>Report any bugs to the Network Developers mailing list <b>&lt;netdev@vger.kernel.org&gt;</b> where the development and maintenance is primarily done. You do not have to be subscribed to the list to send a message there.</p>
 <h2>AUTHOR</h2>
<p>Petr Machata &lt;me@pmachata.org&gt;</p>
