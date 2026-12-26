---
title: "rarp(8)"
name: "rarp"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rarp/"
description: "rarp – manipulate the system RARP table"
---

<p>rarp – manipulate the system RARP table</p> <h2>SYNOPSIS</h2>
<pre><code>rarp [-V] [--version] [-h] [--help]
  
  rarp -a
  
  rarp [-v] -d hostname ...
  
  rarp [-v] [-t type] -s hostname hw_addr</code></pre><h2>NOTE</h2>
<p>This program is obsolete. From version 2.3, the Linux kernel no longer contains RARP support. For a replacement RARP daemon, see <i>ftp://ftp.dementia.org/pub/net-tools</i></p> <h2>DESCRIPTION</h2>
<p><b>Rarp</b> manipulates the kernel's RARP table in various ways. The primary options are clearing an address mapping entry and manually setting up one. For debugging purposes, the <b>rarp</b> program also allows a complete dump of the RARP table.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-V</b></dt> 
<dd>Display the version of RARP in use.</dd> 
<dt><b>-v</b></dt> 
<dd>Tell the user what is going on by being verbose.</dd> 
<dt><b>-t type</b></dt> 
<dd>When setting or reading the RARP table, this optional parameter tells <b>rarp</b> which class of entries it should check for. The default value of this parameter is <b>ether</b> (i.e. hardware code <b>0x01</b> for <b>IEEE 802.3 10Mbps Ethernet .</b> Other values might include network technologies such as <b>AX.25 (ax25)</b> and <b>NET/ROM (netrom).</b></dd> 
<dt><b>-a</b></dt> 
 
<dt><b>--list</b></dt> 
<dd>Lists the entries in the RARP table.</dd> 
<dt><b>-d hostname</b></dt> 
 
<dt><b>--delete hostname</b></dt> 
<dd>Remove all RARP entries for the specified host.</dd> 
<dt><b>-s hostname hw_addr</b></dt> 
 
<dt><b>--set hostname hw_addr</b></dt> 
<dd>Create a RARP address mapping entry for host <b>hostname</b> with hardware address set to <b>hw_addr</b>. The format of the hardware address is dependent on the hardware class, but for most classes one can assume that the usual presentation can be used. For the Ethernet class, this is 6 bytes in hexadecimal, separated by colons.</dd>
</dl> <h2>WARNING</h2>
<p>Some systems (notably older Suns) assume that the host replying to a RARP query can also provide other remote boot services. Therefore never gratuitously add rarp entries unless you wish to meet the wrath of the network administrator.</p> <h2>FILES</h2>
<p><i>/proc/net/rarp,</i></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-arp/">arp</a></b>(8), <b><a href="/docs/linux/man/8-route/">route</a></b>(8), <b><a href="/docs/linux/man/8-ifconfig/">ifconfig</a></b>(8), <b><a href="/docs/linux/man/8-netstat/">netstat</a></b>(8)</p> <h2>AUTHORS</h2>
<p>Ross D. Martin, &lt;martin@trcsun3.eas.asu.edu&gt; <br/> Fred N. van Kempen, &lt;waltje@uwalt.nl.mugnet.org&gt; <br/> Phil Blundell, &lt;Philip.Blundell@pobox.com&gt;</p>
