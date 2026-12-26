---

title: "gnutls_global_set_time_function(3)"
name: "gnutls_global_set_time_function"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_global_set_time_function/"
description: "gnutls_global_set_time_function – API function"
---

<p>gnutls_global_set_time_function – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
void gnutls_global_set_time_function(gnutls_time_func time_func);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_time_func time_func</dt> 
<dd>it's the system time function, a <b>gnutls_time_func()</b> callback.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This is the function where you can override the default system time function. The application provided function should behave the same as the standard function.</p> <h2>SINCE</h2>
<p>2.12.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
