---
title: "ceph-crush-location(1)"
name: "ceph-crush-location"
section: "1"
letter: "c"
url: "/docs/linux/man/1-ceph-crush-location/"
description: "ceph-crush-location – get CRUSH location"
---

<p>ceph-crush-location – get CRUSH location</p> <h2>DESCRIPTION</h2>
<p>Generate a CRUSH location for the given entity</p>
<p>The CRUSH location consists of a list of key=value pairs, separated by spaces, all on a single line. This describes where in CRUSH hierarhcy this entity should be placed.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--cluster</b> &lt;clustername&gt;</dt> 
<dd>name of the cluster (see /etc/ceph/$cluster.conf)</dd> 
<dt><b>--type</b> &lt;osd|mds|client&gt;</dt> 
<dd>daemon/entity type</dd> 
<dt><b>--id</b> &lt;id&gt;</dt> 
<dd>id (osd number, mds name, client name)  </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><b><a href="/docs/linux/man/8-ceph-conf/">ceph-conf</a></b>(8)</dt> 

</dl>
