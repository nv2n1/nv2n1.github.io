---
title: "unibi_get_name(3)"
name: "unibi_get_name"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unibi_get_name/"
description: "unibi_get_name, unibi_set_name – access the name of a terminal object"
---

<p>unibi_get_name, unibi_set_name – access the name of a terminal object</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;unibilium.h&gt;
 
 const char *unibi_get_name(const unibi_term *ut);
 void unibi_set_name(unibi_term *ut, const char *s);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;unibi_get_name&quot; gets the name from <i>ut</i>; &quot;unibi_set_name&quot; sets the name to <i>s</i>.</p>
<p>Note that &quot;unibi_set_name&quot; simply stores the pointer it is given; it will not free <i>s</i> or make a copy of the string.</p> <h2>RETURN VALUE</h2>
<p>&quot;unibi_get_name&quot; returns a pointer to the name of the terminal; this either comes from a terminfo entry (the part after the last '|' in the name section) or was set by &quot;unibi_set_name&quot;.</p> <h2>SEE ALSO</h2>
<p><b>unibilium.h</b>(3), <b>unibi_get_aliases</b>(3), <b>unibi_set_aliases</b>(3)</p>
