---
title: "ndptool(8)"
name: "ndptool"
section: "8"
letter: "n"
url: "/docs/linux/man/8-ndptool/"
description: "ndptool – Neighbor Discovery Protocol tool"
---

<p>ndptool – Neighbor Discovery Protocol tool</p> <h2>SYNOPSIS</h2>
<p>ndptool -h</p><dl> 
<dt><b>ndptool [OPTIONS] COMMAND</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p>ndptool is a tool which provides wrapper over Neighbor Discovery Protocol messages.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Print help text to console and exit.  </dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Increase output verbosity.  </dd> 
<dt><b>-t type, --msg-type type</b></dt> 
<dd>Specified message type. Following are supported: <p><b>rs </b>- Router Solicitation.</p> <p><b>ra </b>- Router Advertisement.</p> <p><b>ns </b>- Neighbor Solicitation.</p> <p><b>na </b>- Neighbor Advertisement.</p>  </dd> 
<dt><b>-i ifname, --ifname ifname</b></dt> 
<dd>Specified interface name.  </dd> 
<dt><b>-D dest, --dest dest</b></dt> 
<dd>Specified dest address in IPv6 header for NS/NA message.  </dd> 
<dt><b>-T target, --target target</b></dt> 
<dd>Specified target address in ICMPv6 header for NS/NA message.  </dd> 
<dt><b>-U, --unsolicited</b></dt> 
<dd>Send Unsolicited NA.  </dd>
</dl> <h2>COMMAND</h2>
<dl> 
<dt><b>monitor</b></dt> 
<dd>Monitor incoming NDP messages and print them out.  </dd> 
<dt><b>send</b></dt> 
<dd>Send NDP message of specified type.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Jiri Pirko is the original author and current maintainer of libndp.</p>
