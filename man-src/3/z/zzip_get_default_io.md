---
title: "zzip_get_default_io(3)"
name: "zzip_get_default_io"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zzip_get_default_io/"
description: "zzip_init_io, zzip_get_default_io – init plugin struct."
---

<p>zzip_init_io, zzip_get_default_io – init plugin struct.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zzip/lib.h&gt;
int
zzip_init_io(zzip_plugin_io_handlers_t io, int flags)
zzip_plugin_io_t
zzip_get_default_io(void)</code></pre><h2>DESCRIPTION</h2><p> The <i>zzip_init_io</i> function initializes the users handler struct to default values being the posix io functions in default configured environments.</p>
<p> <br/> Note that the target io_handlers_t structure should be static or atleast it should be kept during the lifetime of zzip operations.</p>
<p> <br/> The <i>zzip_get_default_io</i> function returns a zzip_plugin_io_t handle to static defaults wrapping the posix io file functions for actual file access. The returned structure is shared by all threads in the system.</p>

 <h2>AUTHOR</h2><p> 	Guido Draheim &lt;guidod@gmx.de&gt; Mike Nordell &lt;tamlin-@-algonet-se&gt;</p>

 <h2>COPYRIGHT</h2><p> Copyright (c) Guido Draheim, use under copyleft (LGPL,MPL)</p>
