---
title: "gensio_alloc_channel(3)"
name: "gensio_alloc_channel"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gensio_alloc_channel/"
description: "gensio_alloc_channel – Create a new channel on a channel-capable gensio"
---

<p>gensio_alloc_channel – Create a new channel on a channel-capable gensio</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gensio/gensio.h&gt;</code></pre><dl> 
<dt><b>int gensio_alloc_channel(struct gensio *io, const char * const args[],</b></dt> 
<dd><b>gensio_event cb, void *user_data,</b> <br/> <b>struct gensio **new_io);</b></dd>
</dl><h2>DESCRIPTION</h2>
<p><b>gensio_alloc_channel</b> creates a new channel on a channel-capable gensio. The exact meaning of channel, and the meaning of <i>args</i> depends on the particular gensio, see the the particular gensio class in gensio(5). The new gensio created will be closed and you must call <b>gensio_open</b> on it to start it up.</p> <h2>RETURN VALUES</h2>
<p>Zero is returned on success, or a gensio error on failure.</p> <h2>SEE ALSO</h2>
<p>gensio_err(3), gensio(5), gensio_os_funcs(3), gensio_event(3), gensio_open(3)</p>
