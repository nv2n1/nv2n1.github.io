---
title: "nl-pktloc-lookup(8)"
name: "nl-pktloc-lookup"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nl-pktloc-lookup/"
description: "nl-pktloc-lookup – Lookup packet location definitions"
---

<p>nl-pktloc-lookup – Lookup packet location definitions</p> <h2>SYNOPSIS</h2>
<pre><code>nl-pktloc-lookup name
nl-pktloc-lookup --list</code></pre><h2>DESCRIPTION</h2>
<p>nl-pktloc-lookup searches the packet location database for a matching entry. It is used to resolve packet location aliases to their definition, i.e. alignment, layer, offset, and mask.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b> or <b>--help</b></dt> 
<dd>Print help text to console and exit.</dd> 
<dt><b>-v</b> or <b>--version</b></dt> 
<dd>Print versioning information to console and exit.</dd> 
<dt><b>-l</b> or <b>--list</b></dt> 
<dd>List all packet location definitions.</dd> 
<dt><b>--u32=VALUE</b></dt> 
<dd>Prints the packet location definition in a special format that is understood by iproute2's u32 selector parser. It will output a u32 selector which will compare the provided value with the value specified by the packet location. <p>Please note that due to the limitation of u32, it is not possible to use packet locations based on the link layer. nl-pktloc-lookup will print an error message in this case.</p> <p>Example: <br/> selector=$(nl-pktloc-lookup --u32 22 tcp.sport) <br/> tc filter add [...] u32 match $(selector) flowid 1:2</p>  </dd>
</dl> <h2>FILES</h2>
<p>/etc/libnl/pktloc</p>
 <h2>AUTHOR</h2>
<p>Thomas Graf is the original author and current maintainer of libnl and libnl tools. Many people have contributed to it since.</p>
