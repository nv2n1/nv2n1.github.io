---
title: "struct_gnet_stats_rate_est64(9)"
name: "struct_gnet_stats_rate_est64"
section: "9"
letter: "s"
url: "/docs/linux/man/9-struct_gnet_stats_rate_est64/"
description: "struct_gnet_stats_rate_est64 - rate estimator"
---

struct_gnet_stats_rate_est64 - rate estimator

<h2>Synopsis</h2>

<pre><code>struct gnet_stats_rate_est64 {
    __u64 bps;
    __u64 pps;
};</code></pre>

<h2>Members</h2>

bps
<dl><dd>current byte rate</dd></dl>
 

 pps
<dl><dd>current packet rate</dd></dl>

<h2>Copyright</h2>


