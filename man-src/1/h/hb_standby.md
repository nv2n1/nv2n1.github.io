---

title: "hb_standby(1)"
name: "hb_standby"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hb_standby/"
description: "hb_standby – issues a failover request to the cluster manager"
---

<p>hb_standby – issues a failover request to the cluster manager</p> <h2>SYNOPSIS</h2>
<pre><code>hb_standby [all|foreign|local|failback]</code></pre><h2>DESCRIPTION</h2>
<p><br/>
<b>Warning</b>
</p><p>This command is deprecated. It is only suitable for legacy Heartbeat clusters without Pacemaker enabled. In Pacemaker-enabled clusters, the <b>crm</b>(8) shell supports switching individual nodes into standby mode, and replaces <b>hb_standby</b>.</p>
 <p><b>/usr/share/heartbeat/hb_standby</b> issues a request to the cluster to move resources from the node where it is invoked, to the other node (if it is currently available). The meaning of the options is relative. This manual assumes the following configuration to be present in /etc/ha.d/haresources:</p>
 <pre>alice drbddisk::r0 Filesystem::/dev/drbd0::/local/groups::ext3 10.0.0.1 smb
bob drbddisk::r1 Filesystem::/dev/drbd1::/local/ldap::ext3 10.0.0.2 ldap</pre> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<p>local</p>
<p>Migrates any resources that the local node <i>is</i> the preferred node for.</p><p>When invoked on alice, Samba would be shut down, the IP address 10.0.0.1 would be released, /local/groups would be unmounted, /dev/drbd0 would be placed into the secondary role and bob would take all these services over.</p>
<p>When run on bob, OpenLDAP would shut down, 10.0.0.2 would be released, /local/ldap would be unmounted, /dev/drbd1 would be placed into the Secondary role and alice would take over all these services.</p> <p>foreign|failback</p>
<p>Migrates any resources that the local node <i>is not</i> the preferred node for.</p><p>When run on alice, OpenLDAP would shut down, 10.0.0.2 would be released, /local/ldap would be unmounted, /dev/drbd1 would be placed into the Secondary role and bob would take over all these services.</p>
<p>When invoked on bob, Samba would be shut down, the IP address 10.0.0.1 would be released, /local/groups would be unmounted, /dev/drbd0 would be placed into the secondary role and alice would take all these services over.</p> <p>all</p>
<p>Migrates all resources to the other node.</p>
<p>Invoking <b>hb_standby</b> without any options is identical to <b>hb_standby</b> all.</p> <h2>CAVEATS</h2>
<p><b>hb_standby</b> is only usable in R1-style configurations (i.e., those configured using the haresources file).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-hb_takeover/">hb_takeover</a></b>(1), <b><a href="/docs/linux/man/8-heartbeat/">heartbeat</a></b>(8), <b><a href="/docs/linux/man/1-cl_status/">cl_status</a></b>(1)</p> <h2>AUTHORS</h2>
<p><b>Alan Robertson</b> &lt;alanr@unix.sh&gt;</p>
<p>hb_standby</p>
<p><b>Guochun Shi</b> &lt;gshi@ncsa.uiuc.edu&gt;</p>
<p>man page</p>
<p><b>Florian Haas</b> &lt;florian.haas@linbit.com&gt;</p>
<p>man page</p>
