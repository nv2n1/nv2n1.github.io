---
title: "ERR_clear_last_mark(3)"
name: "err_clear_last_mark"
section: "3"
letter: "e"
url: "/docs/linux/man/3-err_clear_last_mark/"
description: "ERR_set_mark, ERR_clear_last_mark, ERR_pop_to_mark, ERR_count_to_mark, ERR_pop – set mark, clear mark, pop errors until mark and pop last error"
---

<p>ERR_set_mark, ERR_clear_last_mark, ERR_pop_to_mark, ERR_count_to_mark, ERR_pop – set mark, clear mark, pop errors until mark and pop last error</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/err.h&gt;
 int ERR_set_mark(void);
 int ERR_pop_to_mark(void);
 int ERR_clear_last_mark(void);
 int ERR_count_to_mark(void);
 int ERR_pop(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>ERR_set_mark()</b> sets a mark on the current topmost error record if there is one.</p>
<p><b>ERR_pop_to_mark()</b> will pop the top of the error stack until a mark is found. The mark is then removed. If there is no mark, the whole stack is removed.</p>
<p><b>ERR_clear_last_mark()</b> removes the last mark added if there is one.</p>
<p><b>ERR_count_to_mark()</b> returns the number of entries on the error stack above the most recently marked entry, not including that entry. If there is no mark in the error stack, the number of entries in the error stack is returned.</p>
<p><b>ERR_pop()</b> unconditionally pops a single error entry from the top of the error stack (which is the entry obtainable via <b>ERR_peek_last_error</b>(3)).</p> <h2>RETURN VALUES</h2>
<p><b>ERR_set_mark()</b> returns 0 if the error stack is empty, otherwise 1.</p>
<p><b>ERR_clear_last_mark()</b> and <b>ERR_pop_to_mark()</b> return 0 if there was no mark in the error stack, which implies that the stack became empty, otherwise 1.</p>
<p><b>ERR_count_to_mark()</b> returns the number of error stack entries found above the most recent mark, if any, or the total number of error stack entries.</p>
<p><b>ERR_pop()</b> returns 1 if an error was popped or 0 if the error stack was empty.</p> <h2>HISTORY</h2>
<p><b>ERR_count_to_mark()</b> was added in OpenSSL 3.2. <b>ERR_pop()</b> was added in OpenSSL 3.3.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2003-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
