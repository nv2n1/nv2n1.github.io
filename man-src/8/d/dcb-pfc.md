---
title: "dcb-pfc(8)"
name: "dcb-pfc"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dcb-pfc/"
description: "dcb-pfc – show / manipulate PFC (Priority-based Flow Control) settings of the DCB (Data Center Bridging) subsystem"
---

<p>dcb-pfc – show / manipulate PFC (Priority-based Flow Control) settings of the DCB (Data Center Bridging) subsystem</p> <h2>SYNOPSIS</h2>
<p>dcb [ OPTIONS ] pfc { COMMAND | help }</p><p>dcb pfc show dev DEV [ pfc-cap ] [ prio-pfc ] [ macsec-bypass ] [ delay ] [ requests ] [ indications ]</p><p>dcb pfc set dev DEV [ prio-pfc PFC-MAP ] [ macsec-bypass { on | off } ] [ delay INTEGER ]</p><p>PFC-MAP := [ PFC-MAP ] PFC-MAPPING</p><p>PFC-MAPPING := { PRIO | all }:{ on | off }</p><p>PRIO := { 0 .. 7 }</p><h2>DESCRIPTION</h2>
<p><b>dcb pfc</b> is used to configure Priority-based Flow Control attributes through Linux DCB (Data Center Bridging) interface. PFC permits marking flows with a certain priority as lossless, and holds related configuration, as well as PFC counters.</p>
 <h2>PARAMETERS</h2>
<p>For read-write parameters, the following describes only the write direction, i.e. as used with the <b>set</b> command. For the <b>show</b> command, the parameter name is to be used as a simple keyword without further arguments. This instructs the tool to show the value of a given parameter. When no parameters are given, the tool shows the complete PFC configuration.</p>

<dl> 
<dt><b>pfc-cap</b></dt> 
<dd>A read-only property that shows the number of traffic classes that may simultaneously support PFC.  </dd> 
<dt><b>requests</b></dt> 
<dd>A read-only count of the sent PFC frames per traffic class. Only shown when -s is given, or when requested explicitly.  </dd> 
<dt><b>indications</b></dt> 
<dd>A read-only count of the received PFC frames per traffic class. Only shown when -s is given, or when requested explicitly.  </dd> 
<dt><b>macsec-bypass { <b>on</b> | <b>off</b> }</b></dt> 
<dd>Whether the sending station is capable of bypassing MACsec processing when MACsec is disabled.  </dd> 
<dt><b>prio-pfc <i>PFC-MAP</i></b></dt> 
<dd><i>PFC-MAP</i> uses the array parameter syntax, see <b><a href="/docs/linux/man/8-dcb/">dcb</a></b>(8) for details. Keys are priorities, values are on / off indicators of whether PFC is enabled for a given priority.  </dd> 
<dt><b>delay <i>INTEGER</i></b></dt> 
<dd>The allowance made for round-trip propagation delay of the link in bits. The value shall be 0..65535.  </dd>
</dl> <h2>EXAMPLE &amp; USAGE</h2>
<p>Enable PFC on priorities 6 and 7, leaving the rest intact:</p>

<p># dcb pfc set dev eth0 prio-pfc 6:on 7:on</p>
<p>Disable PFC of all priorities except 6 and 7, and configure delay to 4096 bits:</p>

<p># dcb pfc set dev eth0 prio-pfc all:off 6:on 7:on delay 0x1000</p>
<p>Show what was set:</p>

<p># dcb pfc show dev eth0 <br/> pfc-cap 8 macsec-bypass off delay 4096 <br/> prio-pfc 0:off 1:off 2:off 3:off 4:off 5:off 6:on 7:on</p>
 <h2>EXIT STATUS</h2>
<p>Exit status is 0 if command was successful or a positive integer upon failure.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-dcb/">dcb</a></b>(8)</p>
 <h2>REPORTING BUGS</h2>
<p>Report any bugs to the Network Developers mailing list <b>&lt;netdev@vger.kernel.org&gt;</b> where the development and maintenance is primarily done. You do not have to be subscribed to the list to send a message there.</p>
 <h2>AUTHOR</h2>
<p>Petr Machata &lt;me@pmachata.org&gt;</p>
