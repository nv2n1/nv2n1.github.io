---

title: "iv_fd_pump_is_done(3)"
name: "iv_fd_pump_is_done"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iv_fd_pump_is_done/"
description: "IV_FD_PUMP_INIT, iv_fd_pump_init, iv_fd_pump_destroy, iv_fd_pump_pump, iv_fd_pump_is_done – pump data between file descriptors"
---

<p>IV_FD_PUMP_INIT, iv_fd_pump_init, iv_fd_pump_destroy, iv_fd_pump_pump, iv_fd_pump_is_done – pump data between file descriptors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;iv_fd_pump.h&gt;
struct iv_fd_pump {
        int             from_fd;
        int             to_fd;
        void            *cookie;
        void            (*set_bands)(void *cookie, int pollin, int pollout);
        unsigned int    flags;
};
void IV_FD_PUMP_INIT(struct iv_fd_pump *this);
void iv_fd_pump_init(struct iv_fd_pump *this);
void iv_fd_pump_destroy(struct iv_fd_pump *this);
int iv_fd_pump_pump(struct iv_fd_pump *this);
int iv_fd_pump_is_done(const struct iv_fd_pump *this);</code></pre><h2>DESCRIPTION</h2>
<p><b>iv_fd_pump</b> provides a way for moving data between two file descriptors.</p>
<p>To set up <b>iv_fd_pump</b> for moving data, call <b>IV_FD_PUMP_INIT</b> on a <b>struct iv_fd_pump</b> object, fill in the <b>-&gt;from_fd, -&gt;to_fd, -&gt;cookie, -&gt;set_bands</b> and <b>-&gt;flags</b> members, and then call <b>iv_fd_pump_init</b> on the object.</p>
<p>Conversely, to destroy a <b>struct iv_fd_pump</b> object, call <b>iv_fd_pump_destroy.</b> There are no restrictions on when this function can be called.</p>
<p>A call to <b>iv_fd_pump_pump</b> will attempt to move data from <b>-&gt;from_fd</b> to <b>-&gt;to_fd</b> via an internal buffer associated with the <b>struct iv_fd_pump</b> object.</p>
<p>During calls to <b>iv_fd_pump_init,</b> <b>iv_fd_pump_destroy</b> and <b>iv_fd_pump_pump,</b> the callback function specified by <b>-&gt;set_bands</b> may be invoked (with <b>-&gt;cookie</b> as its first argument), by which <b>iv_fd_pump</b> indicates under which circumstances it wishes for future invocations of <b>iv_fd_pump_pump</b> to be done.</p>
<p>If the <b>pollin</b> argument to <b>-&gt;set_bands</b> is true, there is space left in the internal buffer (and we have not yet seen an end-of-file condition on input), and so you should call <b>iv_fd_pump_pump</b> again when there is a POLLIN condition on <b>-&gt;from_fd.</b></p>
<p>If the <b>pollout</b> argument to <b>-&gt;set_bands</b> is true, there is data in the internal buffer that could not all be transferred to <b>-&gt;to_fd,</b> and so you should call <b>iv_fd_pump_pump</b> again when there is a POLLOUT condition on <b>-&gt;to_fd.</b></p>
<p>If <b>IV_FD_PUMP_FLAG_RELAY_EOF</b> is set in <b>-&gt;flags,</b> <b>iv_fd_pump_pump</b> will call <b><a href="/docs/linux/man/2-shutdown/">shutdown</a></b>(2) on <b>-&gt;to_fd</b> with <b>SHUT_WR</b> as its second argument upon seeing an end-of-file condition on <b>-&gt;from_fd</b> (but only after all data from the internal buffer has been drained into <b>-&gt;to_fd</b> first).</p>
<p><b>iv_fd_pump_pump</b> will return -1 if there was an error, 0 if we're done pumping data (meaning that an end-of-file condition was seen on the input file descriptor and that all data in the internal buffer has been drained into the output file descriptor), or 1 if there is more data left to be pumped.</p>
<p><b>iv_fd_pump_is_done</b> will return a true value if iv_fd_pump_pump has previously returned 0, otherwise it will return false.</p>
<p>Internally, <b>iv_fd_pump_pump</b> will use <b><a href="/docs/linux/man/2-splice/">splice</a></b>(2) if it is available, otherwise it will fall back to <b><a href="/docs/linux/man/2-read/">read</a></b>(2) and <b><a href="/docs/linux/man/2-write/">write</a></b>(2).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ivykis/">ivykis</a></b>(3), <b><a href="/docs/linux/man/2-splice/">splice</a></b>(2)</p>
