---
title: "libkyrealtime(3)"
name: "libkyrealtime"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libkyrealtime/"
description: "kdk_real_get_net_speed, kdk_real_get_cpu_temperature, kdk_real_get_disk_temperature, kdk_real_get_disk_rate, kdk_real_get_if_speed – 获取瞬时信息"
---

<p>kdk_real_get_net_speed, kdk_real_get_cpu_temperature, kdk_real_get_disk_temperature, kdk_real_get_disk_rate, kdk_real_get_if_speed – 获取瞬时信息</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libkyrealtimeinfo.h&gt;
extern float kdk_real_get_net_speed(const char *nc);
extern double kdk_real_get_cpu_temperature();
extern int kdk_real_get_disk_temperature(const char *name);
extern int kdk_real_get_disk_rate(const char *name);
extern float kdk_real_get_if_speed(const char *nc);
Link with -lkyrealtime.</code></pre><h2>Detailed Description</h2>
<p>This library contains instantaneous information about the current system.</p> <h2>RETURN VALUE</h2>
<p>The return value is generally specific to the individual function called.</p> <h2>CONFORMING TO</h2>
<p>These functions are as per the withdrawn POSIX.1e draft specification. The following functions are Linux extensions: <b>kdk_real_get_net_speed</b>(), <b>kdk_real_get_cpu_temperature</b>(), <b>kdk_real_get_disk_temperature</b>(), <b>kdk_real_get_disk_rate</b>() and <b>kdk_real_get_if_speed</b>().</p> <h2>SEE ALSO</h2>
<p><b>kdk_real_get_net_speed</b>(3), <b>kdk_real_get_cpu_temperature</b>(3), <b>kdk_real_get_disk_temperature</b>(3), <b>kdk_real_get_disk_rate</b>(3) and <b>kdk_real_get_if_speed</b>(3).</p>
