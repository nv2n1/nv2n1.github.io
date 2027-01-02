---
title: "gensio_clear_sync(3)"
name: "gensio_clear_sync"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gensio_clear_sync/"
description: "gensio_set_sync, gensio_clear_sync, gensio_read_s, gensio_write_s – Synchronous I/O operations on a gensio"
---

<p>gensio_set_sync, gensio_clear_sync, gensio_read_s, gensio_write_s – Synchronous I/O operations on a gensio</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gensio/gensio.h&gt;</code></pre><dl> 
<dt><b>int gensio_set_sync(struct gensio *io);</b></dt> 
 
<dt><b>int gensio_clear_sync(struct gensio *io);</b></dt> 
 
<dt><b>int gensio_read_s(struct gensio *io, gensiods *count,</b></dt> 
<dd><b>void *data, gensiods datalen,</b> <br/> <b>struct gensio_time *timeout);</b></dd> 
<dt><b>int gensio_read_s_intr(struct gensio *io, gensiods *count,</b></dt> 
<dd><b>void *data, gensiods datalen,</b> <br/> <b>struct gensio_time *timeout);</b></dd> 
<dt><b>int gensio_write_s(struct gensio *io, gensiods *count,</b></dt> 
<dd><b>const void *data, gensiods datalen,</b> <br/> <b>struct gensio_time *timeout);</b></dd> 
<dt><b>int gensio_write_s_intr(struct gensio *io, gensiods *count,</b></dt> 
<dd><b>const void *data, gensiods datalen,</b> <br/> <b>struct gensio_time *timeout);</b></dd>
</dl><h2>DESCRIPTION</h2>
<p>Normal gensio operation is asynchronous callback based. This serves most programs fairly well, especially if they are listening to multiple connections at the same time. You wouldn't want to write a compiler this way, but if you are writing something that is driven by external events, this event-driven type of programming works well. If you think about it, if you are using something like poll, select, etc., you almost always end up with something like:</p>
<dl> 
 
<dd>poll(fds...) <br/> if (fd1 read is set) <br/> call fd1_read_handler() <br/> if (fd1 write is set) <br/> call fd1_write_handler() <br/> if (fd2 read is set) <br/> ...</dd>
</dl>
<p>The gensio handling does all this for you. Just register a handler with the gensio to get the read and write calls. It's more efficient, neater, and you end up with less code.</p>
<p>But occasionally you need to do something synchronous with the program execution. For instance, in gtlsshd, if the initial certificate and password verification fails, it uses PAM to handle reading the password from the remote gensio. This requires synchronous I/O, and it uses this capability.</p>
<p><b>gensio_set_sync</b> sets up the gensio for synchronous I/O. If you do this, the event callback that is currently registered will no longer receive read and write callbacks. It *will* receive other callbacks. You must call this before doing any of the synchronous read and write operations. This function will block (while handling normal gensio events) until no callbacks are active.</p>
<p><b>gensio_clear_sync</b> returns the gensio to asynchronous I/O. The callback will be restored to the one that was set when gensio_set_sync() was called.</p>
<p><b>gensio_read_s</b> Waits for data from the gensio, up to <i>datalen</i> bytes. <i>count</i> (if not NULL) will be updated to the actual number of bytes read. This will wait for any read and will return whatever that read was, even if it is less than <i>datalen.</i> This function waits for the amount of time in <i>timeout.</i> <i>timeout</i> is updated to the amount of time left to wait. If <i>timeout</i> is NULL, wait forever.</p>
<p><b>gensio_write_s</b> writes data to the gensio. <i>count</i> (if not NULL) will be updated to the actual number of bytes written. This function will wait until either the timeout occurs or all the data is written. This function waits for the amount of time in <i>timeout.</i> <i>timeout</i> is updated to the amount of time left to wait. If <i>timeout</i> is NULL, wait forever.</p>
<p><b>gensio_read_s_intr</b> and <b>gensio_write_s_intr</b> are like <b>gensio_read_s</b> and <b>gensio_write_s,</b> but they return immediately if an signal interrupt occurs. On systems without signals, these are the same as <b>gensio_read_s</b> and <b>gensio_write_s.</b></p>
 <h2>RETURN VALUES</h2>
<p>Zero is returned on success, or a gensio error on failure.</p> <h2>SEE ALSO</h2>
<p>gensio_err(3), gensio(5)</p>
