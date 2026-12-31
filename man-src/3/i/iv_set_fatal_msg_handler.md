---

title: "iv_set_fatal_msg_handler(3)"
name: "iv_set_fatal_msg_handler"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iv_set_fatal_msg_handler/"
description: "iv_fatal, iv_set_fatal_msg_handler – ivykis fatal error condition handling"
---

<p>iv_fatal, iv_set_fatal_msg_handler – ivykis fatal error condition handling</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;iv.h&gt;
void iv_fatal(const char *fmt, ...);
void iv_set_fatal_msg_handler(void (*handler)(const char *msg));</code></pre><h2>DESCRIPTION</h2>
<p><b>iv_fatal</b> aborts the running program, after possibly emitting an error message. The <b>fmt</b> parameter is a <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3)-style format string, the message to be logged.</p>
<p>If no handler is set (the default), the formatted message will be sent to <b>syslog</b>, with critical severity. Otherwise the <b>handler</b> as set by <b>iv_set_fatal_msg_handler</b> will be used instead.</p>
<p><b>iv_fatal</b> is also used internally by ivykis, whenever a fatal situation is detected.</p>
<p><b>iv_set_fatal_msg_handler</b> can be used to set an alternative (as opposed to <b>syslog</b>) function to call from <b>iv_fatal</b>, and its argument should be a function that does not return, and takes a single string as argument - the formatted error message.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ivykis/">ivykis</a></b>(3), <b><a href="/docs/linux/man/3-iv_examples/">iv_examples</a></b>(3)</p>
