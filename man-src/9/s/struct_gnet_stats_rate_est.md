---
title: "struct_gnet_stats_rate_est(9)"
name: "struct_gnet_stats_rate_est"
section: "9"
letter: "s"
url: "/docs/linux/man/9-struct_gnet_stats_rate_est/"
description: "struct_gnet_stats_rate_est - rate estimator"
---

struct_gnet_stats_rate_est - rate estimator

<h2>Synopsis</h2>

<pre><code>struct gnet_stats_rate_est {
    __u32 bps;
    __u32 pps;
};</code></pre>

<h2>Members</h2>

bps
<dl><dd>current byte rate</dd></dl>
 

 pps
<dl><dd>current packet rate</dd></dl>

<h2>Copyright</h2>


