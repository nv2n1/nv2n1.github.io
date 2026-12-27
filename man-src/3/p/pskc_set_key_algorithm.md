---
title: "pskc_set_key_algorithm(3)"
name: "pskc_set_key_algorithm"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pskc_set_key_algorithm/"
description: "pskc_set_key_algorithm – API function"
---

<p>pskc_set_key_algorithm – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pskc.h&gt;
void pskc_set_key_algorithm(pskc_key_t * key, const char * keyalg);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>pskc_key_t * key</dt> 
<dd>a <b>pskc_key_t</b> handle, from <b>pskc_get_keypackage()</b>.</dd> 
<dt>const char * keyalg</dt> 
<dd>the key algorithm string to set.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Set the PSKC KeyPackage Key Algorithm attribute value. This may be an URN, for example &quot;urn:ietf:params:xml:ns:keyprov:pskc:hotp&quot;.</p>
<p>The pointer is stored in <i>container</i>, not a copy of the data, so you must not deallocate the data before another call to this function or the last call to any function using <i>container</i>.</p> <h2>SINCE</h2>
<p>2.2.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;oath-toolkit-help@nongnu.org&gt;. libpskc home page: https://oath-toolkit.codeberg.page/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009-2026 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>
