---
title: "unibi_set_bool(3)"
name: "unibi_set_bool"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unibi_set_bool/"
description: "unibi_get_bool, unibi_set_bool, unibi_get_num, unibi_set_num, unibi_get_str, unibi_set_str – access the capabilities of a terminal object"
---

<p>unibi_get_bool, unibi_set_bool, unibi_get_num, unibi_set_num, unibi_get_str, unibi_set_str – access the capabilities of a terminal object</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;unibilium.h&gt;
 
 int unibi_get_bool(const unibi_term *ut, enum unibi_boolean b);
 void unibi_set_bool(unibi_term *ut, enum unibi_boolean b, int x);
 
 int unibi_get_num(const unibi_term *ut, enum unibi_numeric n);
 void unibi_set_num(unibi_term *ut, enum unibi_numeric n, int x);
 
 const char *unibi_get_str(const unibi_term *ut, enum unibi_string s);
 void unibi_set_str(unibi_term *ut, enum unibi_string s, const char *x);</code></pre><h2>DESCRIPTION</h2>
<p>Get/set boolean, numeric, and string capabilities. Absent numeric capabilities are represented as -1, absent string capabilities as &quot;NULL&quot;.</p>
<p>Note that &quot;unibi_set_str&quot; simply stores the pointer it is given; it will not free <i>x</i> or make a copy of the string.</p> <h2>SEE ALSO</h2>
<p><b>unibilium.h</b>(3)</p>
