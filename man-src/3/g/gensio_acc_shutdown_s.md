---
title: "gensio_acc_shutdown_s(3)"
name: "gensio_acc_shutdown_s"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gensio_acc_shutdown_s/"
description: "gensio_acc_shutdown, gensio_acc_shutdown_s, gensio_acc_disable, gensio_acc_free – Stop/free a gensio accepter that is started up"
---

<p>gensio_acc_shutdown, gensio_acc_shutdown_s, gensio_acc_disable, gensio_acc_free – Stop/free a gensio accepter that is started up</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gensio/gensio.h&gt;</code></pre><dl> 
<dt><b>typedef void (*gensio_acc_done)(struct gensio_accepter *acc,</b></dt> 
<dd>void *cb_data);</dd> 
<dt><b>int gensio_acc_shutdown(struct gensio_accepter *accepter,</b></dt> 
<dd>gensio_acc_done shutdown_done, <br/> void *shutdown_data);</dd> 
<dt><b>int gensio_acc_shutdown_s(struct gensio_accepter *accepter);</b></dt> 
 
<dt><b>void gensio_acc_disable(struct gensio_accepter *accepter);</b></dt> 
 
<dt><b>void gensio_acc_free(struct gensio_accepter *accepter);</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>gensio_acc_shutdown</b> Closes all sockets and disables everything in the gensio accepter. shutdown_done() will be called if successful after the shutdown is complete, if it is not NULL. Returns a GE_INUSE if the accepter is already shut down, zero otherwise.</p>
<p><b>gensio_acc_shutdown_s</b> shuts down the gensio and wait for the shutdown to finish. See the notes in gensio_close_s(3) for warning on using this.</p>
<p><b>gensio_acc_disable</b> is like gensio_disable(3), but for accepters. See gensio_disable(3) for details.</p>
<p><b>gensio_acc_free</b> frees the network accepter. If the network accepter is started up, this shuts it down first and shutdown_done() is NOT called.</p> <h2>RETURN VALUES</h2>
<p>Zero is returned on success, or a gensio error on failure.</p> <h2>SEE ALSO</h2>
<p>gensio_err(3), gensio(5)</p>
