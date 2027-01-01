---
title: "ares_set_socket_functions_ex(3)"
name: "ares_set_socket_functions_ex"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ares_set_socket_functions_ex/"
description: "ares_set_socket_functions, ares_set_socket_functions_ex – Set socket io callbacks"
---

<p>ares_set_socket_functions, ares_set_socket_functions_ex – Set socket io callbacks</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ares.h&gt;
typedef enum {
  ARES_SOCKFUNC_FLAG_NONBLOCKING = 1 &lt;&lt; 0
} ares_sockfunc_flags_t;
typedef enum {
  ARES_SOCKET_OPT_SENDBUF_SIZE,
  ARES_SOCKET_OPT_RECVBUF_SIZE,
  ARES_SOCKET_OPT_BIND_DEVICE,
  ARES_SOCKET_OPT_TCP_FASTOPEN
} ares_socket_opt_t;
typedef enum {
  ARES_SOCKET_CONN_TCP_FASTOPEN = 1 &lt;&lt; 0
} ares_socket_connect_flags_t;
typedef enum {
  ARES_SOCKET_BIND_TCP = 1 &lt;&lt; 0,
  ARES_SOCKET_BIND_CLIENT = 1 &lt;&lt; 1
} ares_socket_bind_flags_t;
struct ares_socket_functions_ex {
  unsigned int version; /* ABI Version: must be "1" */
  unsigned int flags;
  ares_socket_t (*asocket)(int domain, int type, int protocol, void *user_data);
  int (*aclose)(ares_socket_t sock, void *user_data);
  int (*asetsockopt)(ares_socket_t sock, ares_socket_opt_t opt, const void *val,
                     ares_socklen_t val_size, void *user_data);
  int (*aconnect)(ares_socket_t sock, const struct sockaddr *address,
                  ares_socklen_t address_len, unsigned int flags,
                  void *user_data);
  ares_ssize_t (*arecvfrom)(ares_socket_t sock, void *buffer, size_t length,
                            int flags, struct sockaddr *address,
                            ares_socklen_t *address_len, void *user_data);
  ares_ssize_t (*asendto)(ares_socket_t sock, const void *buffer, size_t length,
                          int flags, const struct sockaddr *address,
                          ares_socklen_t address_len, void *user_data);
  int (*agetsockname)(ares_socket_t sock, struct sockaddr *address,
                      ares_socklen_t *address_len, void *user_data);
  int (*abind)(ares_socket_t sock, unsigned int flags,
               const struct sockaddr *address, socklen_t address_len,
               void *user_data);
  unsigned int (*aif_nametoindex)(const char *ifname, void *user_data);
  const char *(*aif_indextoname)(unsigned int ifindex, char *ifname_buf,
                                 size_t ifname_buf_len, void *user_data);
};
ares_status_t ares_set_socket_functions_ex(ares_channel_t *channel,
  const struct ares_socket_functions_ex *funcs, void *user_data);
struct ares_socket_functions {
    ares_socket_t (*asocket)(int, int, int, void *);
    int (*aclose)(ares_socket_t, void *);
    int (*aconnect)(ares_socket_t, const struct sockaddr *, ares_socklen_t, void *);
    ares_ssize_t (*arecvfrom)(ares_socket_t, void *, size_t, int,
                              struct sockaddr *, ares_socklen_t *, void *);
    ares_ssize_t (*asendv)(ares_socket_t, const struct iovec *, int, void *);
};
void ares_set_socket_functions(ares_channel_t *channel,
                               const struct ares_socket_functions * functions,
                               void *user_data);</code></pre><h2>DESCRIPTION</h2>
<p><b>ares_set_socket_functions_ex(3)</b> sets a set of callback <i>functions</i> in the given ares channel handle. Cannot be used when <b>ARES_OPT_EVENT_THREAD</b> is passed to <i><a href="/docs/linux/man/3-ares_init_options/">ares_init_options</a>(3)</i>. This function replaces the now deprecated <b>ares_set_socket_functions(3)</b> call.</p>
<p>These callback functions will be invoked to create/destroy socket objects and perform io, instead of the normal system calls. A client application can override normal network operation fully through this functionality, and provide its own transport layer.</p>
<p>Some callbacks may be optional and are documented as such below, but failing to implement such callbacks will disable certain features within c-ares. It is strongly recommended to implement all callbacks.</p>
<p>All callback functions are expected to operate like their system equivalents, and to set <b>errno(2)</b> or <b>WSASetLastError(2)</b> to an appropriate error code on failure. It is strongly recommended that io callbacks are implemented to be asynchronous and indicated as such in the <i>flags</i> member. The io callbacks can return error codes of <b>EAGAIN</b>, <b>EWOULDBLOCK</b>, or <b>WSAEWOULDBLOCK</b> when they would otherwise block.</p>
<p>The <i>user_data</i> value is provided to each callback function invocation to serve as context.</p>
<p>The <b>ares_set_socket_functions_ex(3)</b> must provide the following structure members and callbacks (which are different from the <b>ares_set_socket_functions(3)</b> members and callbacks):</p>
 <dl> 
