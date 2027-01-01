---
title: "coap_get_available_scheme_hint_bits(3)"
name: "coap_get_available_scheme_hint_bits"
section: "3"
letter: "c"
url: "/docs/linux/man/3-coap_get_available_scheme_hint_bits/"
description: "coap_get_available_scheme_hint_bits – Work with CoAP Socket Address Types"
---

<p>coap_address, coap_address_t, coap_address_init, coap_address_copy, coap_address_equals, coap_address_get_port, coap_address_set_port, coap_get_available_scheme_hint_bits, coap_addr_info_t, coap_resolve_address_info, coap_free_address_info, coap_sockaddr_un, coap_address_set_unix_domain, coap_host_is_unix_domain, coap_is_bcast, coap_is_mcast, coap_is_af_unix - Work with CoAP Socket Address Types</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;coap3/coap.h&gt;
struct coap_address_t;
struct coap_addr_info_t;
struct coap_sockaddr_un;
void coap_address_init(coap_address_t *addr);
void coap_address_copy(coap_address_t *dst, const coap_address_t *src);
int coap_address_equals(const coap_address_t *a, const coap_address_t *b);
uint16_t coap_address_get_port(const coap_address_t *addr);
void coap_address_set_port(coap_address_t *addr, uint16_t port);
uint32_t coap_get_available_scheme_hint_bits(int have_pki_psk, int ws_check, coap_proto_t use_unix_proto);
coap_addr_info_t *coap_resolve_address_info(const coap_str_const_t *address, uint16_t port, uint16_t secure_port, uint16_t ws_port, uint16_t ws_secure_port, int ai_hints_flags, int scheme_hint_bits, coap_resolve_type_t type);
void coap_free_address_info(coap_addr_info_t *info_list);
int coap_host_is_unix_domain(const coap_str_const_t *host);
int coap_address_set_unix_domain(coap_address_t *addr, const uint8_t *host, size_t host_len);
int coap_is_bcast(const coap_address_t *addr);
int coap_is_mcast(const coap_address_t *addr);
int coap_is_af_unix(const coap_address_t *addr);</code></pre><p>For specific (D)TLS library support, link with -lcoap-3-notls, -lcoap-3-gnutls, -lcoap-3-openssl, -lcoap-3-mbedtls, -lcoap-3-wolfssl or -lcoap-3-tinydtls. Otherwise, link with -lcoap-3 to get the default (D)TLS library support.</p><h2>DESCRIPTION</h2>
<p>This man page focuses on setting up CoAP endpoint address definitions.</p>
<p><b>Supported Socket Types</b></p>
<p>Libcoap supports 3 different socket types that can be used:</p>
 <pre>AF_INET  IPv4 IP addresses and ports
AF_INET6 IPv6 IP addresses and ports and can be dual IPv4/IPv6 stacked
AF_UNIX  Unix Domain using file path names</pre> <p>which are all handled by the <b>coap_address_t</b> structure.</p>
<p><b>Structure coap_address_t</b></p>
 <pre>/* Multi-purpose address abstraction */
typedef struct coap_address_t {
  socklen_t size;           /* size of addr */
  union {
    struct sockaddr         sa;
    struct sockaddr_in      sin;
    struct sockaddr_in6     sin6;
    struct coap_sockaddr_un cun; /* CoAP shortened special */
  } addr;
} coap_address_t;
which is used in the *coap_addr_info_t* structure as returned by
*coap_resolve_address_info()*.</pre> <p><b>Structure coap_addr_info_t</b></p>
 <pre>/* Resolved addresses information */
typedef struct coap_addr_info_t {
  struct coap_addr_info_t *next; /* Next entry in the chain */
  coap_uri_scheme_t scheme;      /* CoAP scheme to use */
  coap_proto_t proto;            /* CoAP protocol to use */
  coap_address_t addr;           /* The address to connect / bind to */
} coap_addr_info_t;</pre> <p><b>Structure coap_sockaddr_un</b></p>
 <pre>#define COAP_UNIX_PATH_MAX   (sizeof(struct sockaddr_in6) - sizeof(sa_family_t))
