---
title: "pskc_str2pinusagemode(3)"
name: "pskc_str2pinusagemode"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pskc_str2pinusagemode/"
description: "pskc_str2pinusagemode – API function"
---

<p>pskc_str2pinusagemode – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pskc.h&gt;
pskc_pinusagemode pskc_str2pinusagemode(const char * pinusagemode);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * pinusagemode</dt> 
<dd>an string describing a key usage.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Convert a string to a <b>pskc_pinusagemode</b> type. For example, pskc_str2pinusagemode(&quot;Local&quot;) will return <b>PSKC_PINUSAGEMODE_LOCAL</b>.</p> <h2>RETURNS</h2>
<p>The corresponding <b>pskc_pinusagemode</b> value.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;oath-toolkit-help@nongnu.org&gt;. libpskc home page: https://oath-toolkit.codeberg.page/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009-2026 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>