<dt><b>unsigned int <i>version</i></b></dt> 
<dd>ABI Version of structure. Must be set to a value of &quot;1&quot;.  </dd> 
<dt><b>unsigned int <i>flags</i></b></dt> 
<dd>Flags available are specified in <i>ares_sockfunc_flags_t</i>.  </dd> 
<dt><b>ares_socket_t (*<i>asocket</i>)(int <i>domain</i>, int <i>type</i>, int <i>protocol</i>, void * <i>user_data</i>)</b></dt> 
<dd><i>REQUIRED</i>. Creates an endpoint for communication and returns a descriptor. <i>domain</i>, <i>type</i>, and <i>protocol</i> each correspond to the parameters of <b><a href="/docs/linux/man/2-socket/">socket</a>(2)</b>. Returns a handle to the newly created socket, or <b>ARES_SOCKET_BAD</b> on error.  </dd> 
<dt><b>int (*<i>aclose</i>)(ares_socket_t <i>fd</i>, void * <i>user_data</i>)</b></dt> 
<dd><i>REQUIRED</i>. Closes the socket endpoint indicated by <i>fd</i>. See <b><a href="/docs/linux/man/2-close/">close</a>(2)</b>.  </dd> 
<dt><b>int (*<i>asetsockopt</i>)(ares_socket_t <i>fd</i>, ares_socket_opt_t <i>opt</i>, const void * <i>val</i>, ares_socklen_t <i>val_size</i>, void * <i>user_data</i>)</b></dt> 
<dd><i>REQUIRED</i>. Set socket option. This shares a similar syntax to the BSD <i><a href="/docs/linux/man/2-setsockopt/">setsockopt</a>(2)</i> call, however c-ares uses different options for portability. The value is a pointer to the desired value, and each option has its own data type listed in the options below defined in <i>ares_socket_opt_t</i>.  </dd> 
<dt><b>int (*<i>aconnect</i>)(ares_socket_t <i>fd</i>, const struct sockaddr * <i>addr</i>, ares_socklen_t <i>addr_len</i>, unsigned int <i>flags</i>, void * <i>user_data</i>)</b></dt> 
<dd><i>REQUIRED</i>. Initiate a connection to the address indicated by <i>addr</i> on a socket. Additional flags controlling behavior are in <i>ares_socket_connect_flags_t</i>. See <b><a href="/docs/linux/man/2-connect/">connect</a>(2)</b>.  </dd> 
<dt><b>ares_ssize_t (*<i>arecvfrom</i>)(ares_socket_t <i>fd</i>, void * <i>buffer</i>, size_t <i>buf_size</i>, int <i>flags</i>, struct sockaddr * <i>addr</i>, ares_socklen_t * <i>addr_len</i>, void * <i>user_data</i>)</b></dt> 
<dd><i>REQUIRED</i>. Receives data from remote socket endpoint, if available. If the <i>addr</i> parameter is not NULL and the connection protocol provides the source address, the callback should fill this in. The <i>flags</i> parameter is currently unused. See <b><a href="/docs/linux/man/2-recvfrom/">recvfrom</a>(2)</b>.  </dd> 
<dt><b>ares_ssize_t (*<i>asendto</i>)(ares_socket_t <i>fd</i>, const void * <i>buffer</i>, size_t <i>length</i>, int <i>flags</i>, const struct sockaddr * <i>address</i>, ares_socklen_t <i>address_len</i>, void * <i>user_data</i>)</b></dt> 
<dd><i>REQUIRED</i>. Send data, as provided by the <i>buffer</i>, to the socket endpoint. The <i>flags</i> member may be used on systems that have <b>MSG_NOSIGNAL</b> defined but is otherwise unused. An <i>address</i> is provided primarily to support TCP FastOpen scenarios, which will be NULL in other circumstances. See <b><a href="/docs/linux/man/2-sendto/">sendto</a>(2)</b>.  </dd> 
<dt><b>int (*<i>agetsockname</i>)(ares_socket_t <i>fd</i>, struct sockaddr * <i>address</i>, ares_socklen_t * <i>address_len</i>, void * <i>user_data</i>)</b></dt> 
<dd><i>Optional</i>. Retrieve the local address of a socket and store it into the provided <i>address</i> buffer. May impact DNS Cookies if not provided. See <b><a href="/docs/linux/man/2-getsockname/">getsockname</a>(2)</b>.  </dd> 
<dt><b>int (*<i>abind</i>)(ares_socket_t <i>fd</i>, unsigned int <i>flags</i>, const struct sockaddr * <i>address</i>, ares_socklen_t <i>address_len</i>, void * <i>user_data</i>)</b></dt> 
<dd><i>Optional</i>. Bind the socket to an address. This can be used for client connections to bind the source address for packets before connect, or for server connections to bind to an address and port before listening. Currently c-ares only supports client connections. <i>flags</i> from <i>ares_socket_bind_flags_t</i> can be specified. See <b><a href="/docs/linux/man/2-bind/">bind</a>(2)</b>.  </dd> 
<dt><b>unsigned int (*<i>aif_nametoindex</i>)(const char * <i>ifname</i>, void * <i>user_data</i>)</b></dt> 
<dd><i>Optional</i>. Convert an interface name into the interface index. If this callback is not specified, then IPv6 Link-Local DNS servers cannot be used. See <b>if_nametoindex(2)</b>.  </dd> 
<dt><b>const char * (*<i>aif_indextoname</i>)(unsigned int <i>ifindex</i>, char * <i>ifname_buf</i>, size_t <i>ifname_buf_len</i>, void * <i>user_data</i>)</b></dt> 
<dd><i>Optional</i>. Convert an interface index into the interface name. If this callback is not specified, then IPv6 Link-Local DNS servers cannot be used. <i>ifname_buf</i> must be at least <b>IF_NAMESIZE</b> or <b>IFNAMSIZ</b> in size. See <b>if_indextoname(2)</b>.</dd>
</dl> 
<p><b>ares_sockfunc_flags_t</b> values:</p>
 <dl> 
