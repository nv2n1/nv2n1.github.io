---
title: "genders_handle_create(3)"
name: "genders_handle_create"
section: "3"
letter: "g"
url: "/docs/linux/man/3-genders_handle_create/"
description: "genders_handle_create – create a genders handle"
---

<p>genders_handle_create – create a genders handle</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;genders.h&gt;
genders_t genders_handle_create(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>genders_handle_create()</b> creates a genders handle for use with the genders C API. A genders handle is of type genders_t, which is defined in genders.h. The genders handle must be passed to most of the genders C API functions.</p> <h2>RETURN VALUES</h2>
<p>On success, a genders handle (datatype genders_t) will be returned. On error, NULL is returned.</p> <h2>FILES</h2>
<p>/usr/include/genders.h</p> <h2>SEE ALSO</h2>
<p>genders_handle_destroy(3), genders_load_data(3)</p>
