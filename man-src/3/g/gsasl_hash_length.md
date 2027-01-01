---
title: "gsasl_hash_length(3)"
name: "gsasl_hash_length"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gsasl_hash_length/"
description: "gsasl_hash_length – API function"
---

<p>gsasl_hash_length – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gsasl.h&gt;
size_t gsasl_hash_length(Gsasl_hash hash);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Gsasl_hash hash</dt> 
<dd>a <b>Gsasl_hash</b> element, e.g., <b>GSASL_HASH_SHA256</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Return the digest output size for hash function <i>hash</i> . For example, gsasl_hash_length(GSASL_HASH_SHA256) returns GSASL_HASH_SHA256_SIZE which is 32.</p> <h2>RETURNS</h2>
<p>size of supplied <b>Gsasl_hash</b> element.</p> <h2>SINCE</h2>
<p>1.10</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-gsasl@gnu.org&gt;. <br/> General guidelines for reporting bugs: https://www.gnu.org/gethelp/ <br/> GNU SASL home page: https://www.gnu.org/software/gsasl/</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2026 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gsasl</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>gsasl</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gsasl</b></dd>
</dl>
<p>should give you access to the complete manual. As an alternative you may obtain the manual from:</p>
<dl> 
 
<dd><b>https://www.gnu.org/software/libidn/gsasl/manual/</b></dd>
</dl>
