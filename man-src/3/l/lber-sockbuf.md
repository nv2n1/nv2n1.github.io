---

title: "lber-sockbuf(3)"
name: "lber-sockbuf"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lber-sockbuf/"
description: "ber_sockbuf_alloc, ber_sockbuf_free, ber_sockbuf_ctrl, ber_sockbuf_add_io, ber_sockbuf_remove_io, Sockbuf_IO – OpenLDAP LBER I/O infrastructure"
---

<p>ber_sockbuf_alloc, ber_sockbuf_free, ber_sockbuf_ctrl, ber_sockbuf_add_io, ber_sockbuf_remove_io, Sockbuf_IO – OpenLDAP LBER I/O infrastructure</p> <h2>LIBRARY</h2>
<p>OpenLDAP LBER (liblber, -llber)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lber.h&gt;
Sockbuf *ber_sockbuf_alloc( void );
void ber_sockbuf_free(Sockbuf *sb);
int ber_sockbuf_ctrl(Sockbuf *sb, int
    opt, void *arg);
int ber_sockbuf_add_io(Sockbuf *sb, Sockbuf_IO
    *sbio, int layer, void
  *arg);
int ber_sockbuf_remove_io(Sockbuf *sb, Sockbuf_IO
    *sbio, int layer);
typedef struct sockbuf_io_desc {
int sbiod_level;
Sockbuf *sbiod_sb;
Sockbuf_IO *sbiod_io;
void *sbiod_pvt;
struct sockbuf_io_desc *sbiod_next;
} Sockbuf_IO_Desc;
typedef struct sockbuf_io {
int (*sbi_setup)(Sockbuf_IO_Desc *sbiod, void *arg);
int (*sbi_remove)(Sockbuf_IO_Desc *sbiod);
int (*sbi_ctrl)(Sockbuf_IO_Desc *sbiod, int opt, void *arg);
ber_slen_t (*sbi_read)(Sockbuf_IO_Desc *sbiod, void *buf, ber_len_t len);
ber_slen_t (*sbi_write)(Sockbuf_IO_Desc *sbiod, void *buf, ber_len_t len);
int (*sbi_close)(Sockbuf_IO_Desc *sbiod);
} Sockbuf_IO;</code></pre><h2>DESCRIPTION</h2>
<p>These routines are used to manage the low level I/O operations performed by the Lightweight BER library. They are called implicitly by the other libraries and usually do not need to be called directly from applications. The I/O framework is modularized and new transport layers can be supported by appropriately defining a <b>Sockbuf_IO</b> structure and installing it onto an existing <b>Sockbuf</b>. <b>Sockbuf</b> structures are allocated and freed by <b>ber_sockbuf_alloc</b>() and <b>ber_sockbuf_free</b>(), respectively. The <b>ber_sockbuf_ctrl</b>() function is used to get and set options related to a <b>Sockbuf</b> or to a specific I/O layer of the <b>Sockbuf</b>. The <b>ber_sockbuf_add_io</b>() and <b>ber_sockbuf_remove_io</b>() functions are used to add and remove specific I/O layers on a <b>Sockbuf</b>.</p>
<p>Options for <b>ber_sockbuf_ctrl</b>() include:</p>
<dl> 
<dt><b>LBER_SB_OPT_HAS_IO</b></dt> 
<dd>Takes a <b>Sockbuf_IO *</b> argument and returns 1 if the given handler is installed on the <b>Sockbuf</b>, otherwise returns 0.</dd> 
<dt><b>LBER_SB_OPT_GET_FD</b></dt> 
<dd>Retrieves the file descriptor associated to the <b>Sockbuf</b>; <b>arg</b> must be a <b>ber_socket_t *</b>. The return value will be 1 if a valid descriptor was present, -1 otherwise.</dd> 
<dt><b>LBER_SB_OPT_SET_FD</b></dt> 
<dd>Sets the file descriptor of the <b>Sockbuf</b> to the descriptor pointed to by <b>arg</b>; <b>arg</b> must be a <b>ber_socket_t *</b>. The return value will always be 1.</dd> 
<dt><b>LBER_SB_OPT_SET_NONBLOCK</b></dt> 
<dd>Toggles the non-blocking state of the file descriptor associated to the <b>Sockbuf</b>. <b>arg</b> should be NULL to disable and non-NULL to enable the non-blocking state. The return value will be 1 for success, -1 otherwise.</dd> 
<dt><b>LBER_SB_OPT_DRAIN</b></dt> 
<dd>Flush (read and discard) all available input on the <b>Sockbuf</b>. The return value will be 1.</dd> 
<dt><b>LBER_SB_OPT_NEEDS_READ</b></dt> 
<dd>Returns non-zero if input is waiting to be read.</dd> 
<dt><b>LBER_SB_OPT_NEEDS_WRITE</b></dt> 
<dd>Returns non-zero if the <b>Sockbuf</b> is ready to be written.</dd> 
<dt><b>LBER_SB_OPT_GET_MAX_INCOMING</b></dt> 
<dd>Returns the maximum allowed size of an incoming message; <b>arg</b> must be a <b>ber_len_t *</b>. The return value will be 1.</dd> 
<dt><b>LBER_SB_OPT_SET_MAX_INCOMING</b></dt> 
<dd>Sets the maximum allowed size of an incoming message; <b>arg</b> must be a <b>ber_len_t *</b>. The return value will be 1.  </dd>
</dl>
<p>Options not in this list will be passed down to each <b>Sockbuf_IO</b> handler in turn until one of them processes it. If the option is not handled <b>ber_sockbuf_ctrl</b>() will return 0.</p>

