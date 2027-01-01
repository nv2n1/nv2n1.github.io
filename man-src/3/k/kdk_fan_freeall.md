---
title: "kdk_fan_freeall(3)"
name: "kdk_fan_freeall"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_fan_freeall/"
description: "kdk_fan_freeall – 用于回收字符串列表"
---

<p>kdk_fan_freeall – 用于回收字符串列表</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libkyfan.h&gt;
extern inline void kdk_fan_freeall(char **ptr);
Link with -lkyfan.</code></pre><h2>Detailed Description</h2>
<p>The main function of the interface is to recycle a list of strings of type char **.</p>
<p>The argument <i>ptr</i> is a list of strings of type char **.</p> <h2>RETURN VALUE</h2>
<p>No return value</p> <h2>EXAMPLES</h2>
<pre>#include &quot;libkyfan.h&quot;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
int main()
{
    char **fan = kdk_fan_get_information();
    int index = 0;
    while (fan[index])
    {
        printf(&quot;%s0, fan[index]);
        index++;
    }
    kdk_fan_freeall(fan);
    return 0;
}
</pre> <h2>CONFORMING TO</h2>
<p>These functions are as per the withdrawn POSIX.1e draft specification. The following functions are Linux extensions: <b>kdk_fan_get_information</b>().</p> <h2>SEE ALSO</h2>
<p><b>kdk_fan_get_information</b>(3).</p>
