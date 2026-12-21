---
title: "ip-mroute(8)"
name: "ip-mroute"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ip-mroute/"
description: "ip-mroute – multicast routing cache management"
---

<p>ip-mroute – multicast routing cache management</p> <h2>SYNOPSIS</h2>
<pre><code>ip mroute show [ [  to  ] PREFIX ] [
    from PREFIX ] [ iif DEVICE ] [ table
    TABLE_ID ] </code></pre><h2>DESCRIPTION</h2>
<p><b>mroute</b> objects are multicast routing cache entries created by a user-level mrouting daemon (f.e. <b>pimd</b> or <b>mrouted</b> ).</p>
<p>Due to the limitations of the current interface to the multicast routing engine, it is impossible to change <b>mroute</b> objects administratively, so we can only display them. This limitation will be removed in the future.</p>
 <h3>ip mroute show - list mroute cache entries</h3>
<dl> 
<dt><b>to</b><i> PREFIX </i><b>(default)</b></dt> 
<dd>the prefix selecting the destination multicast addresses to list.  </dd> 
<dt><b>iif</b><i> NAME</i></dt> 
<dd>the interface on which multicast packets are received.  </dd> 
<dt><b>from</b><i> PREFIX</i></dt> 
<dd>the prefix selecting the IP source addresses of the multicast route.  </dd> 
<dt><b>table</b><i> TABLE_ID</i></dt> 
<dd>the table id selecting the multicast table. It can be <b>local</b>, <b>main</b>, <b>default</b>, <b>all</b> or a number.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ip/">ip</a></b>(8)</p>
 <h2>AUTHOR</h2>
<p>Original Manpage by Michail Litvak &lt;mci@owl.openwall.com&gt;</p>
