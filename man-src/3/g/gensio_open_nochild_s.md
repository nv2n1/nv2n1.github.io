---
title: "gensio_open_nochild_s(3)"
name: "gensio_open_nochild_s"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gensio_open_nochild_s/"
description: "gensio_open, gensio_open_s, gensio_open_nochild, gensio_open_nochild_s – Start a connecting gensio"
---

<p>gensio_open, gensio_open_s, gensio_open_nochild, gensio_open_nochild_s – Start a connecting gensio</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gensio/gensio.h&gt;</code></pre><dl> 
<dt><b>typedef void (*gensio_done_err)(struct gensio *io, int err,</b></dt> 
<dd><b>void *open_data);</b></dd> 
<dt><b>int gensio_open(struct gensio *io, gensio_done_err open_done,</b></dt> 
<dd><b>void *open_data);</b></dd> 
<dt><b>int gensio_open_s(struct gensio *io);</b></dt> 
 
<dt><b>int gensio_open_nochild(struct gensio *io, gensio_done_err open_done,</b></dt> 
<dd><b>void *open_data);</b></dd> 
<dt>int gensio_open_nochild_s(struct gensio *io);</dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>gensio_open</b> starts the gensio. gensios received from an accepter are open upon receipt, but connecting gensios are started closed and need to be opened before use. If no error is returned, the <i>open_done</i> callback will be called, if there is no error in the callback <i>err</i> value the gensio will be open. This will open all children, too.</p>
<p>Note that the <b>open_done</b> callback will always be called even if you close the gensio before the <b>open_done</b> callback happens or if an error occurs. This is guaranteed.</p>
<p><b>gensio_open_s</b> is like <b>gensio_open, but waits for the open to complete. Normal gensio</b> processing will happen while waiting. Note that you must be careful to not call this from a callback, you should only call this from a non-callback thread or a runner (see gensio_os_funcs(3) for details on runners).</p>
<p><b>gensio_open_nochild</b> is like <b>gensio_open,</b> but assumes any child gensios are already open and just opens this gensio. This can be useful if you have a gensio that is already opened (like you received it from an accepter) and you want to stack another gensio on top of it. Only filter gensios will support this.</p>
<p><b>gensio_open_nochild_s</b> is like <b>gensio_open_nochild,</b> but waits for the open to complete. See the notes on <b>gensio_open_s</b> above for warnings.</p> <h2>RETURN VALUES</h2>
<p>Zero is returned on success, or a gensio error on failure.</p> <h2>SEE ALSO</h2>
<p>gensio_err(3), gensio(5), gensio_os_funcs(3)</p>
