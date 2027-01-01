---
title: "minput_destroy_ic(3)"
name: "minput_destroy_ic"
section: "3"
letter: "m"
url: "/docs/linux/man/3-minput_destroy_ic/"
description: "minput_destroy_ic –"
---

<p>minput_destroy_ic –</p>

 <h2>SYNOPSIS</h2>
<pre><code>void minput_destroy_ic (MInputContext * ic)</code></pre><h2>DESCRIPTION</h2>
<p>Destroy an input context. The <b>minput_destroy_ic()</b> function destroys the input context <b>ic</b>, which must have been created by <b>minput_create_ic()</b>. It calls callback functions corresponding to <b>Minput_preedit_done</b>, <b>Minput_status_done</b>, and <b>Minput_candidates_done</b> in this order.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
