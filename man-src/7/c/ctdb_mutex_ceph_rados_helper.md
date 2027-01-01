---
title: "ctdb_mutex_ceph_rados_helper(7)"
name: "ctdb_mutex_ceph_rados_helper"
section: "7"
letter: "c"
url: "/docs/linux/man/7-ctdb_mutex_ceph_rados_helper/"
description: "ctdb_mutex_ceph_rados_helper – Ceph RADOS cluster mutex helper"
---

<p>ctdb_mutex_ceph_rados_helper – Ceph RADOS cluster mutex helper</p> <h2>DESCRIPTION</h2>
<p>ctdb_mutex_ceph_rados_helper can be used as a cluster lock provider for CTDB. When configured, split brain avoidance during CTDB recovery will be handled using locks against an object located in a Ceph RADOS pool. To enable this functionality, include the following line in the [cluster] section of <b>ctdb.conf</b>(5):</p>
 <pre>cluster lock = !ctdb_mutex_ceph_rados_helper [Cluster] [User] [Pool] [Object] [Timeout] [-n Namespace] [-R]
Cluster: Ceph cluster name (e.g. ceph)
User: Ceph cluster user name (e.g. client.admin)
Pool: Ceph RADOS pool name
Object: Ceph RADOS object name
Timeout: Ceph RADOS lock duration in seconds (optional)
Namespace: Ceph RADOS pool namespace (optional)
No-register (-R): Skip registering the mutex helper as a ceph service
    </pre> <p>The Ceph cluster <i>Cluster</i> must be up and running, with a configuration, and keyring file for <i>User</i> located in a librados default search path (e.g. /etc/ceph/). <i>Pool</i> must already exist.</p>
<p>For informational purposes, ctdb_mutex_ceph_rados_helper will also register the cluster lock holder in Ceph Manager's service map.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-ctdb/">ctdb</a></b>(7), <b><a href="/docs/linux/man/1-ctdbd/">ctdbd</a></b>(1), <b>http://ctdb.samba.org/</b></p> <h2>AUTHOR</h2>
<p>This documentation was written by David Disseldorp</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2016 David Disseldorp <br/>
</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, see <b>http://www.gnu.org/licenses</b>.</p>
