---
title: "pskc_pinusagemode2str(3)"
name: "pskc_pinusagemode2str"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pskc_pinusagemode2str/"
description: "pskc_pinusagemode2str – API function"
---

<p>pskc_pinusagemode2str – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pskc.h&gt;
const char * pskc_pinusagemode2str(pskc_pinusagemode pinusagemode);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>pskc_pinusagemode pinusagemode</dt> 
<dd>an <b>pskc_pinusagemode</b> enumeration type</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Convert <b>pskc_pinusagemode</b> to a string. For example, pskc_pinusagemode2str(<b>PSKC_PINUSAGEMODE_LOCAL</b>) will return &quot;Local&quot;. The returned string must not be deallocated.</p> <h2>RETURNS</h2>
<p>String corresponding to <b>pskc_pinusagemode</b>.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;oath-toolkit-help@nongnu.org&gt;. libpskc home page: https://oath-toolkit.codeberg.page/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009-2026 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>
