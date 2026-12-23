---
title: "dcb-apptrust(8)"
name: "dcb-apptrust"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dcb-apptrust/"
description: "dcb-apptrust – show / configure per-selector trust and trust order of the application priority table of the DCB (Data Center Bridging) subsystem"
---

<p>dcb-apptrust – show / configure per-selector trust and trust order of the application priority table of the DCB (Data Center Bridging) subsystem</p> <h2>SYNOPSIS</h2>
<p>dcb [ OPTIONS ] apptrust { COMMAND | help }</p><p>dcb apptrust show dev DEV [ order ]</p><p>dcb apptrust set dev DEV [ order SEL-LIST ]</p><p>SEL-LIST := [ SEL-LIST ] SEL</p><p>SEL := { ethtype | stream-port | dgram-port | port | dscp | pcp }</p><h2>DESCRIPTION</h2>
<p><b>dcb apptrust</b> is used to configure per-selector trust and trust order of the Application Priority Table, see <b><a href="/docs/linux/man/8-dcb-app/">dcb-app</a></b>(8) for details on how to configure app table entries.</p>
<p>Selector trust can be used by the software stack or drivers (most likely the latter) when querying the APP table, to determine whether an APP entry should take effect. Additionally, the order of the trusted selectors dictates which selector should take precedence, in the case of multiple different APP table selectors being present.</p>
 <h2>COMMANDS</h2>
<dl> 
<dt><b>show</b></dt> 
<dd>Displays all trusted selectors.  </dd> 
<dt><b>set</b></dt> 
<dd>Sets a new list of trusted selectors. An empty list is effectively the same as removing trust entirely.  </dd>
</dl> <h2>PARAMETERS</h2>
<p>The following describes only the write direction, i.e. as used with the <b>set</b> command. For the <b>show</b> command, the parameter name is to be used as a simple keyword without further arguments. This instructs the tool to show the values of a given parameter.</p>

<dl> 
<dt><b>order <i>SEL-LIST</i></b></dt> 
<dd><i>SEL-LIST</i> is a space-separated list of selector names. Possible selector values are: <b>ethtype,</b> <b>stream-port,</b> <b>dgram-port,</b> <b>port,</b> <b>dscp,</b> and <b>pcp</b>   </dd>
</dl> <h2>EXAMPLE &amp; USAGE</h2>
<p>Set trust order to: dscp, pcp for eth0:</p>
<p># dcb apptrust set dev eth0 order dscp pcp</p>
<p>Set trust order to: port (stream or dgram), pcp, ethtype for eth1:</p>
<p># dcb apptrust set dev eth1 order port pcp ethtype</p>
<p>Show what was set:</p>

<p># dcb apptrust show dev eth0 <br/> order: port pcp ethtype</p>
 <h2>EXIT STATUS</h2>
<p>Exit status is 0 if command was successful or a positive integer upon failure.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-dcb/">dcb</a></b>(8), <b><a href="/docs/linux/man/8-dcb-app/">dcb-app</a></b>(8)</p>
 <h2>REPORTING BUGS</h2>
<p>Report any bugs to the Network Developers mailing list <b>&lt;netdev@vger.kernel.org&gt;</b> where the development and maintenance is primarily done. You do not have to be subscribed to the list to send a message there.</p>
 <h2>AUTHOR</h2>
<p>Daniel Machon &lt;daniel.machon@microchip.com&gt;</p>
