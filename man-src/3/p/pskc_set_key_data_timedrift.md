---
title: "pskc_set_key_data_timedrift(3)"
name: "pskc_set_key_data_timedrift"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pskc_set_key_data_timedrift/"
description: "pskc_set_key_data_timedrift – API function"
---

<p>pskc_set_key_data_timedrift – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pskc.h&gt;
void pskc_set_key_data_timedrift(pskc_key_t * key, uint32_t timedrift);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>pskc_key_t * key</dt> 
<dd>a <b>pskc_key_t</b> handle, from <b>pskc_get_keypackage()</b>.</dd> 
<dt>uint32_t timedrift</dt> 
<dd>the time drift value to set.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Set the PSKC KeyPackage Key Data TimeDrift value. This element contains the device clock drift value for time-based OTP algorithms. The integer value (positive or negative drift) that indicates the number of time intervals that a validation server has established the device clock drifted after the last successful authentication. So, for example, if the last successful authentication established a device time value of 8 intervals from a specific start date but the validation server determines the time value at 9 intervals, the server SHOULD record the drift as -1.</p> <h2>SINCE</h2>
<p>2.2.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;oath-toolkit-help@nongnu.org&gt;. libpskc home page: https://oath-toolkit.codeberg.page/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009-2026 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>
