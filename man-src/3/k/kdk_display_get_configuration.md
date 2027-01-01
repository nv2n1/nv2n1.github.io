---
title: "kdk_display_get_configuration(3)"
name: "kdk_display_get_configuration"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_display_get_configuration/"
description: "kdk_display_get_configuration – 获取显卡的配置"
---

<p>kdk_display_get_configuration – 获取显卡的配置</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libkydisplay.h&gt;
extern char* kdk_display_get_configuration();
Link with -lkyhw.</code></pre><h2>Detailed Description</h2>
<p>The main function of the interface is to obtain the configuration of the Video card</p> <h2>RETURN VALUE</h2>
<p>On success, returns the Video card configuration of type char*; The returned string needs to be released by <i>free</i></p>
<p>On error, return <b>NULL.</b></p> <h2>EXAMPLES</h2>
<pre>#include &quot;libkydisplay.h&quot;
#include &lt;stdio.h&gt;
int main()
{
    char *vendor = kdk_display_get_vendor();
    printf(&quot;生产厂商：%s\n&quot;, vendor);
    free(vendor);
    char *product = kdk_display_get_product();
    printf(&quot;型号：%s\n&quot;, product);
    free(product);
    char *description = kdk_display_get_description();
    printf(&quot;设备类型：%s\n&quot;, description);
    free(description);
    char *id = kdk_display_get_physical_id();
    printf(&quot;物理id：%s\n&quot;, id);
    free(id);
    char *bus = kdk_display_get_bus_info();
    printf(&quot;总线地址：%s\n&quot;, bus);
    free(bus);
    char *version = kdk_display_get_version();
    printf(&quot;设备版本：%s\n&quot;, version);
    free(version);
    char *width = kdk_display_get_width();
    printf(&quot;数据宽度：%s\n&quot;, width);
    free(width);
    char *clock = kdk_display_get_clock();
    printf(&quot;频率：%s\n&quot;, clock);
    free(clock);
    char *capabilities = kdk_display_get_capabilities();
    printf(&quot;功能：%s\n&quot;, capabilities);
    free(capabilities);
    char *configuration = kdk_display_get_configuration();
    printf(&quot;配置：%s\n&quot;, configuration);
    free(configuration);
    char *resources = kdk_display_get_resources();
    printf(&quot;资源：%s\n&quot;, resources);
    free(resources);
    return 0;
} 
</pre> <h2>CONFORMING TO</h2>
<p>These functions are as per the withdrawn POSIX.1e draft specification. The following functions are Linux extensions: <b>kdk_display_get_product</b>(), <b>kdk_display_get_description</b>(), <b>kdk_display_get_physical_id</b>(), <b>kdk_display_get_bus_info</b>(), <b>kdk_display_get_vendor</b>(), <b>kdk_display_get_version</b>(), <b>kdk_display_get_width</b>(), <b>kdk_display_get_clock</b>(), <b>kdk_display_get_capabilities</b>() and <b>kdk_display_get_resources</b>().</p> <h2>SEE ALSO</h2>
<p><b>kdk_display_get_product</b>(3), <b>kdk_display_get_description</b>(3), <b>kdk_display_get_physical_id</b>(3), <b>kdk_display_get_bus_info</b>(3), <b>kdk_display_get_vendor</b>(3), <b>kdk_display_get_version</b>(3), <b>kdk_display_get_width</b>(3), <b>kdk_display_get_clock</b>(3), <b>kdk_display_get_capabilities</b>(3) and <b>kdk_display_get_resources</b>(3).</p>
