---
title: "pcp_health_check_stats(1)"
name: "pcp_health_check_stats"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcp_health_check_stats/"
description: "pcp_health_check_stats – displays health check statistics data on given node ID"
---

<p>pcp_health_check_stats – displays health check statistics data on given node ID</p> <h2>SYNOPSIS</h2>
<pre><code>pcp_health_check_stats [option...] [node_id]</code></pre><h2>DESCRIPTION</h2>
<p><b>pcp_health_check_stats</b> displays health check statistics data on given node ID.</p> <h2>OPTIONS</h2>
<p><b>-n </b><b></b><i>node_id</i> <br/> <b>--node-id=</b><b></b><i>node_id</i></p>
<p>The index of backend node to get information of.</p>
<p><b>Other options </b></p>
<p>See <b>pcp_common_options</b>(1).</p> <h2>EXAMPLE</h2>
<p>Here is an example output:</p>
 <pre>$ pcp_health_check_stats -h localhost -p 11001 -w 0
0 /tmp 11002 up primary 2020-02-24 22:02:42 3 3 0 0 0 0.000000 0 5 1 3.666667 2020-02-24 22:02:47 2020-02-24 22:02:47  
$ pcp_health_check_stats -h localhost -p 11001 -w -v 0
Node Id                       : 0
Host Name                     : /tmp
Port                          : 11002
Status                        : up
Role                          : primary
Last Status Change            : 2020-02-24 22:02:42
Total Count                   : 5
Success Count                 : 5
Fail Count                    : 0
Skip Count                    : 0
Retry Count                   : 0
Average Retry Count           : 0.000000
Max Retry Count               : 0
Max Health Check Duration     : 5
Minimum Health Check Duration : 1
Average Health Check Duration : 4.200000
Last Health Check             : 2020-02-24 22:03:07
Last Successful Health Check  : 2020-02-24 22:03:07
Last Skip Health Check        : 
Last Failed Health Check      : 
   </pre> <p>See Table 29, “Statistics data shown by pool_health_check_stats command” for details of data.</p>
