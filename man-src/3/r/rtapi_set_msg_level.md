---
title: "rtapi_set_msg_level(3)"
name: "rtapi_set_msg_level"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtapi_set_msg_level/"
description: "rtapi_get_msg_level, rtapi_set_msg_level – Get or set the logging level"
---

<p>rtapi_get_msg_level, rtapi_set_msg_level – Get or set the logging level</p>
 <h2>SYNTAX</h2>
<p> <br/> int rtapi_set_msg_level(int <i>level</i>)</p>

<p> <br/> int rtapi_get_msg_level()</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt><i>level</i></dt> 
<dd>The desired logging level  </dd>
</dl> <h2>DESCRIPTION</h2>
<p>Get or set the RTAPI message level used by <b>rtapi_print_msg</b>. Depending on the RTOS, this level may apply to a single RTAPI module, or it may apply to a group of modules.</p>
 <h2>REALTIME CONSIDERATIONS</h2>
<p>May be called from non-realtime, init/cleanup, and realtime code.</p>
 <h2>RETURN VALUE</h2>
<p><b>rtapi_set_msg_level</b> returns a status code, and <b>rtapi_get_msg_level</b> returns the current level. RTAPI_MSG_NONE = 0, RTAPI_MSG_ERR = 1, RTAPI_MSG_WARN = 2, RTAPI_MSG_INFO = 3, RTAPI_MSG_DBG = 4 RTAPI_MSG_ALL = 5</p>
 <h2>SEE ALSO</h2>
<p><b>rtapi_print_msg(3rtapi)</b></p>
