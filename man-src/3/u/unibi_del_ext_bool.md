---
title: "unibi_del_ext_bool(3)"
name: "unibi_del_ext_bool"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unibi_del_ext_bool/"
description: "unibi_del_ext_bool, unibi_del_ext_num, unibi_del_ext_str – remove extended capabilities from a terminal object"
---

<p>unibi_del_ext_bool, unibi_del_ext_num, unibi_del_ext_str – remove extended capabilities from a terminal object</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;unibilium.h&gt;
 void unibi_del_ext_bool(unibi_term *ut, size_t i);
 void unibi_del_ext_num(unibi_term *ut, size_t i);
 void unibi_del_ext_str(unibi_term *ut, size_t i);</code></pre><h2>DESCRIPTION</h2>
<p>Remove an extended boolean, numeric, or string capability. <i>i</i> is the index of the extended capability to act on; it must be less than unibi_count_ext_bool(ut), unibi_count_ext_num(ut), or unibi_count_ext_str(ut), respectively.</p> <h2>SEE ALSO</h2>
<p><b>unibilium.h</b>(3), <b>unibi_add_ext_bool</b>(3), <b>unibi_add_ext_num</b>(3), <b>unibi_add_ext_str</b>(3)</p>
