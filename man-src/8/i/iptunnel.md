---
title: "iptunnel(8)"
name: "iptunnel"
section: "8"
letter: "i"
url: "/docs/linux/man/8-iptunnel/"
description: "iptunnel – Create and manage IP tunnels"
---

<p>iptunnel – Create and manage IP tunnels</p>
 <h2>SYNOPSIS</h2>
<p>iptunnel { add | change | del | show } [ NAME ] [ mode { ipip | gre | sit } ] [ remote ADDR ] [ local ADDR ] [ [i|o]seq ] [ [i|o]key KEY ] [ [i|o]csum ] [ ttl TTL ] [ tos TOS ] [ nopmtudisc ] [ dev PHYS_DEV ]</p><p>iptunnel -V | --version</p><p>Where: NAME := STRING ADDR := { IP_ADDRESS | any } TOS := { NUMBER | inherit } TTL := { 1..255 | inherit } KEY := { DOTTED_QUAD | NUMBER }</p><h2>DESCRIPTION</h2>
<p><b>iptunnel</b> can be used to add, change, delete and show IP tunnels on the machine.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>help</b></dt> 
<dd>Show the help text.  </dd> 
<dt><b>show</b></dt> 
<dd>List existing IP tunnels.  </dd> 
<dt><b>{ add | change | del } [ NAME ]</b></dt> 
<dd>Specify an action (<b>add</b>, <b>change</b> or <b>delete</b> an IP tunnel) to be executed by <b>iptunnel</b> on the tunnel named <b>NAME</b>, which must be a string. You must specify one action.  </dd> 
<dt><b>mode PROTOCOL</b></dt> 
<dd>Specify the <b>PROTOCOL</b> to be used for the IP tunnel. It can be <b>ipip</b> for TCP/IP, <b>gre</b> for Cisco GRE tunnel (RFCs 1701 and 1702), or <b>sit</b> for IPv6-in-IPv4 tunneling.  </dd> 
<dt><b>remote ADDR</b></dt> 
<dd>Set the remote (i.e., destination) address of the tunnel. <b>ADDR</b> must be an IP address or the word <b>any</b>.  </dd> 
<dt><b>local ADDR</b></dt> 
<dd>Set the local (i.e., source) address of the tunnel. <b>ADDR</b> must be an IP address or the word <b>any</b>.  </dd> 
<dt><b>iseq</b></dt> 
<dd>Require that all incoming packets are serialized. Only applicable for <b>GRE</b> tunnels.  </dd> 
<dt><b>oseq</b></dt> 
<dd>Enable serialization (sequencing) for all outgoing packets. Only applicable for <b>GRE</b> tunnels.  </dd> 
<dt><b>ikey KEY</b></dt> 
<dd>Specify the input key for the Cisco GRE tunnel. <b>KEY</b> must be either in dotted quad (dotted decimal) or a number. Only applicable for <b>GRE</b> tunnels.  </dd> 
<dt><b>okey KEY</b></dt> 
<dd>Same as <b>ikey</b>, but set the output key instead. Only applicable for <b>GRE</b> tunnels.  </dd> 
<dt><b>icsum</b></dt> 
<dd>Require that all incoming packets have the correct checksum. Only applicable for <b>GRE</b> tunnels.  </dd> 
<dt><b>ocsum</b></dt> 
<dd>Calculate checksums for all outgoing packets. Only applicable for <b>GRE</b> tunnels.  </dd> 
<dt><b>ttl TTL</b></dt> 
<dd>Specify the <b>Time-To-Live</b> value for the IP tunnel. <b>TTL</b> must be a value between <b>1</b> and <b>255</b>, or the word <b>inherit</b>, which causes the field to be copied from the original IP header.  </dd> 
<dt><b>tos TOS</b></dt> 
<dd>Specify the <b>Type-Of-Service</b> value for the IP tunnel. <b>TOS</b> must be a value between <b>1</b> and <b>255</b>, or the word <b>inherit</b>, which causes the field to be copied from the original IP header.  </dd> 
<dt><b>nopmtudisc</b></dt> 
<dd>Disable <b>Path MTU Discovery</b> on this tunnel. Note that a fixed <b>ttl</b> is incompatible with this option.  </dd> 
<dt><b>dev PHYS_DEV</b></dt> 
<dd>Bind the tunnel to the device <b>PHYS_DEV</b>.  </dd>
</dl> <h2>HOMEPAGE</h2>
<p><b>&lt;https://sourceforge.net/projects/net-tools/&gt;</b></p>
 <h2>AUTHORS</h2>
<p>This manpage was written by Sergio Durigan Junior &lt;sergiodj (at) sergiodj (dot) net&gt;. A few parts were inspired by <b>ip-tunnel(1)</b>'s manpage.</p>

<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or any later version published by the Free Software Foundation.</p>