struct coap_sockaddr_un {
        sa_family_t sun_family; /* AF_UNIX */
        char sun_path[COAP_UNIX_PATH_MAX];   /* pathname max 26 with NUL byte */
};</pre> <p>The <b>coap_sockaddr_un</b> structure is modeled on the <b>sockaddr_un</b> structure (see <b><a href="/docs/linux/man/7-unix/">unix</a></b>(7)) but has a smaller sun_path so that the overall size of <b>coap_address_t</b> is not changed by its inclusion. COAP_UNIX_MAX_PATH includes the trailing zero terminator of a domain unix file name.</p>
<p><b>Enum coap_resolve_type_t</b></p>
 <pre>typedef enum coap_resolve_type_t {
  COAP_RESOLVE_TYPE_LOCAL,   /* local side of session */
  COAP_RESOLVE_TYPE_REMOTE,  /* remote side of session */
} coap_resolve_type_t;</pre> <p>Used when determining how to do an address lookup when calling <b>coap_resolve_address_info()</b>.</p> <h2>FUNCTIONS</h2>
<p><b>Function: coap_address_init()</b></p>
<p>The <b>coap_address_init</b>() function initializes <i>addr</i> for later use. In particular it sets the <i>size</i> variable and sets all other values to be 0.</p>
<p>It is then the responsibility of the application to set the address family in addr.sa.sa_family and then fill in the the appropriate union structure based on the address family before the coap_address_t <i>addr</i> is used.</p>
<p><b>Function: coap_address_copy()</b></p>
<p>The <b>coap_address_copy</b>() function copies the address <i>src</i> into <i>dst</i>.</p>
<p><b>Function: coap_address_equals()</b></p>
<p>The <b>coap_address_equals</b>() function checks whether the addresses <i>a</i> and <i>b</i> are identical.</p>
<p><b>Function: coap_address_get_port()</b></p>
<p>The <b>coap_address_get_port</b>() function gets the the port from <i>addr</i> if <i>addr</i> is AF_INET or AF_INET6.</p>
<p><b>Function: coap_address_set_port()</b></p>
<p>The <b>coap_address_set_port</b>() function sets the the <i>port</i> in <i>addr</i> if <i>addr</i> is AF_INET or AF_INET6.</p>
<p><b>Function: coap_get_available_scheme_hint_bits()</b></p>
<p>The <b>coap_get_available_scheme_hint_bits</b>() function is used for servers to determine what coap schemes are supported in the underlying libcoap library. <i>have_pki_psk</i> can be set to 1 to check for (D)DTLS support, else 0. <i>ws_check</i> can be set to 1 to check for WebSockets support, else 0. <i>use_unix_proto</i>, if not set to COAP_PROTO_NONE, hints at the specific CoAP protocol to use over a Unix socket. The output is suitable for input for the <b>coap_address_resolve_info</b>()'s <i>scheme_hint_bits</i>.</p>
<p><b>Function: coap_resolve_address_info()</b></p>
<p>The <b>coap_resolve_address_info</b>() function resolves the address <i>address</i> into a set of one or more coap_addr_info_t structures. Depending on the scheme as abstracted from <i>scheme_hint_bits</i>, <i>port</i>, <i>secure_port</i>, <i>ws_port</i> (WebSockets) or <i>ws_secure_port</i> (WebSockets) is used to update the addr variable of coap_addr_info_t. If <i>port</i> (or <i>secure_port</i>) is 0, then the default port for the scheme is used if <i>type</i> is set to COAP_RESOLVE_TYPE_LOCAL. <i>ai_hints_flags</i> is used for the internally called <a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a>(3) function. <i>scheme_hint_bits</i> is a set of one or more COAP_URI_SCHEME_*<i>BIT or’d together. _scheme_hint_bits</i> can also (for servers) be the output from <b>coap_get_available_scheme_hint_bits</b>().</p>
<p>The returned set of coap_addr_info_t structures must be freed off by the caller using <b>coap_free_address_info</b>().</p>
<p><b>Function: coap_free_address_info()</b></p>
<p>The <b>coap_free_address_info</b>() function frees off all the <i>info_list</i> linked entries.</p>
<p><b>Function: coap_address_set_unix_domain()</b></p>
<p>The <b>coap_address_set_unix_domain</b>() function initializes <i>addr</i> and then populates <i>addr</i> with all the appropriate information for a Unix Domain Socket. The <i>host</i> information with length <i>host_len</i> abstracted from a CoAP URI is copied into <i>addr</i>'s <i>sun_path</i> translating any %2F encoding to /.</p>
<p><b>Function: coap_host_is_unix_domain()</b></p>
<p>The <b>coap_host_is_unix_domain</b>() function checks whether <i>host</i> is an an AF_UNIX file name (encoded using %2F to indicate a /).</p>
<p><b>Function: coap_is_mcast()</b></p>
<p>The <b>coap_is_mcast</b>() function checks whether <i>addr</i> is a multicast address.</p>
<p><b>Function: coap_is_bcast()</b></p>
<p>The <b>coap_is_mcast</b>() function checks whether <i>addr</i> is a broadcast address.</p>
<p><b>Function: coap_is_af_unix()</b></p>
<p>The <b>coap_is_mcast</b>() function checks whether <i>addr</i> is of the type AF_UNIX.</p> <h2>RETURN VALUES</h2>
<p><b>coap_address_equals</b>() returns 1 if the addresses are equal or 0 if not.</p>
<p><b>coap_address_get_port</b>() returns the port in network byte order.</p>
<p><b>coap_get_available_scheme_hint_bits</b>() returns a set of COAP_URI_SCHEME_*_BIT or’d together based on the supported libcoap functionality.</p>
<p><b>coap_resolve_address_info</b>() returns a linked list of addresses that can be used for session setup or NULL if there is a failure.</p>
<p><b>coap_address_set_unix_domain</b>() returns 1 on success or 0 on failure.</p>
<p><b>coap_host_is_unix_domain</b>() returns 1 if encoded unix path name or 0 if not.</p>
<p><b>coap_is_mcast</b>() returns 1 if address is multicast or 0 if not.</p>
<p><b>coap_is_bcast</b>() returns 1 if address is broadcast or 0 if not.</p>
<p><b>coap_is_af_unix</b>() returns 1 if address is of type AF_UNIX or 0 if not.</p> <h2>EXAMPLES</h2>
<p><b>Get client target address from uri</b></p>
 <pre>#include &lt;coap3/coap.h&gt;
