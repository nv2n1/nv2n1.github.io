---
title: "loc_set_log_fn(3)"
name: "loc_set_log_fn"
section: "3"
letter: "l"
url: "/docs/linux/man/3-loc_set_log_fn/"
description: "loc_set_log_fn – Sets the log callback function"
---

<p>loc_set_log_fn – Sets the log callback function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libloc/libloc.h&gt;
void loc_set_log_fn(struct loc_ctx* ctx, void (*log_fn)(struct loc_ctx* ctx, int priority, const char* file, int line, const char* fn, const char* format, va_list args)</code></pre><h2>DESCRIPTION</h2>
<p>libloc can use the calling application’s logging system by setting this callback.</p>
<p>It will be called once for each log message according to the configured log level.</p> <h2>SEE ALSO</h2>
<p><b>libloc</b>(3)</p> <h2>AUTHORS</h2>
<p>Michael Tremer</p>
