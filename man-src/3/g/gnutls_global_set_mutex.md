---

title: "gnutls_global_set_mutex(3)"
name: "gnutls_global_set_mutex"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_global_set_mutex/"
description: "gnutls_global_set_mutex – API function"
---

<p>gnutls_global_set_mutex – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
void gnutls_global_set_mutex(mutex_init_func init, mutex_deinit_func deinit, mutex_lock_func lock, mutex_unlock_func unlock);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>mutex_init_func init</dt> 
<dd>mutex initialization function</dd> 
<dt>mutex_deinit_func deinit</dt> 
<dd>mutex deinitialization function</dd> 
<dt>mutex_lock_func lock</dt> 
<dd>mutex locking function</dd> 
<dt>mutex_unlock_func unlock</dt> 
<dd>mutex unlocking function</dd>
</dl> <h2>DESCRIPTION</h2>
<p>With this function you are allowed to override the default mutex locks used in some parts of gnutls and dependent libraries. This function should be used if you have complete control of your program and libraries. Do not call this function from a library, or preferably from any application unless really needed to. GnuTLS will use the appropriate locks for the running system.</p>
<p>This function must be called prior to any other GnuTLS function; otherwise the behavior is undefined.</p> <h2>DEPRECATED</h2>
<p>This function is discouraged on GnuTLS 3.7.3 or later.</p> <h2>SINCE</h2>
<p>2.12.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
