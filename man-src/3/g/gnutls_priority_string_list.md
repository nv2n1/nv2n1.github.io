---
title: "gnutls_priority_string_list(3)"
name: "gnutls_priority_string_list"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_priority_string_list/"
description: "gnutls_priority_string_list – API function"
---

<p>gnutls_priority_string_list – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
const char * gnutls_priority_string_list(unsigned iter, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>unsigned iter</dt> 
<dd>an integer counter starting from zero</dd> 
<dt>unsigned int flags</dt> 
<dd>one of <b>GNUTLS_PRIORITY_LIST_INIT_KEYWORDS</b>, <b>GNUTLS_PRIORITY_LIST_SPECIAL</b></dd>
</dl> <h2>DESCRIPTION</h2>
<p>Can be used to iterate all available priority strings. Due to internal implementation details, there are cases where this function can return the empty string. In that case that string should be ignored. When no strings are available it returns <b>NULL</b>.</p> <h2>RETURNS</h2>
<p>a priority string</p> <h2>SINCE</h2>
<p>3.4.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
