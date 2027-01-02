---
title: "rtapi_print(3)"
name: "rtapi_print"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtapi_print/"
description: "rtapi_print, rtapi_print_msg – print diagnostic messages"
---

<p>rtapi_print, rtapi_print_msg – print diagnostic messages</p>
 <h2>SYNTAX</h2>
<p>void rtapi_print(const char *<i>fmt</i>, <i>...</i>)</p>

<p>void rtapi_print_msg(int level, const char *<i>fmt</i>, <i>...</i>)</p>

<p>typedef void(*<b>rtapi_msg_handler_t</b>)(msg_level_t <i>level</i>, const char *<i>msg</i>);</p>
<p>void <b>rtapi_set_msg_handler</b>(rtapi_msg_handler_t <i>handler</i>);</p>
<p>rtapi_msg_handler_t <b>rtapi_get_msg_handler</b>(void);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>level</i></dt> 
<dd>A message level: One of <b>RTAPI_MSG_ERR</b>, <b>RTAPI_MSG_WARN</b>, <b>RTAPI_MSG_INFO</b>, or <b>RTAPI_MSG_DBG</b>.  </dd> 
<dt><i>handler</i></dt> 
<dd>A function to call from <b>rtapi_print</b> or <b>rtapi_print_msg</b> to actually output the message.  </dd> 
<dt><i>fmt, ...</i></dt> 
<dd>Other arguments are as for <i>rtapi_vsnprintf(3rtapi)</i>.  </dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>rtapi_print</b> and <b>rtapi_print_msg</b> work like the standard C printf functions, except that a reduced set of formatting operations are supported. Notably, formatting long-long values is not supported, and formatting floating-point values has different behavior than standard printf.</p>
<p>Depending on the RTOS, the default may be to print the message to stdout, stderr, a kernel log, etc. In RTAPI code, the action may be changed by a call to <b>rtapi_set_msg_handler</b>. A <b>NULL</b> argument to <b>rtapi_set_msg_handler</b> restores the default handler. <b>rtapi_msg_get_handler</b> returns the current handler. When the message came from <b>rtapi_print</b>, <i>level</i> is RTAPI_MSG_ALL.</p>
<p><b>rtapi_print_msg</b> works like rtapi_print but only prints if <i>level</i> is less than or equal to the current message level.</p>
 <h2>REALTIME CONSIDERATIONS</h2>
<p><b>rtapi_print</b> and <b>rtapi_print_msg</b> May be called from non-realtime, init/cleanup, and realtime code. <b>rtapi_get_msg_handler</b> and <b>rtapi_set_msg_handler</b> may be called from realtime init/cleanup code. A message handler passed to <b>rtapi_set_msg_handler</b> may only call functions that can be called from realtime code.</p>
 <h2>RETURN VALUE</h2>
<p>None.</p>
 <h2>SEE ALSO</h2>
<p><b>rtapi_set_msg_level(3rtapi)</b>, <b>rtapi_get_msg_level(3rtapi)</b>, <b>rtapi_vsnprintf(3rtapi)</b></p>
