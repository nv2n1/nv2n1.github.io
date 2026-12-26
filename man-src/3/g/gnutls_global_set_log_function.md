---

title: "gnutls_global_set_log_function(3)"
name: "gnutls_global_set_log_function"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_global_set_log_function/"
description: "gnutls_global_set_log_function – API function"
---

<p>gnutls_global_set_log_function – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
void gnutls_global_set_log_function(gnutls_log_func log_func);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_log_func log_func</dt> 
<dd>it's a log function</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This is the function where you set the logging function gnutls is going to use. This function only accepts a character array. Normally you may not use this function since it is only used for debugging purposes.</p>
<p> <br/> <i>gnutls_log_func</i> is of the form, void (*gnutls_log_func)( int level, const char*);</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
