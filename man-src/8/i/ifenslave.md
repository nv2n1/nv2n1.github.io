---
title: "ifenslave(8)"
name: "ifenslave"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ifenslave/"
description: "ifenslave – Attach and detach slave network devices to a bonding device."
---

<p><code>ifenslave</code> – Attach and detach slave network devices to a bonding device.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ifenslave</code></td> <td>[<code>-acdfhuvV</code>] [<code>--all-interfaces</code>] [<code>--change-active</code>] [<code>--detach</code>] [<code>--force</code>] [<code>--help</code>] [<code>--usage</code>] [<code>--verbose</code>] [<code>--version</code>] <var>master</var> <var>slave</var> ...</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>ifenslave</code> is a tool to attach and detach slave network devices to a bonding device. A bonding device will act like a normal Ethernet network device to the kernel, but will send out the packets via the slave devices using a simple round-robin scheduler. This allows for simple load-balancing, identical to &quot;channel bonding&quot; or &quot;trunking&quot; techniques used in switches.</p>
<p>The kernel must have support for bonding devices for <code>ifenslave</code> to be useful.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-a,</code> <code>--all-interfaces</code></dt> 
<dd>Show information about all interfaces.</dd> 
<dt><code>-c,</code> <code>--change-active</code></dt> 
<dd>Change active slave.</dd> 
<dt><code>-d,</code> <code>--detach</code></dt> 
<dd>Removes slave interfaces from the bonding device.</dd> 
<dt><code>-f,</code> <code>--force</code></dt> 
<dd>Force actions to be taken if one of the specified interfaces appears not to belong to an Ethernet device.</dd> 
<dt><code>-h,</code> <code>--help</code></dt> 
<dd>Display a help message and exit.</dd> 
<dt><code>-u,</code> <code>--usage</code></dt> 
<dd>Show usage information and exit.</dd> 
<dt><code>-v,</code> <code>--verbose</code></dt> 
<dd>Print warning and debug messages.</dd> 
<dt><code>-V,</code> <code>--version</code></dt> 
<dd>Show version information and exit.</dd>
</dl>
<p>If no options are given, the default action will be to enslave interfaces.</p> <h2>EXAMPLE</h2>
<p>The following example shows how to setup a bonding device and enslave two real Ethernet devices to it:</p> <pre># modprobe bonding
# ifconfig bond0 192.168.0.1 netmask 255.255.0.0
# ifenslave bond0 eth0 eth1</pre> <h2>AUTHOR</h2>
<p>Guus Sliepen ⟨guus@debian.org⟩</p>
