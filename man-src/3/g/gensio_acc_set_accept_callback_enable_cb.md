---
title: "gensio_acc_set_accept_callback_enable_cb(3)"
name: "gensio_acc_set_accept_callback_enable_cb"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gensio_acc_set_accept_callback_enable_cb/"
description: "gensio_acc_set_accept_callback_enable, gensio_acc_set_accept_callback_enable_cb, gensio_acc_set_accept_callback_enable_s – Enable or disable the accept ready callback"
---

<p>gensio_acc_set_accept_callback_enable, gensio_acc_set_accept_callback_enable_cb, gensio_acc_set_accept_callback_enable_s – Enable or disable the accept ready callback</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gensio/gensio.h&gt;</code></pre><dl> 
<dt><b>void gensio_acc_set_accept_callback_enable(</b></dt> 
<dd><b>struct gensio_accepter *accepter,</b> <br/> <b>bool enabled);</b></dd> 
<dt><b>int gensio_acc_set_accept_callback_enable_cb(</b></dt> 
<dd><b>struct gensio_accepter *accepter,</b> <br/> bool enabled, <br/> gensio_acc_done done, <br/> void *done_data);</dd> 
<dt><b>int gensio_acc_set_accept_callback_enable_s(</b></dt> 
<dd><b>struct gensio_accepter *accepter,</b> <br/> bool enabled);</dd>
</dl><h2>DESCRIPTION</h2>
<p>These functions enable/disable the accept callback when connections come in.</p>
<p><b>gensio_acc_set_accept_callback_enable</b> will do an asynchronous disable. Note that this can race with pending and running callbacks, you must be prepared to handle these races.</p>
<p><b>gensio_acc_set_accept_callback_enable_cb</b> is like the above, but do a callback when the enable is complete. Really only useful for disable, when the done callback is called then no more accepts will be called and all callbacks are done. Note that if you call this, you cannot do another enable/disable until done is called.</p>
<p><b>gensio_acc_set_accept_callback_enable_s</b> Like above, but a synchronous call. See the notes on gensio_open_s() for the dangers of using this function.</p> <h2>RETURN VALUES</h2>
<p>Zero is returned on success, or a gensio error on failure.</p> <h2>SEE ALSO</h2>
<p>gensio_err(3), gensio(5), gensio_open_s(3)</p>
