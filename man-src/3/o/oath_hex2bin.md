---
title: "oath_hex2bin(3)"
name: "oath_hex2bin"
section: "3"
letter: "o"
url: "/docs/linux/man/3-oath_hex2bin/"
description: "oath_hex2bin – API function"
---

<p>oath_hex2bin – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;oath.h&gt;
int oath_hex2bin(const char * hexstr, char * binstr, size_t * binlen);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * hexstr</dt> 
<dd>input string with hex data</dd> 
<dt>char * binstr</dt> 
<dd>output string that holds binary data, or NULL</dd> 
<dt>size_t * binlen</dt> 
<dd>output variable holding needed length of <i>binstr</i></dd>
</dl> <h2>DESCRIPTION</h2>
<p>Convert string with hex data to binary data.</p>
<p>Non-hexadecimal data are not ignored but instead will lead to an <b>OATH_INVALID_HEX</b> error.</p>
<p>If <i>binstr</i> is NULL, then <i>binlen</i> will be populated with the necessary length. If the <i>binstr</i> buffer is too small, <b>OATH_TOO_SMALL_BUFFER</b> is returned and <i>binlen</i> will contain the necessary length.</p> <h2>RETURNS</h2>
<p>On success, <b>OATH_OK</b> (zero) is returned, otherwise an error code is returned.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;oath-toolkit-help@nongnu.org&gt;. liboath home page: https://oath-toolkit.codeberg.page/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009-2026 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>
