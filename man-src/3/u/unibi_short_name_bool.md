---
title: "unibi_short_name_bool(3)"
name: "unibi_short_name_bool"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unibi_short_name_bool/"
description: "unibi_name_bool, unibi_name_num, unibi_name_str, unibi_short_name_bool, unibit_short_name_num, unibi_short_name_str – translate capability enums to names"
---

<p>unibi_name_bool, unibi_name_num, unibi_name_str, unibi_short_name_bool, unibit_short_name_num, unibi_short_name_str – translate capability enums to names</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;unibilium.h&gt;
 
 const char *unibi_name_bool(enum unibi_boolean b);
 const char *unibi_name_num(enum unibi_numeric n);
 const char *unibi_name_str(enum unibi_string s);
 
 const char *unibi_short_name_bool(enum unibi_boolean b);
 const char *unibi_short_name_num(enum unibi_numeric n);
 const char *unibi_short_name_str(enum unibi_string s);</code></pre><h2>DESCRIPTION</h2>
<p>These functions return the names of capabilities as strings. By default long names (&quot;variable names&quot;) are returned; the &quot;unibi_short_name_*&quot; variants use the shorter &quot;capnames&quot;.</p> <h2>EXAMPLE</h2>
<pre> #include &lt;stdio.h&gt;
 #include &lt;unibilium.h&gt;
 
 int main(void) {
   printf(&quot;%s - %s\n&quot;, unibi_name_bool(unibi_has_status_line), unibi_short_name_bool(unibi_has_status_line));
   /* Output:
      has_status_line - hs
   */
 }
</pre> <h2>SEE ALSO</h2>
<p><b>unibilium.h</b>(3)</p>
