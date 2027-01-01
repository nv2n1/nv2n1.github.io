---
title: "libkypowermanagement(3)"
name: "libkypowermanagement"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libkypowermanagement/"
description: "kdk_set_inhibit_lockscreen, kdk_un_inhibit_lockscreen – 提供锁屏设置能力"
---

<p>kdk_set_inhibit_lockscreen, kdk_un_inhibit_lockscreen – 提供锁屏设置能力</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libkylockscreen.h&gt;
extern uint32_t kdk_set_inhibit_lockscreen(const char *appName, const char *reason);
extern int kdk_un_inhibit_lockscreen(uint32_t flag);
Link with -lkypowermanagement.</code></pre><h2>Detailed Description</h2>
<p>This library provides lock screen setting capabilities.</p> <h2>RETURN VALUE</h2>
<p>The return value is generally specific to the individual function called.</p> <h2>CONFORMING TO</h2>
<p>These functions are as per the withdrawn POSIX.1e draft specification. The following functions are Linux extensions: <b>kdk_set_inhibit_lockscreen</b>() and <b>kdk_un_inhibit_lockscreen</b>().</p> <h2>SEE ALSO</h2>
<p><b>kdk_set_inhibit_lockscreen</b>(3) and <b>kdk_un_inhibit_lockscreen</b>(3).</p>
