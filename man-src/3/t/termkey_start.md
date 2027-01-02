---
title: "termkey_start(3)"
name: "termkey_start"
section: "3"
letter: "t"
url: "/docs/linux/man/3-termkey_start/"
description: "termkey_start, termkey_stop, termkey_is_started – enable or disable terminal operations"
---

<p>termkey_start, termkey_stop, termkey_is_started – enable or disable terminal operations</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;termkey.h&gt;
int termkey_start(TermKey *tk);
int termkey_stop(TermKey *tk);
int termkey_is_started(TermKey *tk);</code></pre><p>Link with -ltermkey.</p><h2>DESCRIPTION</h2>
<p><b>termkey_start</b>() enables the terminal IO operations of the given <b>termkey</b>(7) instance, including sending a terminal control sequence and setting the <b><a href="/docs/linux/man/3-termios/">termios</a></b>(3) modes required.</p>
<p><b>termkey_stop</b>() disables terminal IO operations, by reversing the steps taken by <b>termkey_start</b>(). A newly-constructed <b>termkey</b> instance will have terminal IO enabled already.</p>
<p><b>termkey_is_started</b>() enquires whether terminal IO is currently enabled.</p> <h2>RETURN VALUE</h2>
<p>If successful, <b>termkey_start</b>() and <b>termkey_stop</b>() return a true value. On failure, zero is returned with <i>errno</i> set to indicate the failure. <b>termkey_is_started</b>() returns true or false to indicate whether terminal IO is currently enabled.</p> <h2>SEE ALSO</h2>
<p><b>termkey_new</b>(3), <b>termkey</b>(7)</p>
