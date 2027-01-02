---
title: "unibi_from_mem(3)"
name: "unibi_from_mem"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unibi_from_mem/"
description: "unibi_from_mem – construct a terminal object from a compiled terminfo entry"
---

<p>unibi_from_mem – construct a terminal object from a compiled terminfo entry</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;unibilium.h&gt;
 
 unibi_term *unibi_from_mem(const char *p, size_t n);</code></pre><h2>DESCRIPTION</h2>
<p>This function parses a compiled terminfo entry that starts at <i>p</i> and is <i>n</i> bytes long, and constructs a &quot;unibi_term&quot; object from it. When you're done with this object, you should call &quot;unibi_destroy&quot; to free it.</p>
<p>&quot;unibi_from_mem&quot; parses both the traditional ncurses terminfo format (starting with the bytes &quot;1A 01&quot;) and the newer &quot;wide integer&quot; format (starting with the bytes &quot;1E 02&quot;).</p> <h2>RETURN VALUE</h2>
<p>A pointer to a new &quot;unibi_term&quot;. In case of failure, &quot;NULL&quot; is returned and &quot;errno&quot; is set.</p> <h2>ERRORS</h2>
<dl> 
<dt>&quot;EINVAL&quot;</dt> 
<dd>The bytes <i>p</i> points at don't look like a valid terminfo entry.</dd> 
<dt>&quot;EFAULT&quot;</dt> 
<dd><i>n</i> is too small for a valid terminfo entry.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>unibilium.h</b>(3), <b>unibi_dump</b>(3), <b>unibi_destroy</b>(3), <b>unibi_from_fp</b>(3), <b>unibi_from_fd</b>(3), <b>unibi_from_file</b>(3), <b>unibi_from_term</b>(3), <b>unibi_from_env</b>(3)</p>
