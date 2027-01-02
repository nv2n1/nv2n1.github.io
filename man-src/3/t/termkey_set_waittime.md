---
title: "termkey_set_waittime(3)"
name: "termkey_set_waittime"
section: "3"
letter: "t"
url: "/docs/linux/man/3-termkey_set_waittime/"
description: "termkey_set_waittime, termkey_get_waittime – control the wait time for multibyte sequences"
---

<p>termkey_set_waittime, termkey_get_waittime – control the wait time for multibyte sequences</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;termkey.h&gt;
void termkey_set_waittime(TermKey *tk, int msec);
int termkey_get_waittime(TermKey *tk);</code></pre><p>Link with -ltermkey.</p><h2>DESCRIPTION</h2>
<p><b>termkey_set_waittime</b>() sets the number of milliseconds that <b>termkey_waitkey</b>(3) will wait for the remaining bytes of a multibyte sequence if it detects the start of a partially-complete one.</p>
<p><b>termkey_get_waittime</b>() returns the value set by the last call to <b>termkey_set_waittime</b>(), or the default value if a different has not been set.</p> <h2>RETURN VALUE</h2>
<p><b>termkey_set_waittime</b>() returns no value. <b>termkey_get_waittime</b>() returns the current wait time in milliseconds.</p> <h2>SEE ALSO</h2>
<p><b>termkey_getkey</b>(3), <b>termkey_waitkey</b>(3), <b>termkey</b>(7)</p>
