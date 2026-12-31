---

title: "ieee1284_epp_write_addr(3)"
name: "ieee1284_epp_write_addr"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ieee1284_epp_write_addr/"
description: "ieee1284_epp_write_addr – data transfer functions"
---

<p>ieee1284_nibble_read, ieee1284_compat_write, ieee1284_byte_read, ieee1284_epp_read_data, ieee1284_epp_write_data, ieee1284_epp_read_addr, ieee1284_epp_write_addr, ieee1284_ecp_read_data, ieee1284_ecp_write_data, ieee1284_ecp_read_addr, ieee1284_ecp_write_addr - data transfer functions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ieee1284.h&gt;
ssize_t ieee1284_nibble_read(struct parport *port, int flags, char *buffer, size_t len);
ssize_t ieee1284_compat_write(struct parport *port, int flags, const char *buffer, size_t len);
ssize_t ieee1284_byte_read(struct parport *port, int flags, char *buffer, size_t len);
ssize_t ieee1284_epp_read_data(struct parport *port, int flags, char *buffer, size_t len);
ssize_t ieee1284_epp_write_data(struct parport *port, int flags, const char *buffer, size_t len);
ssize_t ieee1284_epp_read_addr(struct parport *port, int flags, char *buffer, size_t len);
ssize_t ieee1284_epp_write_addr(struct parport *port, int flags, const char *buffer, size_t len);
ssize_t ieee1284_ecp_read_data(struct parport *port, int flags, char *buffer, size_t len);
ssize_t ieee1284_ecp_write_data(struct parport *port, int flags, const char *buffer, size_t len);
ssize_t ieee1284_ecp_read_addr(struct parport *port, int flags, char *buffer, size_t len);
ssize_t ieee1284_ecp_write_addr(struct parport *port, int flags, const char *buffer, size_t len);</code></pre><h2>DESCRIPTION</h2>
<p>This set of functions is for tranferring bytes in the relevant transfer mode. For ECP and EPP modes two types of transfer are possible: data and address (usually referred to as channel in ECP).</p>
<p>The supplied <i>port</i> must be a claimed port.</p>
<p>The supplied <i>buffer</i> must be at least <i>len</i> bytes long. When reading, the transferred data is stored in the buffer; when writing the data to be transferred is taken from the buffer.</p>
<p>For reads (peripheral to host): if no data is available and <b>F1284_NONBLOCK</b> is not in effect, the inactivity timer is started. If data becomes available before the inactivity time-out elapses it is read; otherwise the return value will be <b>E1284_TIMEDOUT</b>.</p>
<p>For writes (host to peripheral): if the peripheral is not willing to accept data and <b>F1284_NONBLOCK</b> is not in effect, the inactivity timer is started. If the peripheral indicates that it is willing to accept data before the inactivity time-out elapses it is sent; otherwise the return value will be <b>E1284_TIMEDOUT</b></p>
<p>The <i>flags</i> may alter the behaviour slightly:</p>
<p><b>F1284_NONBLOCK</b></p>
<p>For reads (peripheral to host): if no data is available, return immediately (with <b>E1284_TIMEDOUT</b>).</p><p>For writes (host to peripheral): if the peripheral is not willing to accept data, return immediately (with <b>E1284_TIMEDOUT</b>).</p> <p><b>F1284_SWE</b></p>
<p>Don't use hardware assistance for the transfer, but instead set the parallel port pins according to the wire protocol.</p>
<p><b>F1284_RLE</b> (for ECP only)</p>
<p>Use run length encoding. If the peripheral is in ECP mode with RLE, calls to <b>ieee1284_ecp_read_data</b> <i>must</i> set this flag in order for the RLE from the peripheral to be interpreted correctly, and calls to <b>ieee1284_ecp_write_data</b> <i>may</i> set this flag in order to take advantage of RLE.</p>
<p><b>F1284_FASTEPP</b> (for EPP only)</p>
<p>Use multi-byte transfers. Several bytes at a time are transferred using hardware assistance, if supporting hardware is present. The price of this increased speed is that the return value will be less reliable when this flag is used.</p>
<p>For ECP mode, a given direction is in force at any particular time, and it is up to the application to ensure that it is only writing when in forward mode, and reading when in reverse mode.</p> <h2>RETURN VALUE</h2>
<p>The return value is the number of bytes successfully transferred or, if negative, one of:</p>
<p><b>E1284_NOTIMPL</b></p>
<p>This transfer mode and flags combination is not yet implemented in libieee1284.</p>
<p><b>E1284_TIMEDOUT</b></p>
<p>Timed out waiting for peripheral to handshake.</p>
<p><b>E1284_NOMEM</b></p>
<p>Not enough memory is available.</p>
<p><b>E1284_SYS</b></p>
<p>There was a problem at the operating system level. The global variable <i>errno</i> has been set appropriately.</p>
<p><b>E1284_INVALIDPORT</b></p>
<p>The <i>port</i> parameter is invalid (for instance, perhaps the <i>port</i> is not claimed).</p>
<p>If any bytes are successfully transferred, that number is returned. An error is returned only if no bytes are transferred.</p>
<p>For host-to-peripheral transfers, all data is at the peripheral by the time the call returns.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ieee1284_ecp_fwd_to_rev/">ieee1284_ecp_fwd_to_rev</a></b>(3)</p> <h2>AUTHOR</h2>
<p><b>Tim Waugh</b> &lt;twaugh@redhat.com&gt;</p>

<dl> 
 
<dd>Author.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2003 Tim Waugh</p>
