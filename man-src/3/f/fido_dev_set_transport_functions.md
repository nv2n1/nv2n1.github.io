---
title: "fido_dev_set_transport_functions(3)"
name: "fido_dev_set_transport_functions"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fido_dev_set_transport_functions/"
description: "fido_dev_set_io_functions, fido_dev_set_sigmask, fido_dev_set_timeout, fido_dev_set_transport_functions, fido_dev_io_handle – FIDO2 device I/O interface"
---

<p><code>fido_dev_set_io_functions</code>, <code>fido_dev_set_sigmask</code>, <code>fido_dev_set_timeout</code>, <code>fido_dev_set_transport_functions</code>, <code>fido_dev_io_handle</code> – FIDO2 device I/O interface</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fido.h&gt;
typedef void *fido_dev_io_open_t(const char *);
typedef void  fido_dev_io_close_t(void *);
typedef int   fido_dev_io_read_t(void *, unsigned char *, size_t, int);
typedef int   fido_dev_io_write_t(void *, const unsigned char *, size_t);
typedef struct fido_dev_io {
	fido_dev_io_open_t  *open;
	fido_dev_io_close_t *close;
	fido_dev_io_read_t  *read;
	fido_dev_io_write_t *write;
} fido_dev_io_t;
#ifdef _WIN32
typedef int fido_sigset_t;
#else
typedef sigset_t fido_sigset_t;
#endif
typedef int   fido_dev_rx_t(struct fido_dev *,
                  uint8_t, unsigned char *, size_t, int);
typedef int   fido_dev_tx_t(struct fido_dev *,
                  uint8_t, const unsigned char *, size_t);
typedef struct fido_dev_transport {
	fido_dev_rx_t *rx;
	fido_dev_tx_t *tx;
} fido_dev_transport_t;
int
fido_dev_set_io_functions(fido_dev_t *dev, const fido_dev_io_t *io);
int
fido_dev_set_sigmask(fido_dev_t *dev, const fido_sigset_t *sigmask);
int
fido_dev_set_timeout(fido_dev_t *dev, int ms);
int
fido_dev_set_transport_functions(fido_dev_t *dev, const fido_dev_transport_t *t);
void *
fido_dev_io_handle(const fido_dev_t *dev);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>fido_dev_set_io_functions</code>() function sets the I/O handlers used by <i>libfido2</i> to talk to <var>dev</var>. By default, these handlers are set to the operating system's native HID or NFC interfaces. They are defined as follows:</p>
<dl> 
<dt><var>fido_dev_open_t</var></dt> 
<dd>Receives a <var>const char *</var> holding a path and opens the corresponding device, returning a non-NULL opaque pointer on success and NULL on error.</dd> 
<dt><var>fido_dev_close_t</var></dt> 
<dd>Receives the opaque pointer returned by <var>fido_dev_open_t</var> and closes the device.</dd> 
<dt><var>fido_dev_read_t</var></dt> 
<dd>Reads a single transmission unit (HID report, APDU) from a device. The first parameter is the opaque pointer returned by <var>fido_dev_open_t</var>. The second parameter is the read buffer, and the third parameter is the read buffer size. The fourth parameter is the number of milliseconds the caller is willing to sleep, should the call need to block. If this value holds -1, <var>fido_dev_read_t</var> may block indefinitely. On success, the number of bytes read is returned. On error, -1 is returned.</dd> 
<dt><var>fido_dev_write_t</var></dt> 
<dd>Writes a single transmission unit (HID report, APDU) to <var>dev</var>. The first parameter is the opaque pointer returned by <var>fido_dev_open_t</var>. The second parameter is the write buffer, and the third parameter is the number of bytes to be written. A <var>fido_dev_write_t</var> may block. On success, the number of bytes written is returned. On error, -1 is returned.</dd>
</dl>
<p>When calling <code>fido_dev_set_io_functions</code>(), the <var>open</var>, <var>close</var>, <var>read</var>, and <var>write</var> fields of <var>io</var> may not be NULL.</p>
<p>No references to <var>io</var> are held by <code>fido_dev_set_io_functions</code>().</p>
<p>The <code>fido_dev_set_sigmask</code>() function may be used to specify a non-NULL signal mask <var>sigmask</var> to be used while <i>libfido2's</i> default I/O handlers wait on <var>dev</var>. On UNIX-like operating systems, <var>fido_sigset_t</var> is defined as <var>sigset_t</var>. On Windows, <var>fido_sigset_t</var> is defined as <var>int</var> and <code>fido_dev_set_sigmask</code>() is a no-op.</p>
<p>No references to <var>sigmask</var> are held by <code>fido_dev_set_sigmask</code>().</p>
<p>The <code>fido_dev_set_timeout</code>() function informs <i>libfido2</i> not to block for more than <var>ms</var> milliseconds while communicating with <var>dev</var>. If a timeout occurs, the corresponding <i>fido_dev_*</i> function will fail with <code>FIDO_ERR_RX</code>. If <var>ms</var> is -1, then <i>libfido2</i> may block indefinitely. This is the default behaviour. When using the Windows Hello backend, <var>ms</var> is used as a guidance and may be overwritten by the platform.</p>
<p>The <code>fido_dev_set_transport_functions</code>() function sets the transport functions used by <i>libfido2</i> to talk to <var>dev</var>. While the I/O handlers are responsible for sending and receiving transmission units of initialization and continuation packets already formatted by <i>libfido2</i>, the transport handlers are responsible for sending and receiving the CTAPHID commands and data directly, as defined in the FIDO Client to Authenticator Protocol (CTAP) standard. They are defined as follows:</p>
<dl> 
<dt><var>fido_dev_tx_t</var></dt> 
<dd>Receives a device, a CTAPHID command to transmit, a data buffer to transmit, and the length of the data buffer. On success, 0 is returned. On error, -1 is returned.</dd> 
<dt><var>fido_dev_rx_t</var></dt> 
<dd>Receives a device, a CTAPHID command whose response the caller expects to receive, a data buffer to receive into, the size of the data buffer determining the maximum length of a response, and the maximum number of milliseconds to wait for a response. On success, the number of bytes read into the data buffer is returned. On error, -1 is returned.</dd>
</dl>
<p>When transport functions are specified, <i>libfido2</i> will use them instead of the <code>read</code> and <code>write</code> functions of the I/O handlers. However, the I/O handlers must still be specified to open and close the device.</p>
<p>The <code>fido_dev_io_handle</code>() function returns the opaque pointer returned by the <code>open</code> function of the I/O handlers. This is useful mainly for the transport functions, which unlike the I/O handlers are passed the <var>fido_dev_t</var> pointer instead of the opaque I/O handle.</p> <h2>RETURN VALUES</h2>
<p>On success, <code>fido_dev_set_io_functions</code>(), <code>fido_dev_set_transport_functions</code>(), <code>fido_dev_set_sigmask</code>(), and <code>fido_dev_set_timeout</code>() return <code>FIDO_OK</code>. On error, a different error code defined in <code>&lt;fido/err.h&gt;</code> is returned.</p> <h2>SEE ALSO</h2>
<p>fido_dev_info_manifest(3), fido_dev_open(3)</p>
<p><cite>Client to Authenticator Protocol (CTAP), <a href="https://fidoalliance.org/specs/fido-v2.1-ps-20210615/fido-client-to-authenticator-protocol-v2.1-ps-20210615.html">https://fidoalliance.org/specs/fido-v2.1-ps-20210615/fido-client-to-authenticator-protocol-v2.1-ps-20210615.html</a>, FIDO Alliance, 2021-06-15, Proposed Standard, Version 2.1.</cite></p>