<dt><b><i>ARES_SOCKFUNC_FLAG_NONBLOCKING</i></b></dt> 
<dd>Used to indicate the implementation of the io functions are asynchronous.</dd>
</dl> 
<p><b>ares_socket_opt_t</b> values:</p>
 <dl> 
<dt><b><i>ARES_SOCKET_OPT_SENDBUF_SIZE</i></b></dt> 
<dd>Set the Send Buffer size. Value is a pointer to an int. (SO_SNDBUF).  </dd> 
<dt><b><i>ARES_SOCKET_OPT_RECVBUF_SIZE</i></b></dt> 
<dd>Set the Receive Buffer size. Value is a pointer to an int. (SO_RCVBUF).  </dd> 
<dt><b><i>ARES_SOCKET_OPT_BIND_DEVICE</i></b></dt> 
<dd>Set the network interface to use as the source for communication. Value is a C string. (SO_BINDTODEVICE)  </dd> 
<dt><b><i>ARES_SOCKET_OPT_TCP_FASTOPEN</i></b></dt> 
<dd>Enable TCP Fast Open. Value is a pointer to an <i>ares_bool_t</i>. On some systems this could be a no-op if it is known it is on by default and return success. Other systems may be a no-op if known the system does not support the feature and returns failure with errno set to <b>ENOSYS</b> or <b>WSASetLastError(WSAEOPNOTSUPP);</b>.</dd>
</dl> 
<p><b>ares_socket_connect_flags_t</b> values:</p> <dl> 
<dt><b><i>ARES_SOCKET_CONN_TCP_FASTOPEN</i></b></dt> 
<dd>Connect using TCP Fast Open.</dd>
</dl> 
<p><b>ares_socket_bind_flags_t</b> values:</p>
 <dl> 
<dt><b><i>ARES_SOCKET_BIND_TCP</i></b></dt> 
<dd>Bind is for a TCP connection.  </dd> 
<dt><b><i>ARES_SOCKET_BIND_CLIENT</i></b></dt> 
<dd>Bind is for a client connection, not server.</dd>
</dl> 
<p><b>ares_set_socket_functions(3)</b> sets a set of callback <i>functions</i> in the given ares channel handle. Cannot be used when <b>ARES_OPT_EVENT_THREAD</b> is passed to <i><a href="/docs/linux/man/3-ares_init_options/">ares_init_options</a>(3)</i>. This function is deprecated as of c-ares 1.34.0 in favor of <i>ares_set_socket_functions_ex(3)</i>.</p>
<p><b>ares_set_socket_functions(3)</b> allows you to choose to only implement some of the socket functions, and provide NULL to any others and c-ares will use its built-in system functions in that case.</p>

