---
title: "kdk_usb_free(3)"
name: "kdk_usb_free"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_usb_free/"
description: "kdk_usb_free – 释放kdk_usb_get_list返回的usb信息结构体"
---

<p>kdk_usb_free – 释放kdk_usb_get_list返回的usb信息结构体</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libkyusb.h&gt;
extern void kdk_usb_free(pDriverInfoList list);
Link with -lkyusb.</code></pre><h2>Detailed Description</h2>
<p>The main function of the interface is to release the usb information structure returned by the <i>kdk_usb_get_list.</i></p>
<p>The argument <i>list</i> is the return value of the <i>kdk_usb_get_list.</i></p> <h2>RETURN VALUE</h2>
<p>No return value</p> <h2>EXAMPLES</h2>
<pre>#include &quot;stdio.h&quot;
#include &quot;libkyusb.h&quot;
int main()
{
    pDriverInfoList list = kdk_usb_get_list();
    if(list)
    {
        pDriverInfoList tmp = list;
        while (tmp)
        {
            printf(&quot;Name: %s&quot;,tmp-&gt;data-&gt;name);
            printf(&quot;Class: %s&quot;,tmp-&gt;data-&gt;type);
            printf(&quot;PID: %s&quot;,tmp-&gt;data-&gt;pid);
            printf(&quot;VID: %s&quot;,tmp-&gt;data-&gt;vid);
            printf(&quot;Serial: %s&quot;,tmp-&gt;data-&gt;serialNo);
            printf(&quot;DevNode: %s0,tmp-&gt;data-&gt;devNode);
            tmp = tmp-&gt;next;
        }
        
    }
    kdk_usb_free(list);
    return 0;
}
</pre> <h2>CONFORMING TO</h2>
<p>These functions are as per the withdrawn POSIX.1e draft specification. The following functions are Linux extensions: <b>kdk_usb_get_list</b>().</p> <h2>SEE ALSO</h2>
<p><b>kdk_usb_get_list</b>(3).</p>
