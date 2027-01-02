---
title: "termkey_set_buffer_size(3)"
name: "termkey_set_buffer_size"
section: "3"
letter: "t"
url: "/docs/linux/man/3-termkey_set_buffer_size/"
description: "termkey_set_buffer_size, termkey_get_buffer_size – control the buffer size"
---

<p>termkey_set_buffer_size, termkey_get_buffer_size – control the buffer size</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;termkey.h&gt;
int termkey_set_buffer_size(TermKey *tk, size_t size);
size_t termkey_get_buffer_size(TermKey *tk);</code></pre><p>Link with -ltermkey.</p><h2>DESCRIPTION</h2>
<p><b>termkey_set_buffer_size</b>() changes the size of the buffer space in the <b>termkey</b>(7) instance to that given by <i>size</i>. Any bytes pending in the buffer will be preserved when resizing, though they will be truncated if the new size is smaller than the total number of bytes in the buffer.</p>
<p><b>termkey_get_buffer_size</b>() returns the size of the buffer set by the last call to <b>termkey_set_buffer_size</b>(), or the default initial size of 256 bytes.</p> <h2>RETURN VALUE</h2>
<p><b>termkey_set_buffer_size</b>() returns a true value, or zero if an error occurs. <b>termkey_get_buffer_size</b>() returns the current buffer size in bytes.</p> <h2>SEE ALSO</h2>
<p><b>termkey_new</b>(3), <b>termkey_get_buffer_remaining</b>(3), <b>termkey</b>(7)</p>
