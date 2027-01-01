---
title: "libkyfan(3)"
name: "libkyfan"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libkyfan/"
description: "kdk_fan_get_information, kdk_fan_freeall – 获取风扇信息"
---

<p>kdk_fan_get_information, kdk_fan_freeall – 获取风扇信息</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libkyfan.h&gt;
extern char** kdk_fan_get_information();
extern inline void kdk_fan_freeall(char **ptr);
Link with -lkyfan.</code></pre><h2>Detailed Description</h2>
<p>This library contains fan information.</p> <h2>RETURN VALUE</h2>
<p>The return value is generally specific to the individual function called.</p> <h2>CONFORMING TO</h2>
<p>These functions are as per the withdrawn POSIX.1e draft specification. The following functions are Linux extensions: <b>kdk_fan_get_information</b>() and <b>kdk_fan_freeall</b>().</p> <h2>SEE ALSO</h2>
<p><b>kdk_fan_get_information</b>(3) and <b>kdk_fan_freeall</b>(3).</p>
