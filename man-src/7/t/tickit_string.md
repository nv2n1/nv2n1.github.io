---
title: "tickit_string(7)"
name: "tickit_string"
section: "7"
letter: "t"
url: "/docs/linux/man/7-tickit_string/"
description: "TickitString – a reference-counted string buffer"
---

<p>TickitString – a reference-counted string buffer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
typedef struct TickitString;</code></pre><h2>DESCRIPTION</h2>
<p>A <b>TickitString</b> instance stores a NUL-terminated character buffer (i.e. a plain C string) and a reference count. It allows string buffers to be efficiently shared while their usage is tracked, and reclaimed once no longer required.</p> <h2>FUNCTIONS</h2>
<p>A new <b>TickitString</b> instance is created by calling <b>tickit_string_new</b>(3). Once constructed, its buffer can be read by calling <b>tickit_string_get</b>(3) and its length queried by <b>tickit_string_len</b>(3). The buffer should be considered immutable; it cannot be modified.</p>
<p>A string instance maintains a reference count to make it easier for applications to share and manage the lifetime of these buffers. A new string starts with a count of one, and it can be adjusted using <b>tickit_string_ref</b>(3) and <b>tickit_string_unref</b>(3). When the count reaches zero the instance is destroyed.</p> <h2>SEE ALSO</h2>
<p><b>tickit</b>(7)</p>
