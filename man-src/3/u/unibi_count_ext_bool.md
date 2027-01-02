---
title: "unibi_count_ext_bool(3)"
name: "unibi_count_ext_bool"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unibi_count_ext_bool/"
description: "unibi_count_ext_bool, unibi_count_ext_num, unibi_count_ext_str – count extended terminal capabilities"
---

<p>unibi_count_ext_bool, unibi_count_ext_num, unibi_count_ext_str – count extended terminal capabilities</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;unibilium.h&gt;
 size_t unibi_count_ext_bool(const unibi_term *ut);
 size_t unibi_count_ext_num(const unibi_term *ut);
 size_t unibi_count_ext_str(const unibi_term *ut);</code></pre><h2>DESCRIPTION</h2>
<p>These functions count the number of extended (i.e. user specified) capabilities of the respective type in <i>ut</i>.</p> <h2>RETURN VALUE</h2>
<p>The number of extended capabilities.</p> <h2>SEE ALSO</h2>
<p><b>unibilium.h</b>(3)</p>
