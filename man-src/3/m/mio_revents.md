---
title: "mio_revents(3)"
name: "mio_revents"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mio_revents/"
description: "mio_open, mio_close, mio_read, mio_write, mio_nfds, mio_pollfd, mio_revents, mio_eof – sndio interface to MIDI streams"
---

<p><code>mio_open</code>, <code>mio_close</code>, <code>mio_read</code>, <code>mio_write</code>, <code>mio_nfds</code>, <code>mio_pollfd</code>, <code>mio_revents</code>, <code>mio_eof</code> – sndio interface to MIDI streams</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sndio.h&gt;
struct mio_hdl *
mio_open(const char *name, unsigned int mode, int nbio_flag);
void
mio_close(struct mio_hdl *hdl);
size_t
mio_read(struct mio_hdl *hdl, void *addr, size_t nbytes);
size_t
mio_write(struct mio_hdl *hdl, const void *addr, size_t nbytes);
int
mio_nfds(struct mio_hdl *hdl);
int
mio_pollfd(struct mio_hdl *hdl, struct pollfd *pfd, int events);
int
mio_revents(struct mio_hdl *hdl, struct pollfd *pfd);
int
mio_eof(struct mio_hdl *hdl);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>sndio</code> library allows user processes to access midi(4) hardware and sndiod(8) MIDI thru boxes and control ports in a uniform way.</p> <h3>Opening and closing a MIDI stream</h3>
<p>First the application must call the <code>mio_open</code>() function to obtain a handle representing the newly created stream; later it will be passed as the <var>hdl</var> argument of most other functions. The <var>name</var> parameter gives the device string discussed in sndio(7). If the program is using a single device and is providing no device chooser, it should be set to MIO_PORTANY to allow the user to select it using the <code>MIDIDEVICE</code> environment variable.</p>
<p>The <var>mode</var> parameter gives the direction of the stream. The following are supported:</p>
<dl> 
<dt>MIO_OUT</dt> 
<dd>The stream is output-only; data written to the stream will be sent to the hardware or other programs.</dd> 
<dt>MIO_IN</dt> 
<dd>The stream is input-only; received data from the hardware or other programs must be read from the stream.</dd> 
<dt>MIO_IN | MIO_OUT</dt> 
<dd>The stream sends and receives data. This mode should be used rather than calling <code>mio_open</code>() twice.</dd>
</dl>
<p>If the <var>nbio_flag</var> argument is true (i.e. non-zero), then the <code>mio_read</code>() and <code>mio_write</code>() functions (see below) will be non-blocking.</p>
<p>The <code>mio_close</code>() function closes the stream and frees all allocated resources associated with the <code>libsndio</code> handle.</p> <h3>Sending and receiving data</h3>
<p>When input mode is selected, the <code>mio_read</code>() function must be called to retrieve received data; it must be called often enough to ensure that internal buffers will not overrun. It will store at most <var>nbytes</var> bytes at the <var>addr</var> location. Unless the <var>nbio_flag</var> flag is set, it will block until data becomes available and will return zero only on error.</p>
<p>When output mode is selected, the <code>mio_write</code>() function can be called to provide data to transmit. Unless the <var>nbio_flag</var> is set, <code>mio_write</code>() will block until the requested amount of data is written.</p> <h3>Non-blocking mode operation</h3>
<p>If the <var>nbio_flag</var> is set on <code>mio_open</code>(), then the <code>mio_read</code>() and <code>mio_write</code>() functions will never block; if no data is available, they will return zero immediately.</p>
<p>To avoid busy loops when non-blocking mode is used, the <a href="/docs/linux/man/2-poll/">poll</a>(2) system call can be used to check if data can be read from or written to the stream. The <code>mio_pollfd</code>() function prepares the array <var>pfd</var> of <var>pollfd</var> structures for use with <a href="/docs/linux/man/2-poll/">poll</a>(2). The optimal size of the <var>pfd</var> array, which the caller must pre-allocate, is provided by the <code>mio_nfds</code>() function.</p>
<p><a href="/docs/linux/man/2-poll/">poll</a>(2) will sleep until any of the <var>events</var> requested with <code>mio_pollfd</code>() have occurred. Events are represented as a bit-mask of <var>POLLIN</var> and <var>POLLOUT</var> constants. The events which woke up <a href="/docs/linux/man/2-poll/">poll</a>(2) can be obtained with the <code>mio_revents</code>() function. If <var>POLLIN</var> is set, <code>mio_read</code>() can be called without blocking. If <var>POLLOUT</var> is set, <code>mio_write</code>() can be called without blocking. POLLHUP may be set if an error occurs, even if it is not requested with <code>mio_pollfd</code>().</p> <h3>Error handling</h3>
<p>Errors related to the MIDI subsystem (like hardware errors or dropped connections) and programming errors (such as a call to <code>mio_read</code>() on a play-only stream) are considered fatal. Once an error occurs, all functions which take a <var>mio_hdl</var> argument, except <code>mio_close</code>() and <code>mio_eof</code>(), stop working (i.e. always return 0).</p> <h2>RETURN VALUES</h2>
<p>The <code>mio_open</code>() function returns the newly created handle on success or NULL on failure.</p>
<p>The <code>mio_pollfd</code>() function returns the number of <var>pollfd</var> structures filled. The <code>mio_nfds</code>() function returns the number of <var>pollfd</var> structures the caller must preallocate in order to be sure that <code>mio_pollfd</code>() will never overrun.</p>
<p>The <code>mio_revents</code>() function returns the bit-mask set by <a href="/docs/linux/man/2-poll/">poll</a>(2) in the <var>pfd</var> array of <var>pollfd</var> structures.</p>
<p>The <code>mio_read</code>() and <code>mio_write</code>() functions return the number of bytes transferred.</p>
<p>The <code>mio_eof</code>() function returns 0 if there's no pending error, and a non-zero value if there's an error.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>SNDIO_DEBUG</code></dt> 
<dd>The debug level: may be a value between 0 and 2.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-poll/">poll</a>(2), midi(4), sndio(7), sndiod(8)</p> <h2>HISTORY</h2>
<p>These functions first appeared in OpenBSD 4.7.</p> <h2>AUTHORS</h2>
<p>Alexandre Ratchov &lt;<a href="mailto:ratchov@openbsd.org">ratchov@openbsd.org</a>&gt;</p>
