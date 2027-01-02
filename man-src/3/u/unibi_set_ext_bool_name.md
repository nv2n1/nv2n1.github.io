---
title: "unibi_set_ext_bool_name(3)"
name: "unibi_set_ext_bool_name"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unibi_set_ext_bool_name/"
description: "unibi_get_ext_bool_name, unibi_set_ext_bool_name, unibi_get_ext_num_name, unibi_set_ext_num_name, unibi_get_ext_str_name, unibi_set_ext_str_name – access the names of extended capabilities of a terminal object"
---

<p>unibi_get_ext_bool_name, unibi_set_ext_bool_name, unibi_get_ext_num_name, unibi_set_ext_num_name, unibi_get_ext_str_name, unibi_set_ext_str_name – access the names of extended capabilities of a terminal object</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;unibilium.h&gt;
 const char *unibi_get_ext_bool_name(const unibi_term *ut, size_t i);
 const char *unibi_get_ext_num_name(const unibi_term *ut, size_t i);
 const char *unibi_get_ext_str_name(const unibi_term *ut, size_t i);
 
 void unibi_set_ext_bool_name(unibi_term *ut, size_t i, const char *s);
 void unibi_set_ext_num_name(unibi_term *ut, size_t i, const char *s);
 void unibi_set_ext_str_name(unibi_term *ut, size_t i, const char *s);</code></pre><h2>DESCRIPTION</h2>
<p>Get/set the names of extended boolean, numeric, and string capabilities. <i>i</i> is the index of the extended capability to act on; it must be less than unibi_count_ext_bool(ut), unibi_count_ext_num(ut), or unibi_count_ext_str(ut), respectively.</p>
<p>Note that &quot;unibi_set_ext_bool_name&quot;, &quot;unibi_set_ext_num_name&quot;, and &quot;unibi_set_ext_str_name&quot; simply store the pointer they are given; they will not free <i>s</i> or make a copy of the string.</p> <h2>SEE ALSO</h2>
<p><b>unibilium.h</b>(3)</p>
