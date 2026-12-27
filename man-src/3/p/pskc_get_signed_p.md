---
title: "pskc_get_signed_p(3)"
name: "pskc_get_signed_p"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pskc_get_signed_p/"
description: "pskc_get_signed_p – API function"
---

<p>pskc_get_signed_p – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pskc.h&gt;
int pskc_get_signed_p(pskc_t * container);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>pskc_t * container</dt> 
<dd>a <b>pskc_t</b> handle, from <b>pskc_init()</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Check whether the container is signed or not (note that it does not validate the signature, merely checks whether there is one).</p> <h2>RETURNS</h2>
<p>a non-0 value if the container contains a Signature element, 0 if there is no Signature element.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;oath-toolkit-help@nongnu.org&gt;. libpskc home page: https://oath-toolkit.codeberg.page/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009-2026 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>
