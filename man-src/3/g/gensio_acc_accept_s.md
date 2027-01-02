---
title: "gensio_acc_accept_s(3)"
name: "gensio_acc_accept_s"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gensio_acc_accept_s/"
description: "gensio_acc_set_sync, gensio_acc_accept_s, gensio_acc_accept_s_intr – Synchronous I/O operations on a gensio accepter"
---

<p>gensio_acc_set_sync, gensio_acc_accept_s, gensio_acc_accept_s_intr – Synchronous I/O operations on a gensio accepter</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gensio/gensio.h&gt;</code></pre><dl> 
<dt><b>int gensio_acc_set_sync(struct gensio_accepter *acc);</b></dt> 
 
<dt><b>int gensio_acc_accept_s(struct gensio_accepter *acc,</b></dt> 
<dd><b>struct gensio_time *timeout,</b> <br/> <b>struct gensio **new_io);</b></dd> 
<dt><b>int gensio_acc_accept_s_intr(struct gensio_accepter *acc,</b></dt> 
<dd><b>struct gensio_time *timeout,</b> <br/> <b>struct gensio **new_io);</b></dd>
</dl><h2>DESCRIPTION</h2>
<p>Normal gensio accepter operation is asynchronous callback based. This serves most programs fairly well, especially if they need to handle multiple accepts on the same or different accepters.</p>
<p>But occasionally you need to do something synchronous with the program execution, especially if you have a simple program that just accepts one connection and then does something.</p>
<p><b>gensio_acc set_sync</b> sets up the gensio accepter for synchronous accepts. If you do this, the event callback that is currently registered will no longer receive new connection events. It *will* receive other callbacks. You must call this before starting up the gensio accepter, and once you call it the gensio accepter is in sync mode until you shut it down.</p>
<p><b>gensio_accept_s</b> Waits for an incoming connection on the gensio accepter. This function waits for the amount of time in <i>timeout.</i> <i>timeout</i> is updated to the amount of time left to wait. If <i>timeout</i> is NULL, wait forever. If no error is returned, the new incoming connection is returned in <i>new_io.</i></p>
<p><b>gensio_accept_s_intr</b> is like <b>gensio_accept_s,</b> but it return immediately if an signal interrupt occurs. On systems without signals, this is the same as <b>gensio_accept_s.</b></p> <h2>RETURN VALUES</h2>
<p>Zero is returned on success, or a gensio error on failure.</p> <h2>SEE ALSO</h2>
<p>gensio_err(3), gensio_set_sync(3), gensio(5)</p>
