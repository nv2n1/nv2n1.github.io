---
title: "auparse_new_buffer(3)"
name: "auparse_new_buffer"
section: "3"
letter: "a"
url: "/docs/linux/man/3-auparse_new_buffer/"
description: "auparse_new_buffer – replace the buffer in the parser"
---

<p>auparse_new_buffer – replace the buffer in the parser</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;auparse.h&gt;
int auparse_new_buffer(auparse_state_t *au,constchar*"data,size_t"data_len);"</code></pre><dl> 
<dt><i>au</i></dt> 
<dd>The audit parse state</dd> 
<dt><i>data</i></dt> 
<dd>A buffer of data to give to the parser, it is <i>data_len</i> bytes long. The data is copied into the parser without modifying the original. Upon return the caller may free or reuse the data buffer.</dd> 
<dt><i>data_len</i></dt> 
<dd>The number of bytes in <i>data</i>  </dd>
</dl><h2>DESCRIPTION</h2>
<p><i>auparse_new_buffer</i> replaces the data that the parser works on. <i>auparse_init()</i> must have been called with a source type of AUSOURCE_BUFFER.</p>
 <h2>RETURN VALUE</h2>
<p>Returns 1 if an error occurs; otherwise, 0 for success.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-auparse_init/">auparse_init</a></b>(3)</p>
