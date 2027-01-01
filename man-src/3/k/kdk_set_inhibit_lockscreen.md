---
title: "kdk_set_inhibit_lockscreen(3)"
name: "kdk_set_inhibit_lockscreen"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_set_inhibit_lockscreen/"
description: "kdk_set_inhibit_lockscreen – 设置禁止锁屏"
---

<p>kdk_set_inhibit_lockscreen – 设置禁止锁屏</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libkylockscreen.h&gt;
extern uint32_t kdk_set_inhibit_lockscreen(const char *appName, const char *reason);
Link with -lkypowermanagement.</code></pre><h2>Detailed Description</h2>
<p>The main function of the interface is to set the lock screen to suppress.</p>
<p>The argument <i>appName</i> is the application name.</p>
<p>The argument <i>reason</i> is the reason for disabling the lock screen.</p> <h2>RETURN VALUE</h2>
<p>On success, return <b>0.</b></p>
<p>On error, return <b>-1.</b></p> <h2>EXAMPLES</h2>
<pre>#include &lt;libkylockscreen.h&gt;
#include &lt;stdio.h&gt;
int main(void)
{
    char appName[] = &quot;test-package&quot;;
    char reason[] = &quot;test-reason&quot;;
    uint32_t flag;
    if ((flag = kdk_set_inhibit_lockscreen(appName , reason)) == 0) {
        printf(&quot;set inhibit lock screen fail !0);
        return -1;
    }
    if (kdk_un_inhibit_lockscreen(flag)) {
        printf(&quot;un inhibit lock screen fail !0);
        return -1;
    }
    return 0;
}</pre> <h2>CONFORMING TO</h2>
<p>These functions are as per the withdrawn POSIX.1e draft specification. The following functions are Linux extensions: <b>kdk_un_inhibit_lockscreen</b>().</p> <h2>SEE ALSO</h2>
<p><b>kdk_un_inhibit_lockscreen</b>(3).</p>
