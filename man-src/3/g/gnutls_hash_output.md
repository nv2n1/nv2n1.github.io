---

title: "gnutls_hash_output(3)"
name: "gnutls_hash_output"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_hash_output/"
description: "gnutls_hash_output – API function"
---

<p>gnutls_hash_output – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/crypto.h&gt;
void gnutls_hash_output(gnutls_hash_hd_t handle, void * digest);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_hash_hd_t handle</dt> 
<dd>is a <b>gnutls_hash_hd_t</b> type</dd> 
<dt>void * digest</dt> 
<dd>is the output value of the hash</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will output the current hash value and reset the state of the hash. If <i>digest</i> is <b>NULL</b>, it only resets the state of the hash.</p> <h2>SINCE</h2>
<p>2.10.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
