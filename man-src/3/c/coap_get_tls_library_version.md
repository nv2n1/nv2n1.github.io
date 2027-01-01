---
title: "coap_get_tls_library_version(3)"
name: "coap_get_tls_library_version"
section: "3"
letter: "c"
url: "/docs/linux/man/3-coap_get_tls_library_version/"
description: "coap_tls_library, coap_get_tls_library_version, coap_string_tls_support, coap_string_tls_version, coap_show_tls_version, coap_tls_engine_configure, coap_tls_engine_remove – Work with CoAP TLS libraries"
---

<p>coap_tls_library, coap_get_tls_library_version, coap_string_tls_support, coap_string_tls_version, coap_show_tls_version, coap_tls_engine_configure, coap_tls_engine_remove – Work with CoAP TLS libraries</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;coap3/coap.h&gt;
coap_tls_version_t *coap_get_tls_library_version(void);
char *coap_string_tls_support(char *buffer, size_t bufsize);
char *coap_string_tls_version(char *buffer, size_t bufsize);
void coap_show_tls_version(coap_log_t level);
int coap_tls_engine_configure(coap_str_const_t *conf_mem);
int coap_tls_engine_remove(void);</code></pre><p>For specific (D)TLS library support, link with -lcoap-3-notls, -lcoap-3-gnutls, -lcoap-3-openssl, -lcoap-3-mbedtls, -lcoap-3-wolfssl or -lcoap-3-tinydtls. Otherwise, link with -lcoap-3 to get the default (D)TLS library support.</p><h2>DESCRIPTION</h2>
<p>When the libcoap library was built, it will have been compiled using a specific TLS implementation type (e.g. OpenSSL, GnuTLS, Mbed TLS, wolfSSL, TinyDTLS or noTLS). When the libcoap library is linked into an application, it is possible that the application needs to dynamically determine whether DTLS or TLS is supported, what type of TLS implementation libcoap was compiled with, as well as detect what is the version of the currently loaded TLS library is.</p>
<p><b>NOTE:</b> If OpenSSL is being used, then the minimum OpenSSL library version is 1.1.0.</p>
<p><b>NOTE:</b> If GnuTLS is being used, then the minimum GnuTLS library version is 3.3.0.</p>
<p><b>NOTE:</b> If GnuTLS is going to interoperate with TinyDTLS, then a minimum revision of GnuTLS 3.5.5 which supports CCM algorithms is required by TinyDTLS as TinyDTLS currently only supports CCM.</p>
<p>Network traffic can be encrypted or un-encrypted with libcoap - how to set this up is described in <b>coap_context</b>(3).</p>
<p>Due to the nature of TLS, there can be Callbacks that are invoked as the TLS session negotiates encryption algorithms, encryption keys etc. Where possible, by default, the CoAP layer handles all this automatically. However, there is the flexibility of the Callbacks for imposing additional security checks etc. when PKI is being used. These callbacks need to need to match the TLS implementation type.</p> <h2>FUNCTIONS</h2>
<p><b>Function: coap_get_tls_library_version()</b></p>
<p>The <b>coap_get_tls_library_version</b>() function returns the TLS implementation type and library version in a coap_tls_version_t* structure.</p>
 <pre>typedef enum coap_tls_library_t {
  COAP_TLS_LIBRARY_NOTLS = 0, /* No DTLS library */
  COAP_TLS_LIBRARY_TINYDTLS,  /* Using TinyDTLS library */
  COAP_TLS_LIBRARY_OPENSSL,   /* Using OpenSSL library */
  COAP_TLS_LIBRARY_GNUTLS,    /* Using GnuTLS library */
  COAP_TLS_LIBRARY_MBEDTLS,   /* Using Mbed TLS library */
  COAP_TLS_LIBRARY_WOLFSSL,   /* Using wolfSSL library */
} coap_tls_library_t;
typedef struct coap_tls_version_t {
  uint64_t version;        /* (D)TLS runtime Library Version */
  coap_tls_library_t type; /* Library type. One of COAP_TLS_LIBRARY_* */
  uint64_t built_version;  /* (D)TLS Built against Library Version */
}</pre> <p><b>Function: coap_string_tls_support()</b></p>
<p>The <b>coap_string_tls_support</b>() function is used to update the provided buffer with ascii readable information about what type of PSK, PKI etc. keys the current (D)TLS library supports. <i>buffer</i> defines the buffer to provide the information and <i>bufsize</i> is the size of <i>buffer</i>.</p>
<p><b>Function: coap_string_tls_version()</b></p>
<p>The <b>coap_string_tls_version</b>() function is used to update the provided buffer with information about the current (D)TLS library that libcoap was built against, as well as the current linked version of the (D)TLS library. <i>buffer</i> defines the buffer to provide the information and <i>bufsize</i> is the size of <i>buffer</i>.</p>
<p><b>Function: coap_show_tls_version()</b></p>
<p>The <b>coap_show_tls_version</b>() function is used log information about the current (D)TLS library that libcoap was built against, as well as the current linked version of the (D)TLS library. <i>level</i> defines the minimum logging level for this information to be output using coap_log().</p>
<p><b>Function: coap_tls_engine_configure()</b></p>
<p>The <b>coap_tls_engine_configure</b>() function is used to configure a TLS ENGINE (currently only OpenSSL). It parses the provided configuration in <i>conf_mem</i> and initializes the ENGINE appropriately. The format of the parameters is documented in <b>coap-tls-engine-conf</b>(5).</p>
<p><b>Function: coap_tls_engine_remove()</b></p>
<p>The <b>coap_tls_engine_remove</b>() function removes a previously configured TLS ENGINE. This function is called when coap_free_context() is called.</p> <h2>RETURN VALUES</h2>
<p><b>coap_get_tls_library_version</b>() returns the TLS implementation type and library version in a coap_tls_version_t* structure.</p>
<p><b>coap_string_tls_version</b>() and <b>coap_string_tls_support</b>() return a pointer to the provided buffer.</p>
<p><b>coap_tls_engine_configure</b>() returns 1 if the TLS ENGINE was successfully configured, otherwise 0.</p>
<p><b>coap_tls_engine_remove</b>() returns 1 if the TLS ENGINE was successfully removed, otherwise 0.</p> <h2>EXAMPLES</h2>
<p>*CoAP Server DTLS PKI Setup with OpenSSL Engine *</p>
 <pre>#include &lt;coap3/coap.h&gt;
