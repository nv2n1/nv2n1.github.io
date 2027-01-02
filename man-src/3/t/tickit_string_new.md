---
title: "tickit_string_new(3)"
name: "tickit_string_new"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_string_new/"
description: "tickit_string_new – create a counted string"
---

<p>tickit_string_new – create a counted string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
TickitString *tickit_string_new(const char *str, size_t len);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_string_new</b>() creates a new <b>TickitString</b> instance. It will be initialised with the contents of the given string buffer.</p>
<p>The reference count of a newly-constructed string instance will be one. This can be incremented or decremented using <b>tickit_string_ref</b>(3) and <b>tickit_string_unref</b>(3). When its reference count reaches zero it is destroyed.</p> <h2>RETURN VALUE</h2>
<p>If successful, <b>tickit_string_new</b>() returns a pointer to the new instance.</p> <h2>SEE ALSO</h2>
<p><b>tickit_string_get</b>(3), <b>tickit_string</b>(7), <b>tickit</b>(7)</p>
