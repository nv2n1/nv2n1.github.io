---
title: "pskc_get_key_data_timeinterval(3)"
name: "pskc_get_key_data_timeinterval"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pskc_get_key_data_timeinterval/"
description: "pskc_get_key_data_timeinterval – API function"
---

<p>pskc_get_key_data_timeinterval – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pskc.h&gt;
uint32_t pskc_get_key_data_timeinterval(pskc_key_t * key, int * present);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>pskc_key_t * key</dt> 
<dd>a <b>pskc_key_t</b> handle, from <b>pskc_get_keypackage()</b>.</dd> 
<dt>int * present</dt> 
<dd>output variable indicating whether data was provided or not.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Get the PSKC KeyPackage Key Data TimeInterval value. This element carries the time interval value for time-based OTP algorithms in seconds (a typical value for this would be 30, indicating a time interval of 30 seconds).</p>
<p>If <i>present</i> is non-NULL, it will be 0 if the field is not present or 1 if it was present.</p> <h2>RETURNS</h2>
<p>an integer holding the content.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;oath-toolkit-help@nongnu.org&gt;. libpskc home page: https://oath-toolkit.codeberg.page/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009-2026 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>
