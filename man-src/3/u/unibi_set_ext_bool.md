---
title: "unibi_set_ext_bool(3)"
name: "unibi_set_ext_bool"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unibi_set_ext_bool/"
description: "unibi_get_ext_bool, unibi_set_ext_bool, unibi_get_ext_num, unibi_set_ext_num, unibi_get_ext_str, unibi_set_ext_str – access the extended capabilities of a terminal object"
---

<p>unibi_get_ext_bool, unibi_set_ext_bool, unibi_get_ext_num, unibi_set_ext_num, unibi_get_ext_str, unibi_set_ext_str – access the extended capabilities of a terminal object</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;unibilium.h&gt;
 int unibi_get_ext_bool(const unibi_term *ut, size_t i);
 int unibi_get_ext_num(const unibi_term *ut, size_t i);
 const char *unibi_get_ext_str(const unibi_term *ut, size_t i);
 
 void unibi_set_ext_bool(unibi_term *ut, size_t i, int b);
 void unibi_set_ext_num(unibi_term *ut, size_t i, int v);
 void unibi_set_ext_str(unibi_term *ut, size_t i, const char *s);</code></pre><h2>DESCRIPTION</h2>
<p>Get/set extended boolean, numeric, and string capabilities. <i>i</i> is the index of the extended capability to act on; it must be less than unibi_count_ext_bool(ut), unibi_count_ext_num(ut), or unibi_count_ext_str(ut), respectively.</p>
<p>Note that &quot;unibi_set_ext_str&quot; simply stores the pointer it is given; it will not free <i>s</i> or make a copy of the string.</p> <h2>SEE ALSO</h2>
<p><b>unibilium.h</b>(3)</p>
