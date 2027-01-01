---
title: "kdk_cpu_get_corenums(3)"
name: "kdk_cpu_get_corenums"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_cpu_get_corenums/"
description: "kdk_cpu_get_corenums – 获取CPU核心数量"
---

<p>kdk_cpu_get_corenums – 获取CPU核心数量</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libkycpu.h&gt;
extern unsigned int kdk_cpu_get_corenums()
Link with -lkyhw.</code></pre><h2>Detailed Description</h2>
<p>The main function of the interface is to obtain the number of CPU cores</p> <h2>RETURN VALUE</h2>
<p>On success, returns the number of all available CPU cores of type int.</p>
<p>On error, return <b>0.</b></p> <h2>EXAMPLES</h2>
<pre>#include &quot;libkycpu.h&quot;
#include &lt;stdio.h&gt;
int main()
{
    printf(&quot;架构：%s\n&quot;, kdk_cpu_get_arch());
    printf(&quot;生产厂商：%s\n&quot;, kdk_cpu_get_vendor());
    printf(&quot;CPU 型号：%s\n&quot;, kdk_cpu_get_model());
    printf(&quot;CPU 主频：%s MHz\n&quot;, kdk_cpu_get_freq_MHz());
    printf(&quot;CPU 单核核心数量：%u\n&quot;, kdk_cpu_get_corenums());
    printf(&quot;CPU 虚拟化支持：%s\n&quot;, kdk_cpu_get_virt());
    printf(&quot;CPU 线程数：%u\n&quot;, kdk_cpu_get_process());
    return 0;
}
</pre> <h2>CONFORMING TO</h2>
<p>These functions are as per the withdrawn POSIX.1e draft specification. The following functions are Linux extensions: <b>kdk_cpu_get_vendor</b>(), <b>kdk_cpu_get_model</b>(), <b>kdk_cpu_get_freq_MHz</b>(), <b>kdk_cpu_get_arch</b>(), <b>kdk_cpu_get_virt</b>() and <b>kdk_cpu_get_process</b>().</p> <h2>SEE ALSO</h2>
<p><b>kdk_cpu_get_vendor</b>(3), <b>kdk_cpu_get_model</b>(3), <b>kdk_cpu_get_freq_MHz</b>(3), <b>kdk_cpu_get_arch</b>(3), <b>kdk_cpu_get_virt</b>(3) and <b>kdk_cpu_get_process</b>(3).</p>
