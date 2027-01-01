---
title: "usa_dst(3)"
name: "usa_dst"
section: "3"
letter: "u"
url: "/docs/linux/man/3-usa_dst/"
description: "usa_dst – <util/usa_dst.h>: Daylight Saving function for the USA."
---

<p>usa_dst – &lt;util/usa_dst.h&gt;: Daylight Saving function for the USA.</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>int usa_dst (const time_t *timer, int32_t *z)</code></pre><h2>Detailed Description</h2>
<pre>#include &lt;util/usa_dst.h&gt; 
</pre>
<p> <br/> Daylight Saving function for the USA.</p> <h2>Function Documentation</h2> <h3>int usa_dst (const <b>time_t</b> * timer, <b>int32_t</b> * z)</h3>
<p>To utilize this function, call</p>

<pre>set_dst(usa_dst); 
</pre>
<p>Given the time stamp and time zone parameters provided, the Daylight Saving function must return a value appropriate for the tm structures' tm_isdst element. That is:</p>

<ul> <li>0 : If Daylight Saving is not in effect.</li> <li>-1 : If it cannot be determined if Daylight Saving is in effect.</li> <li>A positive integer : Represents the number of seconds a clock is advanced for Daylight Saving. This will typically be ONE_HOUR.</li>
</ul>
<p>Daylight Saving 'rules' are subject to frequent change. For production applications it is recommended to write your own DST function, which uses 'rules' obtained from, and modifiable by, the end user (perhaps stored in EEPROM).</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for AVR-LibC from the source code.</p>
