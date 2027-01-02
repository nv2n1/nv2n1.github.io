---
title: "unibi_str_from_var(3)"
name: "unibi_str_from_var"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unibi_str_from_var/"
description: "unibi_num_from_var, unibi_str_from_var, unibi_var_from_num, unibi_var_from_str – create and inspect unibi_var_t values"
---

<p>unibi_num_from_var, unibi_str_from_var, unibi_var_from_num, unibi_var_from_str – create and inspect unibi_var_t values</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;unibilium.h&gt;
 int         unibi_num_from_var(unibi_var_t v);
 const char *unibi_str_from_var(unibi_var_t v);
 unibi_var_t unibi_var_from_num(int i);
 unibi_var_t unibi_var_from_str(char *s);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;unibi_var_from_num&quot; and &quot;unibi_var_from_str&quot; wrap the given int or string in a &quot;unibi_var_t&quot; object for use in <b>unibi_format</b>(3) and <b>unibi_run</b>(3).</p>
<p>unibi_num_from_var(v) returns the number stored in <i>v</i>, which must have been constructed by &quot;unibi_var_from_num&quot;. unibi_str_from_var(v) returns the string stored in <i>v</i>, which must have been constructed by &quot;unibi_var_from_str&quot;.</p>
<p>It is an error to pass a wrapped string to &quot;unibi_num_from_var&quot; or a wrapped number to &quot;unibi_str_from_var&quot;.</p> <h2>SEE ALSO</h2>
<p><b>unibi_format</b>(3), <b>unibi_run</b>(3), <b>unibilium.h</b>(3)</p>
