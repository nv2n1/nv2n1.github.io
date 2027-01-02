---
title: "termkey_push_bytes(3)"
name: "termkey_push_bytes"
section: "3"
letter: "t"
url: "/docs/linux/man/3-termkey_push_bytes/"
description: "termkey_push_bytes – supply more bytes to the input buffer"
---

<p>termkey_push_bytes – supply more bytes to the input buffer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;termkey.h&gt;
size_t termkey_push_bytes(TermKey *tk, const char *bytes, size_t len);</code></pre><p>Link with -ltermkey.</p><h2>DESCRIPTION</h2>
<p><b>termkey_push_bytes</b>() allows more bytes of input to be supplied directly into the input buffer of the <b>termkey</b>(7) instance. If there was no buffer space remaining then -1 is returned with <i>errno</i> set to <b>ENOMEM</b>.</p>
<p>This function, along with <b>termkey_getkey</b>(3), makes it possible to use the <b>termkey</b> instance with a source of bytes other than from reading a filehandle.</p>
<p>For synchronous usage, <b>termkey_waitkey</b>(3) performs the input blocking task. For use against a regular stream filehandle that supports <b><a href="/docs/linux/man/2-read/">read</a></b>(2), see <b>termkey_advisereadable</b>(3).</p> <h2>RETURN VALUE</h2>
<p><b>termkey_push_bytes</b>() the number of bytes consumed from the input (which may be smaller than the length provided, if the buffer runs out of space) or -1 cast to <b>size_t</b> if an error occurs, in which case <i>errno</i> is set accordingly.</p> <h2>SEE ALSO</h2>
<p><b>termkey_getkey</b>(3), <b>termkey_advisereadable</b>(3), <b>termkey</b>(7)</p>