#define ENGINE_CONFIG \
  &quot;engine:pkcs11\n&quot; \
  &quot;enable-methods:0xffff\n&quot; \
  &quot;post-cmd:PIN:1234\n&quot;
/*
 * Set up PKI encryption information
 */
static coap_context_t *
setup_server_context_pki(const char *public_cert_file,
                         const char *private_key,
                         const char *ca_file) {
  coap_endpoint_t *endpoint;
  coap_address_t listen_addr;
  coap_dtls_pki_t dtls_pki;
  coap_context_t *context;
  coap_str_const_t *engine_conf = coap_make_str_const(ENGINE_CONFIG);
  /* See coap_supported(3) */
  if (!coap_dtls_is_supported())
    return NULL;
  context = coap_new_context(NULL);
  if (!context)
    return NULL;
  /* See coap_block(3) */
  coap_context_set_block_mode(context,
                              COAP_BLOCK_USE_LIBCOAP | COAP_BLOCK_SINGLE_BODY);
  /* To get full logging of any issues here, you need to
   *
   * coap_set_log_level(COAP_LOG_DEBUG);
   * coap_set_dtls_log_level(COAP_LOG_DEBUG);
   */
  if (!coap_tls_engine_configure(engine_conf))
    return NULL;
  memset(&amp;dtls_pki, 0, sizeof(dtls_pki));
  /* see coap_encryption(3) */
  dtls_pki.version                 = COAP_DTLS_PKI_SETUP_VERSION;
  dtls_pki.verify_peer_cert        = 1;
  dtls_pki.check_common_ca         = 1;
  dtls_pki.allow_self_signed       = 1;
  dtls_pki.allow_expired_certs     = 1;
  dtls_pki.cert_chain_validation   = 1;
  dtls_pki.cert_chain_verify_depth = 1;
  dtls_pki.check_cert_revocation   = 1;
  dtls_pki.allow_no_crl            = 1;
  dtls_pki.allow_expired_crl       = 1;
  dtls_pki.pki_key.key_type                      = COAP_PKI_KEY_DEFINE;
  dtls_pki.pki_key.key.define.ca.s_byte          = ca_file;
  dtls_pki.pki_key.key.define.public_cert.s_byte = public_cert_file;
  dtls_pki.pki_key.key.define.private_key.s_byte = private_key;
  dtls_pki.pki_key.key.define.public_cert_def    = COAP_PKI_KEY_DEF_PEM;
  dtls_pki.pki_key.key.define.private_key_def    = COAP_PKI_KEY_DEF_ENGINE;
  dtls_pki.pki_key.key.define.ca_def             = COAP_PKI_KEY_DEF_PEM;
  if (coap_context_set_pki(context, &amp;dtls_pki)) {
    coap_free_context(context);
    return NULL;
  }
  /* See coap_address(3) */
  coap_address_init(&amp;listen_addr);
  listen_addr.addr.sa.sa_family = AF_INET;
  listen_addr.addr.sin.sin_port = htons(5684);
  endpoint = coap_new_endpoint(context, &amp;listen_addr, COAP_PROTO_DTLS);
  if (!endpoint) {
    coap_free_context(context);
    return NULL;
  }
  /* Initialize resources - See coap_resource(3) init_resources() example */
  return context;
}</pre> <h2>SEE ALSO</h2>
<p><b>coap_encryption</b>(3) and <b>coap_supported</b>(3)</p> <h2>FURTHER INFORMATION</h2>
<p>See</p>
<p>&quot;RFC7252: The Constrained Application Protocol (CoAP)&quot;</p>
<p>&quot;RFC8323: CoAP (Constrained Application Protocol) over TCP, TLS, and WebSockets&quot;</p>
<p>for further information.</p> <h2>BUGS</h2>
<p>Please raise an issue on GitHub at https://github.com/obgm/libcoap/issues to report any bugs.</p>
<p>Please raise a Pull Request at https://github.com/obgm/libcoap/pulls for any fixes.</p> <h2>AUTHORS</h2>
<p>The libcoap project &lt;libcoap-developers@lists.sourceforge.net&gt;</p>
