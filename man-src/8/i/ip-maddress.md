---
title: "ip-maddress(8)"
name: "ip-maddress"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ip-maddress/"
description: "ip-maddress – multicast addresses management"
---

<p>ip-maddress – multicast addresses management</p> <h2>SYNOPSIS</h2>
<p>ip [ OPTIONS ] maddress { COMMAND | help }</p><p>ip maddress [ add | del ] MULTIADDR dev NAME</p><p>ip maddress show [ dev NAME ]</p><h2>DESCRIPTION</h2>
<p><b>maddress</b> objects are multicast addresses.</p>
 <h3>ip maddress show - list multicast addresses</h3>
<dl> 
<dt><b>dev</b><i> NAME </i><b>(default)</b></dt> 
<dd>the device name.  </dd> 
<dt><b>ip maddress add - add a multicast address</b></dt> 
 
<dt><b>ip maddress delete - delete a multicast address</b></dt> 
<dd> <p>These commands attach/detach a static link-layer multicast address to listen on the interface. Note that it is impossible to join protocol multicast groups statically. This command only manages link-layer addresses.</p>  </dd>
</dl> <dl> 
<dt><b>address</b><i> LLADDRESS </i><b>(default)</b></dt> 
<dd>the link-layer multicast address.  </dd> 
<dt><b>dev</b><i> NAME</i></dt> 
<dd>the device to join/leave this multicast address.</dd>
</dl>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ip/">ip</a></b>(8)</p>
 <h2>AUTHOR</h2>
<p>Original Manpage by Michail Litvak &lt;mci@owl.openwall.com&gt;</p>
