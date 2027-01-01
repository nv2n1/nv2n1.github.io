---
title: "kdk_bios_get_version(3)"
name: "kdk_bios_get_version"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_bios_get_version/"
description: "kdk_bios_get_version – 获取bios版本"
---

<p>kdk_bios_get_version – 获取bios版本</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libkybios.h&gt;
extern const char* kdk_bios_get_version();
Link with -lkyhw.</code></pre><h2>Detailed Description</h2>
<p>The main function of the interface is to obtain bios version</p> <h2>RETURN VALUE</h2>
<p>On success, returns the bios version of type char*; The returned string needs to be released by <i>free</i></p>
<p>On error, return <b>NULL.</b></p> <h2>EXAMPLES</h2>
<pre>#include &lt;stdio.h&gt;
#include &quot;libkybios.h&quot;
#include &lt;stdlib.h&gt;</pre>
<pre>int main()
{
    char *vendor = kdk_bios_get_vendor();
    char *version = kdk_bios_get_version();
    printf(&quot;vendor: %s&quot;, vendor);
    printf(&quot;version: %s&quot;,version);
    free(vendor);
    free(version);
    return 0;
}</pre> <h2>CONFORMING TO</h2>
<p>These functions are as per the withdrawn POSIX.1e draft specification. The following functions are Linux extensions: <b>kdk_bios_get_vendor</b>(). and <b>kdk_bios_free</b>().</p> <h2>SEE ALSO</h2>
<p><b>kdk_bios_get_vendor</b>(3). and <b>kdk_bios_free</b>(3).</p>
