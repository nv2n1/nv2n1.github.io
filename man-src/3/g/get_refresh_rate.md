---
title: "get_refresh_rate(3)"
name: "get_refresh_rate"
section: "3"
letter: "g"
url: "/docs/linux/man/3-get_refresh_rate/"
description: "get_refresh_rate – Returns the current refresh rate. Allegro game programming library."
---

<p>get_refresh_rate – Returns the current refresh rate. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int get_refresh_rate(void);</code></pre><h2>DESCRIPTION</h2>
<p>Returns the current refresh rate, if known (not all drivers are able to report this information). Returns zero if the actual rate is unknown.</p>
 <h2>SEE ALSO</h2>
<p><b>request_refresh_rate</b>(3alleg4)</p>
