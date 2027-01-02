---
title: "rtapi_list(3)"
name: "rtapi_list"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtapi_list/"
description: "rtapi_list.h – RTAPI wrappers for linux kernel functionality"
---

<p>rtapi_list.h – RTAPI wrappers for linux kernel functionality</p>
 <h2>SYNTAX</h2>
<p>#include &lt;rtapi_list.h&gt;</p>
<p>struct rtapi_list_head;</p>
<p>void rtapi_list_add(struct rtapi_list_head *new_, struct rtapi_list_head *head);</p>
<p>void rtapi_list_add_tail(struct rtapi_list_head *new_, struct rtapi_list_head *head);</p>
<p>void rtapi_list_del(struct rtapi_list_head *entry);</p>
<p>void RTAPI_INIT_LIST_HEAD(struct rtapi_list_head *entry);</p>
<p>rtapi_list_for_each(pos, head) { ... }</p>
<p>rtapi_list_entry(ptr, type, member)</p>
 <h2>DESCRIPTION</h2>
<p>In kernel space, each rtapi_xxx or RTAPI_XXX identifier is mapped to the underlying kernel functionality, if available.</p>
<p>In userspace, or in kernels where the underlying functionality is not provided by a kernel, generally another implementation--possibly with reduced functionality--is provided. (For example, the userspace implementation for rtapi_device_register always succeeds)</p> <h2>REALTIME CONSIDERATIONS</h2>
<p>Call from init/cleanup code and from realtime tasks. These functions will cause illegal instruction exceptions in non-realtime components, as well as in uspace rtapi_app when it is not setuid root.</p> <h2>RETURN VALUE</h2>
<p>As in Linux.</p>
