---
title: "kdk_usb_get_list(3)"
name: "kdk_usb_get_list"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_usb_get_list/"
description: "kdk_usb_get_list – 获取外接usb设备信息"
---

<p>kdk_usb_get_list – 获取外接usb设备信息</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libkyusb.h&gt;
extern pDriverInfoList kdk_usb_get_list();
Link with -lkyusb.</code></pre><h2>Detailed Description</h2>
<p>The main function of the interface is to obtain the external usb device information.</p> <h2>RETURN VALUE</h2>
<p>On success, returns a pointer to a <i>pDriverInfoList</i> structure containing usb information.</p>
<p>The <i>pDriverInfoList</i> structure is defined in <i>&lt;libkyusb.h&gt;</i> as follows:</p>
<p> <br/> typedef struct driver_list <br/> { <br/> struct driver_info *data; <br/> struct driver_list *next; <br/> } DriverInfoList, *pDriverInfoList;</p>
<p> <br/> typedef struct driver_info <br/> { <br/> char name[32]; //名称 <br/> char type[2 + 1]; //类型 <br/> char pid[4 + 1]; <br/> char vid[4 + 1]; <br/> char serialNo[32]; //序列号 <br/> char devNode[32]; //路径 <br/> } DriverInfo, *pDriverInfo;</p>
<p>On error, return <b>NULL.</b></p> <h2>EXAMPLES</h2>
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
<p>These functions are as per the withdrawn POSIX.1e draft specification. The following functions are Linux extensions: <b>kdk_usb_free</b>().</p> <h2>SEE ALSO</h2>
<p><b>kdk_usb_free</b>(3).</p>