<p>All callback functions are expected to operate like their system equivalents, and to set <b>errno(2)</b> or <b>WSASetLastError(2)</b> to an appropriate error code on failure. It is strongly recommended all io functions behave asynchronously and return error codes of <b>EAGAIN</b>, <b>EWOULDBLOCK</b>, or <b>WSAEWOULDBLOCK</b> when they would otherwise block.</p>

<p>The <i>user_data</i> value is provided to each callback function invocation to serve as context.</p>
<p>The <b>ares_set_socket_functions(3)</b> must provide the following callbacks (which are different from the <b>ares_set_socket_functions_ex(3)</b> callbacks):</p>
 <dl> 
<dt><b>ares_socket_t (*<i>asocket</i>)(int <i>domain</i>, int <i>type</i>, int <i>protocol</i>, void * <i>user_data</i>)</b></dt> 
<dd>Creates an endpoint for communication and returns a descriptor. <i>domain</i>, <i>type</i>, and <i>protocol</i> each correspond to the parameters of <b><a href="/docs/linux/man/2-socket/">socket</a>(2)</b>. Returns ahandle to the newly created socket, or ARES_SOCKET_BAD on error.  </dd> 
<dt><b>int (*<i>aclose</i>)(ares_socket_t <i>fd</i>, void * <i>user_data</i>)</b></dt> 
<dd>Closes the socket endpoint indicated by <i>fd</i>. See <b><a href="/docs/linux/man/2-close/">close</a>(2)</b>.  </dd> 
<dt><b>int (*<i>aconnect</i>)(ares_socket_t <i>fd</i>, const struct sockaddr * <i>addr</i>, ares_socklen_t <i>addr_len</i>, void * <i>user_data</i>)</b></dt> 
<dd>Initiate a connection to the address indicated by <i>addr</i> on a socket. See <b><a href="/docs/linux/man/2-connect/">connect</a>(2)</b>  </dd> 
<dt><b>ares_ssize_t (*<i>arecvfrom</i>)(ares_socket_t <i>fd</i>, void * <i>buffer</i>, size_t <i>buf_size</i>, int <i>flags</i>, struct sockaddr * <i>addr</i>, ares_socklen_t * <i>addr_len</i>, void * <i>user_data</i>)</b></dt> 
<dd>Receives data from remote socket endpoint, if available. If the <i>addr</i> parameter is not NULL and the connection protocol provides the source address, the callback should fill this in. See <b><a href="/docs/linux/man/2-recvfrom/">recvfrom</a>(2)</b>  </dd> 
<dt><b>ares_ssize_t (*<i>asendv</i>)(ares_socket_t <i>fd</i>, const struct iovec * <i>data</i>, int <i>len</i>, void * <i>user_data</i>)</b></dt> 
<dd>Send data, as provided by the iovec array <i>data</i>, to the socket endpoint. See <b><a href="/docs/linux/man/2-writev/">writev</a>(2)</b></dd>
</dl> 
<p>The <b>ares_set_socket_functions(3)</b> struct provided is not copied but directly referenced, and must thus remain valid through out the channels and any created socket's lifetime. However, the <b>ares_set_socket_functions_ex(3)</b> struct is duplicated and does not need to survive past the call to the function.</p>
 <h2>AVAILABILITY</h2>
<p>ares_socket_functions added in c-ares 1.13.0, ares_socket_functions_ex added in c-ares 1.34.0</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ares_init_options/">ares_init_options</a></b>(3), <b><a href="/docs/linux/man/2-socket/">socket</a></b>(2), <b><a href="/docs/linux/man/2-close/">close</a></b>(2), <b><a href="/docs/linux/man/2-connect/">connect</a></b>(2), <b><a href="/docs/linux/man/2-recvfrom/">recvfrom</a></b>(2), <b><a href="/docs/linux/man/2-sendto/">sendto</a></b>(2), <b><a href="/docs/linux/man/2-bind/">bind</a></b>(2), <b><a href="/docs/linux/man/2-getsockname/">getsockname</a></b>(2), <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2), <b><a href="/docs/linux/man/2-writev/">writev</a></b>(2)</p>
