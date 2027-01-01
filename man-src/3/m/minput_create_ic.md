---
title: "minput_create_ic(3)"
name: "minput_create_ic"
section: "3"
letter: "m"
url: "/docs/linux/man/3-minput_create_ic/"
description: "minput_create_ic –"
---

<p>minput_create_ic –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MInputContext* minput_create_ic (MInputMethod * im, void * arg)</code></pre><h2>DESCRIPTION</h2>
<p>Create an input context. The <b>minput_create_ic()</b> function creates an input context object associated with input method <b>im</b>, and calls callback functions corresponding to <b>Minput_preedit_start</b>, <b>Minput_status_start</b>, and <b>Minput_status_draw</b> in this order.</p> <h2>RETURN VALUE</h2>
<p>If an input context is successfully created, <b>minput_create_ic()</b> returns a pointer to it. Otherwise it returns NULL.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
