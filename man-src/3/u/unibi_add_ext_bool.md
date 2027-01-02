---
title: "unibi_add_ext_bool(3)"
name: "unibi_add_ext_bool"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unibi_add_ext_bool/"
description: "unibi_add_ext_bool, unibi_add_ext_num, unibi_add_ext_str – add extended capabilities to a terminal object"
---

<p>unibi_add_ext_bool, unibi_add_ext_num, unibi_add_ext_str – add extended capabilities to a terminal object</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;unibilium.h&gt;
 size_t unibi_add_ext_bool(unibi_term *ut, const char *t, int b);
 size_t unibi_add_ext_num(unibi_term *ut, const char *t, int v);
 size_t unibi_add_ext_str(unibi_term *ut, const char *t, const char *s);</code></pre><h2>DESCRIPTION</h2>
<p>Add an extended boolean, numeric, or string capability with the specified name and value.</p>
<p>Note that these functions simply store any pointers they are given. They will not free <i>t</i> or <i>s</i> or copy any strings.</p> <h2>RETURN VALUE</h2>
<p>The return value is the index of the new capability, which can be used in <b>unibi_get_ext_bool</b>(3), <b>unibi_set_ext_bool</b>(3), etc. If an error occurs, &quot;SIZE_MAX&quot; is returned.</p> <h2>SEE ALSO</h2>
<p><b>unibilium.h</b>(3), <b>unibi_del_ext_bool</b>(3), <b>unibi_del_ext_num</b>(3), <b>unibi_del_ext_str</b>(3)</p>
