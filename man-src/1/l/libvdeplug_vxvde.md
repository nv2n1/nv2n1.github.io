---
title: "libvdeplug_vxvde(1)"
name: "libvdeplug_vxvde"
section: "1"
letter: "l"
url: "/docs/linux/man/1-libvdeplug_vxvde/"
description: "libvdeplug_vxvde – vdeplug module for vde_switch based networks"
---

<p>libvdeplug_vxvde – vdeplug module for vde_switch based networks</p> <h2>SYNOPSIS</h2>
<pre><code>libvdeplug_vxvde.so</code></pre><h2>DESCRIPTION</h2>
<p>This is the libvdeplug module to join vxvde networks. Vxvde is a distributed implementation of virtual networks. There is no need for extra processes like virtual switches.</p>
<p>This module of libvdeplug4 can be used in any program supporting vde like <b>vde_plug</b>, <b>kvm</b>, <b>qemu</b>, <b>user-mode-linux</b> and <b>virtualbox</b>.</p>
<p>The vde_plug_url syntax of this module is the following:</p>
<p><br/>
<b>vxvde://</b>[<i>multicast_addr</i>][<b>/</b><i>OPTION</i>][<b>/</b><i>OPTION</i>]</p>
<p>If <i>multicast_addr</i> is omitted libvdeplug_vxvde uses the default addresses: <b>239.0.0.1</b> for IPv4 and <b>ff05:56de::1</b> for IPv6.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>v4</b></dt> 
<dd>use IPv4</dd> 
<dt><b>v6</b></dt> 
<dd>use IPv6</dd> 
<dt><b>port=</b><i>PORT</i></dt> 
<dd>define the multicast port (default value 14789)</dd> 
<dt><b>vni=</b><i>VNI</i></dt> 
<dd>define the virtual network identifier (default value 1). (a group name can be used as VNI, in that case the vni is the group id).</dd> 
<dt><b>ttl=</b><i>TTL</i></dt> 
<dd>define the time-to-live (default value 1).</dd> 
<dt><b>grp=</b><i>group_name_or_number</i></dt> 
<dd>Set the VNI and the last three bytes of the IP address to the group id.</dd> 
<dt><b>hashsize=</b><i>HASHSIZE</i></dt> 
<dd>set the size of the hash table for packet switching</dd> 
<dt><b>expiretime=</b><i>EXPIRETIME</i></dt> 
<dd>set the maximum age in seconds of valid packet switching entries</dd> 
<dt><b>if=</b><i>INTERFACE</i></dt> 
<dd>set the (real) network interface to use.</dd>
</dl> <h2>EXAMPLES</h2>
<p><b>vxvde://239.0.0.1</b> <br/> This vde_plug_url refers to the vxvde network defined on the multicast address 239.0.0.1, vni=1.</p>
<p>Programs using <br/> <b>vxvde://ff15::3/port=12345/vni=42</b> <br/> join the same vxvde network defined by the multicast address ff15::1, port 12345, vni is 42.</p> <h2>NOTICE</h2>
<p>Virtual Distributed Ethernet is not related in any way with www.vde.com (&quot;Verband der Elektrotechnik, Elektronik und Informationstechnik&quot; i.e. the German &quot;Association for Electrical, Electronic &amp; Information Technologies&quot;).</p> <h2>SEE ALSO</h2>
<p><b>vde_plug</b>(1),</p>
