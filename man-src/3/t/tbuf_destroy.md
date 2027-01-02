---
title: "tbuf_destroy(3)"
name: "tbuf_destroy"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tbuf_destroy/"
description: "tbuf_create, tbuf_destroy, tbuf_copy, tbuf_cat, tbuf_length, tbuf_chars – manipulate text editor buffer"
---

<p>tbuf_create, tbuf_destroy, tbuf_copy, tbuf_cat, tbuf_length, tbuf_chars – manipulate text editor buffer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;publib.h&gt;
Tbuf *tbuf_create(const char *chars, size_t len);
void tbuf_destroy(Tbuf *tbuf);
Tbuf *tbuf_copy(Tbuf *tbuf, size_t offset, size_tlen);
Tbuf *tbuf_cat(Tbuf *tbuf, Tbuf * tbuf);
size_t tbuf_length(Tbuf *tbuf);
void tbuf_chars(char *chars, Tbuf *tbuf, size_t offset, size_t len);</code></pre><h2>DESCRIPTION</h2>
<p>These routines create and manipulate simple text editor buffers, which can also be thought of as arbitrarily large text strings. The buffers are one-dimensional (i.e., not automatically divided into lines), and are indexed with character offsets. They are 8-bit and binary clean, i.e., they may contain any 8-bit characters, including the zero byte ('\0').</p>
<p><b>tbuf_create</b> creates a buffer from a C character array, and <b>tbuf_destroy</b> destroys it. Once it's created, a buffer may not be modified. Instead, a new buffer needs to be created, using <b>tbuf_cat</b> and <b>tbuf_copy</b>. They create the new buffer so that it shares as much memory as possible with the old buffer, so the immutability does not necessarily waste memory much. By never changing a buffer, it is rather simple to implement undo and redo: you only need to keep a list of buffers and display the suitable one to the user. The caller should remember to call <b>tbuf_destroy</b> for unnecessary buffers, of course.</p>
<p><b>tbuf_length</b> returns the number of characters in the buffer. <b>tbuf_copy</b> copies part of a buffer into a C character array. The array is <i>not</i> zero-terminated; the caller must do it himself.</p> <h2>RETURN VALUE</h2>
<p><b>tbuf_create</b>, <b>tbuf_copy</b>, and <b>tbuf_cat</b> return a pointer to the new buffer, or NULL if the operation failed.</p>
<p><b>tbuf_length</b> returns the number of characters in the buffer.</p>
<p><b>tbuf_destroy</b> and <b>tbuf_chars</b> return nothing and cannot fail.</p> <h2>SEE ALSO</h2>
<p><b>publib</b>(3), <b>sbuf</b>(3)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius, liw@iki.fi.</p>
