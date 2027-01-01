---
title: "kdk_bios_free(3)"
name: "kdk_bios_free"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_bios_free/"
description: "kdk_bios_free – 释放内存"
---

<p>kdk_bios_free – 释放内存</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libkybios.h&gt;
extern void kdk_bios_free(char *info);
Link with -lkyhw.</code></pre><h2>Detailed Description</h2>
<p>The main function of this interface is to release the string returned by the bios module interface.</p>
<p>The argument <i>info</i> is the return value of the <b>kdk_bios_get_vendor</b> or <b>kdk_bios_get_version</b> of the functions</p> <h2>RETURN VALUE</h2>
<p>No return value</p> <h2>EXAMPLES</h2>
<pre>#include &quot;stdio.h&quot;
#include &quot;libkybios.h&quot;
#include &lt;stdlib.h&gt;</pre>
<pre>int main()
{
    char *vendor = kdk_bios_get_vendor();
    char *version = kdk_bios_get_version();
    printf(&quot;vendor: %s&quot;, vendor);
    printf(&quot;version: %s&quot;,version);
    kdk_bios_free(vendor);
    kdk_bios_free(version);
    return 0;
}
</pre> <h2>CONFORMING TO</h2>
<p>These functions are as per the withdrawn POSIX.1e draft specification. The following functions are Linux extensions: <b>kdk_bios_get_version</b>(). and <b>kdk_bios_get_vendor</b>().</p> <h2>SEE ALSO</h2>
<p><b>kdk_bios_get_version</b>(3). and <b>kdk_bios_get_vendor</b>(3).</p>
