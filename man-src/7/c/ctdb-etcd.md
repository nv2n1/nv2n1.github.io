---
title: "ctdb-etcd(7)"
name: "ctdb-etcd"
section: "7"
letter: "c"
url: "/docs/linux/man/7-ctdb-etcd/"
description: "ctdb-etcd – CTDB etcd integration"
---

<p>ctdb-etcd – CTDB etcd integration</p> <h2>SYNOPSIS</h2>
<pre><code>ctdb_etcd_lock</code></pre><h2>DESCRIPTION</h2>
<p>ctdb_etcd_lock is intended to be run as a mutex helper for CTDB. It will try to connect to an existing etcd cluster and grab a lock in that cluster to function as CTDB's cluster lock. Please see <i>ctdb/doc/cluster_mutex_helper.txt</i> for details on the mutex helper API. To use this, include the following line in the [cluster] section of <b>ctdb.conf</b>(5):</p>
 <pre>cluster lock = !/usr/libexec/ctdb/ctdb_etcd_lock
    </pre> <p>You can also pass &quot;-v&quot;, &quot;-vv&quot;, or &quot;-vvv&quot; to include verbose output in the CTDB log. Additional &quot;v&quot;s indicate increases in verbosity.</p>
<p>This mutex helper expects the system Python interpreter to have access to the etcd Python module. It also expects an etcd cluster to be configured and running. To integrate with this, there is an optional config file of the following format:</p>
 <pre>key = value
    </pre> <p>The following configuration parameters (and their defaults) are defined for use by ctdb_etcd_lock:</p>
 <pre>port      = 2379   # connecting port for the etcd cluster
lock_ttl  = 9      # seconds for TTL
refresh   = 2      # seconds between attempts to maintain lock
locks_dir = _ctdb  # where to store CTDB locks in etcd
                   # The final etcd directory for any given lock looks like:
                   #   /_locks/{locks_dir}/{netbios name}/
    </pre> <p>In addition, any keyword parameter that can be used to configure an etcd client may be specified and modified here. For more documentation on these parameters, see here: https://github.com/jplana/python-etcd/</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-ctdb/">ctdb</a></b>(7), <b><a href="/docs/linux/man/1-ctdbd/">ctdbd</a></b>(1), <b>http://ctdb.samba.org/</b></p> <h2>AUTHOR</h2>
<p>This documentation was written by Jose A. Rivera</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2016 Jose A. Rivera <br/>
</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, see <b>http://www.gnu.org/licenses</b>.</p>
