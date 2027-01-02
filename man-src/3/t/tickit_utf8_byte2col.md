---
title: "tickit_utf8_byte2col(3)"
name: "tickit_utf8_byte2col"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_utf8_byte2col/"
description: "tickit_utf8_mbswidth, tickit_utf8_byte2col, tickit_utf8_col2byte – count the column width of a Unicode string"
---

<p>tickit_utf8_mbswidth, tickit_utf8_byte2col, tickit_utf8_col2byte – count the column width of a Unicode string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
int tickit_utf8_mbswidth(const char *str);
int tickit_utf8_byte2col(const char *str, size_t byte);
size_t tickit_utf8_col2byte(const char *str, int col );</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p>These functions are a set of shortcut wrappers around <b>tickit_utf8_count</b>(3) for performing a single simple counting operation on a given string. When performing multiple operations on a given string, it is more efficient to use <b>tickit_utf8_count</b>() directly.</p>
<p><b>tickit_utf8_mbswidth</b>() returns the number of columns wide the given Unicode string consumes.</p>
<p><b>tickit_utf8_byte2col</b>() and <b>tickit_utf8_col2byte</b>() convert between byte and column indexes within a given string; returning one when given the other.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_utf8_mbswidth</b>() and <b>tickit_utf8_byte2col</b>() return an integer column count. <b>tickit_utf8_col2byte</b>() returns an integer byte count.</p> <h2>SEE ALSO</h2>
<p><b>tickit_utf8_count</b>(3), <b>tickit</b>(7)</p>
