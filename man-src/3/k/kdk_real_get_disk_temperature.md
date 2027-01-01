---
title: "kdk_real_get_disk_temperature(3)"
name: "kdk_real_get_disk_temperature"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_real_get_disk_temperature/"
description: "kdk_real_get_disk_temperature – 获取磁盘温度"
---

<p>kdk_real_get_disk_temperature – 获取磁盘温度</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libkyrealtimeinfo.h&gt;
extern int kdk_real_get_disk_temperature(const char *name);
Link with -lkyrealtime.</code></pre><h2>Detailed Description</h2>
<p>The main function of the interface is to obtain the disk temperature.</p>
<p>The argument <i>name</i> is the name of the disk, such as absolute path such as <i>/dev/sda.</i></p> <h2>RETURN VALUE</h2>
<p>On success, returns the disk temperature of type int.</p>
<p>On error, return <b>-1.</b></p> <h2>EXAMPLES</h2>
<pre>#include &quot;stdio.h&quot;
#include &quot;libkyrealtimeinfo.h&quot;
int main()
{
    // if(argc &lt; 3)
    // {
    //     printf(&quot;./kyrealtime-test &lt;网卡名&gt; &lt;磁盘名&gt;0);
    //     return 0;
    // }
    printf(&quot;netSpeed : %f0, kdk_real_get_net_speed(&quot;enaftgm1i0&quot;));
    printf(&quot;cpuTemp: %f0, kdk_real_get_cpu_temperature());
    printf(&quot;diskTemp : %d0, kdk_real_get_disk_temperature(&quot;/dev/nvme0n1&quot;));
    printf(&quot;diskRate : %d0, kdk_real_get_disk_rate(&quot;/dev/nvme0n1&quot;));
    printf(&quot;ifnetSpeed : %f0, kdk_real_get_if_speed(&quot;enaftgm1i0&quot;));
    return 0;
}
</pre> <h2>CONFORMING TO</h2>
<p>These functions are as per the withdrawn POSIX.1e draft specification. The following functions are Linux extensions: <b>kdk_real_get_net_speed</b>(), <b>kdk_real_get_cpu_temperature</b>(), <b>kdk_real_get_disk_rate</b>() and <b>kdk_real_get_if_speed</b>().</p> <h2>SEE ALSO</h2>
<p><b>kdk_real_get_net_speed</b>(3), <b>kdk_real_get_cpu_temperature</b>(3), <b>kdk_real_get_disk_rate</b>(3) and <b>kdk_real_get_if_speed</b>(3).</p>
