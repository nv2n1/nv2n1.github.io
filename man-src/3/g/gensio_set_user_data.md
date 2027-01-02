---
title: "gensio_set_user_data(3)"
name: "gensio_set_user_data"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gensio_set_user_data/"
description: "gensio_set_callback, gensio_get_user_data, gensio_set_user_data – Set the event callback and user data for a gensio"
---

<p>gensio_set_callback, gensio_get_user_data, gensio_set_user_data – Set the event callback and user data for a gensio</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gensio/gensio.h&gt;</code></pre><dl> 
<dt><b>void gensio_set_callback(struct gensio *io,</b></dt> 
<dd><b>gensio_event cb, void *user_data)</b></dd> 
<dt><b>void gensio_set_user_data(struct gensio *io, void *user_data);</b></dt> 
 
<dt><b>void *gensio_get_user_data(struct gensio *io)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>gensio_set_callback</b> sets the event handler and data for the gensio. This must be done in the <b>GENSIO_ACC_EVENT_NEW_CONNECTION</b> event from a <b>gensio_accepter</b> before any other operation is done on the gensio. The only exception is that <b>gensio_close</b> may be called with callbacks not set. This function may be called again if the gensio cannot generate any callbacks, generally after it has been closed. Otherwise race conditions may occur.</p>
<p><b>gensio_set_user_data</b> Just sets the user_data field in the gensio. If this is called when the gensio is running, race conditions may occur.</p>
<p><b>gensio_get_user_data</b> Return the user data passed in with the gensio was created or set by one of the above two functions.</p> <h2>SEE ALSO</h2>
<p>gensio(5), gensio_event(3), gensio_accepter_event(3)</p>
