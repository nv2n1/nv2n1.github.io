---
title: "tickit_utf8_put(3)"
name: "tickit_utf8_put"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_utf8_put/"
description: "tickit_utf8_put – append a UTF-8 encoded codepoint to a buffer"
---

<p>tickit_utf8_put – append a UTF-8 encoded codepoint to a buffer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
size_t tickit_utf8_put(char *str, size_t len, long codepoint);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_utf8_put</b>() appends bytes into a buffer to represent the given codepoint. The <small>UTF-8</small> bytes will be appended directly starting from <i>str</i>, and the function then returns the total number of bytes appended. The length of the buffer should be given to as <i>len</i>; if the buffer is not long enough then it is left unmodified and -1 is returned instead. If <i>str</i> is NULL then the function will simply return the number of bytes it would need to append to represent the codepoint.</p>
<p>This function does not expect the buffer to be NUL-terminated, and it will not terminate the buffer with a NUL byte on completion.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_utf8_put</b>() returns the number of bytes appended to the buffer, or -1 if the buffer was not long enough.</p> <h2>SEE ALSO</h2>
<p><b>tickit_utf8_seqlen</b>(3), <b>tickit</b>(7)</p>
