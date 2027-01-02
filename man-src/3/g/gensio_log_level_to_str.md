---
title: "gensio_log_level_to_str(3)"
name: "gensio_log_level_to_str"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gensio_log_level_to_str/"
description: "gensio_set_log_mask, gensio_get_log_mask, gensio_log_level_to_str – Logging and seting which gensio logs are passed or ignored"
---

<p>gensio_set_log_mask, gensio_get_log_mask, gensio_log_level_to_str – Logging and seting which gensio logs are passed or ignored</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gensio/gensio.h&gt;</code></pre><dl> 
<dt><b>void gensio_set_log_mask(unsigned int mask);</b></dt> 
 
<dt><b>unsigned int gensio_get_log_mask(void);</b></dt> 
 
<dt><b>const char *gensio_log_level_to_str(enum gensio_log_levels level);</b></dt> 
 
<dt><b>void gensio_vlog(struct gensio_os_funcs *o,</b></dt> 
<dd><b>enum gensio_log_levels level,</b> <br/> <b>const char *str, va_list args);</b></dd> 
<dt><b>void gensio_log(struct gensio_os_funcs *o,</b></dt> 
<dd><b>enum gensio_log_levels level,</b> <br/> <b>const char *str, ...);</b></dd>
</dl><h2>DESCRIPTION</h2>
<p>The log mask is a global variable in the gensio library that sets what level of logs are delivered through the vlog function pointer in <b>gensio_os_funcs.</b> Log levels are:</p>

<dl> 
 
<dd>GENSIO_LOG_FATAL GENSIO_LOG_ERR GENSIO_LOG_WARNING GENSIO_LOG_INFO GENSIO_LOG_DEBUG</dd>
</dl>
<p>with obvious meanings. There is also:</p>

<dl> 
 
<dd>GENSIO_LOG_MASK_ALL</dd>
</dl>
<p>which is a bitmask of all the log levels.</p>
<p>The default log mask is <b>(1 &lt;&lt; GENSIO_LOG_FATAL | 1 &lt;&lt; GENSIO_LOG_ERR).</b> Setting other log values can be helpful in debugging problems with gensios.</p>
<p><b>gensio_log_level_to_str</b> converts a log level to a string representation of that level.</p>
<p><b>gensio_vlog</b> and <b>gensio_log</b> are the functions used to generate logs. These are primarily for use in the gensio library, though you may use them, too, if you like.</p> <h2>SEE ALSO</h2>
<p>gensio(5), gensio_os_funcs(3)</p>
