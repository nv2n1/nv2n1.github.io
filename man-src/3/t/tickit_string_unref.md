---
title: "tickit_string_unref(3)"
name: "tickit_string_unref"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_string_unref/"
description: "tickit_string_ref, tickit_string_unref – adjust the refcount of a counted string"
---

<p>tickit_string_ref, tickit_string_unref – adjust the refcount of a counted string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
TickitString *tickit_string_ref(TickitString *s);
void tickit_string_unref(TickitString *s);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_string_ref</b>() increments the stored refcount of the given counted string instance by one. It returns the pointer argument itself, so it is useful for chaining.</p>
<p><b>tickit_string_unref</b>() decrements the stored refcount of the given counted string instance by one. If the refcount drops to zero, the instance is destroyed.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_string_ref</b>() returns a counted string instance pointer. <b>tickit_string_unref</b>() returns no value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_string_new</b>(3), <b>tickit_string</b>(7), <b>tickit</b>(7)</p>
