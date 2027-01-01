---
title: "libkyusb(3)"
name: "libkyusb"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libkyusb/"
description: "kdk_usb_get_list, kdk_usb_free – 获取usb信息"
---

<p>kdk_usb_get_list, kdk_usb_free – 获取usb信息</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libkyusb.h&gt;
extern pDriverInfoList kdk_usb_get_list();
extern void kdk_usb_free(pDriverInfoList list);
Link with -lkyusb.</code></pre><h2>Detailed Description</h2>
<p>This library contains usb information.</p> <h2>DATA STRUCTURES</h2>
<p>Structure <b>pDriverInfoList</b> contains information related to a usb information:</p>
<p><b>typedef struct driver_list {</b> <br/> struct driver_info *data; <br/> struct driver_list *next; <br/> } DriverInfoList, *pDriverInfoList;<b></b></p>
<p>There are other members not documented here, which are only meant for libkyusb internal use.</p>
<p>Structure <b>driver_info</b> contains information related to a usb information:</p>
<p><b>typedef struct driver_info {</b> <br/> char name[32]; //名称 <br/> char type[2 + 1]; //类型 <br/> char pid[4 + 1]; <br/> char vid[4 + 1]; <br/> char serialNo[32]; //序列号 <br/> char devNode[32]; //路径 <br/> } DriverInfo, *pDriverInfo;<b></b></p>
<p>There are other members not documented here, which are only meant for libkyusb internal use.</p> <h2>RETURN VALUE</h2>
<p>The return value is generally specific to the individual function called.</p> <h2>CONFORMING TO</h2>
<p>These functions are as per the withdrawn POSIX.1e draft specification. The following functions are Linux extensions: <b>kdk_usb_get_list</b>() and <b>kdk_usb_free</b>().</p> <h2>SEE ALSO</h2>
<p><b>kdk_usb_get_list</b>(3) and <b>kdk_usb_free</b>(3).</p>
