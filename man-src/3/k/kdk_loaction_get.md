---
title: "kdk_loaction_get(3)"
name: "kdk_loaction_get"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_loaction_get/"
description: "kdk_loaction_get – 获取本地地址信息"
---

<p>kdk_loaction_get – 获取本地地址信息</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libkylocation.h&gt;
extern char *kdk_loaction_get();
Link with -lkylocation.</code></pre><h2>Detailed Description</h2>
<p>The main function of the interface is to obtain local address information.</p> <h2>RETURN VALUE</h2>
<p>On success, returns the address information in JSON format of type char *.</p>
<p>On error, return <b>NULL.</b></p> <h2>EXAMPLES</h2>
<pre>#include &quot;stdio.h&quot;
#include &quot;libkylocation.h&quot;
int main()
{
    printf(&quot;location: %s&quot;, kdk_loaction_get());
    return 0;
}
</pre> <h2>CONFORMING TO</h2>
<p>These functions are as per the withdrawn POSIX.1e draft specification.</p>
