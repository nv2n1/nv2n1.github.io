---
title: "unibi_get_aliases(3)"
name: "unibi_get_aliases"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unibi_get_aliases/"
description: "unibi_get_aliases, unibi_set_aliases – access the aliases of a terminal object"
---

<p>unibi_get_aliases, unibi_set_aliases – access the aliases of a terminal object</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;unibilium.h&gt;
 
 const char **unibi_get_aliases(const unibi_term *ut);
 void unibi_set_aliases(unibi_term *ut, const char **v);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;unibi_get_aliases&quot; returns the list of aliases from <i>ut</i>; &quot;unibi_set_aliases&quot; sets it to <i>v</i>. The format of this list is like &quot;argv&quot;: a null-terminated vector of strings.</p>
<p>The contents of this list come from the ('|'-separated) name section in terminfo entries. It's supposed to be a list of lowercase words or abbreviations that refer to this terminal, the first one being the most common name. The last part of the name section can be more verbose and is not stored in the aliases list; it can be accessed with &quot;unibi_get_name&quot;.</p>
<p>Note that &quot;unibi_set_aliases&quot; simply stores the pointer it is given; it will not free <i>v</i> or make a copy of it (or any of the strings it points to).</p> <h2>RETURN VALUE</h2>
<p>&quot;unibi_get_aliases&quot; returns a pointer to a null-terminated vector of strings.</p> <h2>SEE ALSO</h2>
<p><b>unibilium.h</b>(3), <b>unibi_get_name</b>(3), <b>unibi_set_name</b>(3)</p>
