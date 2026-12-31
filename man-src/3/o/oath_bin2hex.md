---
title: "oath_bin2hex(3)"
name: "oath_bin2hex"
section: "3"
letter: "o"
url: "/docs/linux/man/3-oath_bin2hex/"
description: "oath_bin2hex – API function"
---

<p>oath_bin2hex – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;oath.h&gt;
void oath_bin2hex(const char * binstr, size_t binlen, char * hexstr);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * binstr</dt> 
<dd>input binary data</dd> 
<dt>size_t binlen</dt> 
<dd>length of input binary data <i>binstr</i></dd> 
<dt>char * hexstr</dt> 
<dd>output string with hex data, must have room for 2*<i>binlen</i>+1.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Convert binary data to NUL-terminated string with hex data. The output <i>hexstr</i> is allocated by the caller and must have room for at least 2*<i>binlen</i>+1, to make room for the encoded data and the terminating NUL byte.</p> <h2>SINCE</h2>
<p>1.12.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;oath-toolkit-help@nongnu.org&gt;. liboath home page: https://oath-toolkit.codeberg.page/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009-2026 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>
