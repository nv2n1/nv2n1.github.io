---
title: "termkey_get_buffer_remaining(3)"
name: "termkey_get_buffer_remaining"
section: "3"
letter: "t"
url: "/docs/linux/man/3-termkey_get_buffer_remaining/"
description: "termkey_get_buffer_remaining – returns the free buffer space"
---

<p>termkey_get_buffer_remaining – returns the free buffer space</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;termkey.h&gt;
size_t termkey_get_buffer_remaining(TermKey *tk);</code></pre><p>Link with -ltermkey.</p><h2>DESCRIPTION</h2>
<p><b>termkey_get_buffer_remaining</b>() returns the number of bytes of buffer space currently free in the <b>termkey</b>(7) instance. These bytes are free to use by <b>termkey_push_bytes</b>(3), or may be filled by <b>termkey_advisereadable</b>(3).</p> <h2>RETURN VALUE</h2>
<p><b>termkey_get_buffer_remaining</b>() returns a size in bytes.</p> <h2>SEE ALSO</h2>
<p><b>termkey_push_bytes</b>(3), <b>termkey_advisereadable</b>(3), <b>termkey_set_buffer_size</b>(3), <b>termkey_get_buffer_size</b>(3), <b>termkey_getkey</b>(3), <b>termkey</b>(7)</p>
