---
title: "kdk_cpu_get_freq_MHz(3)"
name: "kdk_cpu_get_freq_mhz"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_cpu_get_freq_mhz/"
description: "kdk_cpu_get_freq_MHz – 获取CPU额定主频"
---

<p>kdk_cpu_get_freq_MHz – 获取CPU额定主频</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libkycpu.h&gt;
extern const char* kdk_cpu_get_freq_MHz();
Link with -lkyhw.</code></pre><h2>Detailed Description</h2>
<p>The main function of the interface is to obtain CPU Clock Speed</p> <h2>RETURN VALUE</h2>
<p>On success, returns the CPU Clock Speed of type char*, such as &quot;1794.742&quot;， unit is MHz; The return is const char*, do not <i>free</i></p>
<p>On error, return <b>NULL.</b></p> <h2>EXAMPLES</h2>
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
<p>These functions are as per the withdrawn POSIX.1e draft specification. The following functions are Linux extensions: <b>kdk_cpu_get_vendor</b>(), <b>kdk_cpu_get_arch</b>(), <b>kdk_cpu_get_model</b>(), <b>kdk_cpu_get_corenums</b>(), <b>kdk_cpu_get_virt</b>() and <b>kdk_cpu_get_process</b>().</p> <h2>SEE ALSO</h2>
<p><b>kdk_cpu_get_vendor</b>(3), <b>kdk_cpu_get_arch</b>(3), <b>kdk_cpu_get_model</b>(3), <b>kdk_cpu_get_corenums</b>(3), <b>kdk_cpu_get_virt</b>(3) and <b>kdk_cpu_get_process</b>(3).</p>
