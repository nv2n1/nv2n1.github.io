---
title: "kdk_rti_get_uptime(3)"
name: "kdk_rti_get_uptime"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_rti_get_uptime/"
description: "kdk_rti_get_uptime – 获取操作系统开机时长"
---

<p>kdk_rti_get_uptime – 获取操作系统开机时长</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libkyrtinfo.h&gt;
extern int kdk_rti_get_uptime(unsigned int *day, unsigned int *hour, unsigned int *min, unsigned int *sec);
Link with -lkyrtinfo.</code></pre><h2>Detailed Description</h2>
<p>The main function of the interface is to obtain the operating system boot time.</p>
<p>The argument <i>day</i> is the number of days. The argument <i>hour</i> is the number of hours. The argument <i>min</i> is the number of minutes. The argument <i>sec</i> is the number of seconds.</p> <h2>RETURN VALUE</h2>
<p>On success, return <b>0.</b></p>
<p>On error, return <b>-1.</b></p> <h2>EXAMPLES</h2>
<pre>#include &quot;libkyrtinfo.h&quot;
#include &lt;stdio.h&gt;
int main()
{
    printf(&quot;内存总大小：%lu KiB0, kdk_rti_get_mem_res_total_KiB());
    printf(&quot;当前已用内存：%lu KiB，%f0, kdk_rti_get_mem_res_usage_KiB(), kdk_rti_get_mem_res_usage_percent());
    printf(&quot;当前空闲内存：%lu KiB0, kdk_rti_get_mem_res_free_KiB());
    printf(&quot;可用内存大小：%lu KiB0, kdk_rti_get_mem_res_available_KiB());
    printf(&quot;应用总申请虚拟内存大小：%lu KiB0, kdk_rti_get_mem_virt_alloc_KiB());
    printf(&quot;交换分区总量：%lu KiB0, kdk_rti_get_mem_swap_total_KiB());
    printf(&quot;交换分区已用量：%lu KiB, %f0, kdk_rti_get_mem_swap_usage_KiB(), kdk_rti_get_mem_swap_usage_percent());
    printf(&quot;交换分区剩余大小：%lu KiB0, kdk_rti_get_mem_swap_free_KiB());
    printf(&quot;当前CPU使用率：%f0, kdk_rti_get_cpu_current_usage());
    unsigned int day, hour, min, sec;
    kdk_rti_get_uptime(&amp;day, &amp;hour, &amp;min, &amp;sec);
    printf(&quot;开机时长：%u天%u小时%u分钟%u秒0, day, hour, min, sec);
    return 0;
}
</pre> <h2>CONFORMING TO</h2>
<p>These functions are as per the withdrawn POSIX.1e draft specification. The following functions are Linux extensions: <b>kdk_rti_get_mem_res_total_KiB</b>(), <b>kdk_rti_get_mem_res_usage_percent</b>(), <b>kdk_rti_get_mem_res_usage_KiB</b>(), <b>kdk_rti_get_mem_res_available_KiB</b>(), <b>kdk_rti_get_mem_res_free_KiB</b>(), <b>kdk_rti_get_mem_virt_alloc_KiB</b>(), <b>kdk_rti_get_mem_swap_total_KiB</b>(), <b>kdk_rti_get_mem_swap_usage_percent</b>(), <b>kdk_rti_get_mem_swap_usage_KiB</b>(), <b>kdk_rti_get_mem_swap_free_KiB</b>() and <b>kdk_rti_get_cpu_current_usage</b>().</p> <h2>SEE ALSO</h2>
<p><b>kdk_rti_get_mem_res_total_KiB</b>(3), <b>kdk_rti_get_mem_res_usage_percent</b>(3), <b>kdk_rti_get_mem_res_usage_KiB</b>(3), <b>kdk_rti_get_mem_res_available_KiB</b>(3), <b>kdk_rti_get_mem_res_free_KiB</b>(3), <b>kdk_rti_get_mem_virt_alloc_KiB</b>(), <b>kdk_rti_get_mem_swap_total_KiB</b>(3), <b>kdk_rti_get_mem_swap_usage_percent</b>(3), <b>kdk_rti_get_mem_swap_usage_KiB</b>(3), <b>kdk_rti_get_mem_swap_free_KiB</b>(3) and <b>kdk_rti_get_cpu_current_usage</b>(3).</p>