<p>Multiple <b>Sockbuf_IO</b> handlers can be stacked in multiple layers to provide various functionality. Currently defined layers include</p>
<dl> 
<dt><b>LBER_SBIOD_LEVEL_PROVIDER</b></dt> 
<dd>the lowest layer, talking directly to a network</dd> 
<dt><b>LBER_SBIOD_LEVEL_TRANSPORT</b></dt> 
<dd>an intermediate layer</dd> 
<dt><b>LBER_SBIOD_LEVEL_APPLICATION</b></dt> 
<dd>a higher layer</dd>
</dl>
<p>Currently defined <b>Sockbuf_IO</b> handlers in liblber include</p>
<dl> 
<dt><b>ber_sockbuf_io_tcp</b></dt> 
<dd>The default stream-oriented provider</dd> 
<dt><b>ber_sockbuf_io_fd</b></dt> 
<dd>A stream-oriented provider for local IPC sockets</dd> 
<dt><b>ber_sockbuf_io_dgram</b></dt> 
<dd>A datagram-oriented provider. This handler is only present if the liblber library was built with LDAP_CONNECTIONLESS defined.</dd> 
<dt><b>ber_sockbuf_io_readahead</b></dt> 
<dd>A buffering layer, usually used with a datagram provider to hide the datagram semantics from upper layers.</dd> 
<dt><b>ber_sockbuf_io_debug</b></dt> 
<dd>A generic handler that outputs hex dumps of all traffic. This handler may be inserted multiple times at arbitrary layers to show the flow of data between other handlers.</dd>
</dl>
<p>Additional handlers may be present in libldap if support for them was enabled:</p>
<dl> 
<dt><b>ldap_pvt_sockbuf_io_sasl</b></dt> 
<dd>An application layer handler for SASL encoding/decoding.</dd> 
<dt><b>sb_tls_sbio</b></dt> 
<dd>A transport layer handler for SSL/TLS encoding/decoding. Note that this handler is private to the library and is not exposed in the API.</dd>
</dl>
<p>The provided handlers are all instantiated implicitly by libldap, and applications generally will not need to directly manipulate them.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-lber-decode/">lber-decode</a></b>(3), <b><a href="/docs/linux/man/3-lber-encode/">lber-encode</a></b>(3), <b><a href="/docs/linux/man/3-lber-types/">lber-types</a></b>(3), <b><a href="/docs/linux/man/3-ldap_get_option/">ldap_get_option</a></b>(3)</p>
 <h2>ACKNOWLEDGEMENTS</h2>
<p><b>OpenLDAP Software</b> is developed and maintained by The OpenLDAP Project &lt;http://www.openldap.org/&gt;. <b>OpenLDAP Software</b> is derived from the University of Michigan LDAP 3.3 Release.</p>
