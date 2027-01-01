---
title: "ts_error_fn(3)"
name: "ts_error_fn"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ts_error_fn/"
description: "ts_error_fn – use a custom error function for libts library errors"
---

<p>ts_error_fn – use a custom error function for libts library errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tslib.h&gt;
int (*ts_error_fn)(const char *fmt, va_list ap);</code></pre><h2>DESCRIPTION</h2>
<p><b>ts_error_fn</b>() is by default implemented similar like this:</p>
<pre>static int errfn(const char *fmt, va_list ap)
{
        return vfprintf(stderr, fmt, ap);
}       
</pre>
<p>inside the library. It is exposed to the user and can be replaced by a custom error function. Simply assign your custom implementation to <b>ts_error_fn</b> like</p>
<pre>ts_error_fn = my_custom_errfn;
</pre>
<p>It can be used to write the system log files, for example. The ts_print_mt test program has an example.</p> <h2>RETURN VALUE</h2>
<p>user defined.</p>
 <h2>SEE ALSO</h2>
<p><b>ts_read</b>(3), <b>ts_open</b>(3), <b>ts_setup</b>(3), <b>ts_close</b>(3), <b>ts.conf</b>(5)</p>