static int
get_address(coap_uri_t *uri, coap_address_t *dst) {
  coap_addr_info_t *info_list;
  info_list = coap_resolve_address_info(&amp;uri-&gt;host, uri-&gt;port, uri-&gt;port,
                                        uri-&gt;port, uri-&gt;port,0,
                                        1 &lt;&lt; uri-&gt;scheme, COAP_RESOLVE_TYPE_LOCAL);
  if (info_list == NULL)
    return 0;
  memcpy(dst, &amp;info_list-&gt;addr, sizeof(*dst));
  coap_free_address_info(info_list);
  return 1;
}</pre> <h2>SEE ALSO</h2>
<p><b>coap_endpoint_client</b>(3), <b>coap_endpoint_server</b>(3) and <b>coap_uri</b>(3)</p> <h2>FURTHER INFORMATION</h2>
<p>See</p>
<p>&quot;RFC7252: The Constrained Application Protocol (CoAP)&quot;</p>
<p>for further information.</p> <h2>BUGS</h2>
<p>Please raise an issue on GitHub at https://github.com/obgm/libcoap/issues to report any bugs.</p>
<p>Please raise a Pull Request at https://github.com/obgm/libcoap/pulls for any fixes.</p> <h2>AUTHORS</h2>
<p>The libcoap project &lt;libcoap-developers@lists.sourceforge.net&gt;</p>
