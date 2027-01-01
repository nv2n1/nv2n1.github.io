---
title: "pcp_watchdog_info(1)"
name: "pcp_watchdog_info"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcp_watchdog_info/"
description: "pcp_watchdog_info – displays the watchdog status of the Pgpool-II"
---

<p>pcp_watchdog_info – displays the watchdog status of the Pgpool-II</p> <h2>SYNOPSIS</h2>
<pre><code>pcp_watchdog_info [options...] [watchdog_id]</code></pre><h2>DESCRIPTION</h2>
<p><b>pcp_watchdog_info</b> displays the information on the given node ID.</p> <h2>OPTIONS</h2>
<p><b>-n </b><b></b><i>watchdog_id</i> <br/> <b>--node-id=</b><b></b><i>watchdog_id</i></p>
<p>The index of other Pgpool-II to get information for.</p><p>Index 0 gets one's self watchdog information.</p>
<p>If omitted then gets information of all watchdog nodes.</p> <p><b>Other options </b></p>
<p>See <b>pcp_common_options</b>(1).</p> <h2>EXAMPLE</h2>
<p>Here is an example output:</p>
 <pre>$ pcp_watchdog_info -h localhost -p 9898 -U postgres 
Password: 
3 3 YES server1:9999 Linux server1.localdomain server1
server1:9999 Linux server1.localdomain server1 9999 9000 4 LEADER 0 MEMBER
server2:9999 Linux server2.localdomain server2 9999 9000 7 STANDBY 0 MEMBER
server3:9999 Linux server3.localdomain server3 9999 9000 7 STANDBY 0 MEMBER
   </pre> <p>The result is in the following order:</p>
 <pre>    The first output line describes the watchdog cluster information:
    1. Total watchdog nodes in the cluster
    2. Total watchdog nodes in the cluster with active membership
    3. Local node's escalation status
    4. Leader node name
    5. Leader node host
   </pre> 

 <pre>    Next is the list of watchdog nodes:
    1. node name
    2. hostname
    3. pgpool port
    4. watchdog port
    5. current node state
    6. current node state name
    7. current cluster membership status
    8. current cluster membership status name
   </pre> <p>The <b>--verbose</b> option can help understand the output. For example:</p>
 <pre>$ pcp_watchdog_info -h localhost -p 9898 -U pgpool -v
Password:
Watchdog Cluster Information 
Total Nodes              : 3
Remote Nodes             : 2
Member Remote Nodes      : 2
Alive Remote Nodes       : 2
Nodes required for quorum: 2
Quorum state             : QUORUM EXIST
Local node escalation    : YES
Leader Node Name         : server1:9999 Linux server1.localdomain
Leader Host Name         : server1
Watchdog Node Information 
Node Name         : server1:9999 Linux server1.localdomain
Host Name         : server1
Delegate IP       : 192.168.56.150
Pgpool port       : 9999
Watchdog port     : 9000
Node priority     : 1
Status            : 4
Status Name       : LEADER
Membership Status : MEMBER
Node Name         : server2:9999 Linux server2.localdomain
Host Name         : server2
Delegate IP       : 192.168.56.150
Pgpool port       : 9999
Watchdog port     : 9000
Node priority     : 1
Status            : 7
Status Name       : STANDBY
Membership Status : MEMBER
Node Name         : server3:9999 Linux server3.localdomain
Host Name         : server3
Delegate IP       : 192.168.56.150
Pgpool port       : 9999
Watchdog port     : 9000
Node priority     : 1
Status            : 7
Status Name       : STANDBY
Membership Status : MEMBER
  </pre>
