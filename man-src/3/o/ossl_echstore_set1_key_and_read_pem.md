---
title: "OSSL_ECHSTORE_set1_key_and_read_pem(3)"
name: "ossl_echstore_set1_key_and_read_pem"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ossl_echstore_set1_key_and_read_pem/"
description: "SSL_set1_echstore, OSSL_ECHSTORE_new, OSSL_ECHSTORE_free, OSSL_ECHSTORE_new_config, OSSL_ECHSTORE_write_pem, OSSL_ECHSTORE_read_echconfiglist, OSSL_ECHSTORE_get1_info, OSSL_ECHSTORE_downselect, OSSL_ECHSTORE_set1_key_and_read_pem, OSSL_ECHSTORE_read_pem, OSSL_ECHSTORE_num_entries, OSSL_ECHSTORE_num_keys, OSSL_ECHSTORE_flush_keys, SSL_CTX_set1_echstore, SSL_CTX_get1_echstore, SSL_get1_echstore, SSL_ech_set1_server_names, SSL_ech_set1_outer_server_name, SSL_ech_set1_outer_alpn_protos, SSL_ech_get1_status, SSL_ech_set1_grease_suite, SSL_ech_set_grease_type, SSL_ech_set_callback, SSL_ech_get1_retry_config, SSL_CTX_ech_set1_outer_alpn_protos, SSL_CTX_ech_set_callback,SSL_set1_ech_config_list – Encrypted Client Hello (ECH) functions"
---

<p>SSL_set1_echstore, OSSL_ECHSTORE_new, OSSL_ECHSTORE_free, OSSL_ECHSTORE_new_config, OSSL_ECHSTORE_write_pem, OSSL_ECHSTORE_read_echconfiglist, OSSL_ECHSTORE_get1_info, OSSL_ECHSTORE_downselect, OSSL_ECHSTORE_set1_key_and_read_pem, OSSL_ECHSTORE_read_pem, OSSL_ECHSTORE_num_entries, OSSL_ECHSTORE_num_keys, OSSL_ECHSTORE_flush_keys, SSL_CTX_set1_echstore, SSL_CTX_get1_echstore, SSL_get1_echstore, SSL_ech_set1_server_names, SSL_ech_set1_outer_server_name, SSL_ech_set1_outer_alpn_protos, SSL_ech_get1_status, SSL_ech_set1_grease_suite, SSL_ech_set_grease_type, SSL_ech_set_callback, SSL_ech_get1_retry_config, SSL_CTX_ech_set1_outer_alpn_protos, SSL_CTX_ech_set_callback,SSL_set1_ech_config_list - Encrypted Client Hello (ECH) functions</p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;openssl/ech.h&gt;
  OSSL_ECHSTORE *OSSL_ECHSTORE_new(OSSL_LIB_CTX *libctx, const char *propq);
  void OSSL_ECHSTORE_free(OSSL_ECHSTORE *es);
  int OSSL_ECHSTORE_new_config(OSSL_ECHSTORE *es,
                               uint16_t echversion, uint16_t max_name_length,
                               const char *public_name, OSSL_HPKE_SUITE suite);
  int OSSL_ECHSTORE_write_pem(OSSL_ECHSTORE *es, int index, BIO *out);
  int OSSL_ECHSTORE_read_echconfiglist(OSSL_ECHSTORE *es, BIO *in);
  int OSSL_ECHSTORE_get1_info(OSSL_ECHSTORE *es, int index, time_t *loaded_secs,
                              char **public_name, char **echconfig,
                              int *has_private, int *for_retry);
  int OSSL_ECHSTORE_downselect(OSSL_ECHSTORE *es, int index);
  int OSSL_ECHSTORE_set1_key_and_read_pem(OSSL_ECHSTORE *es, EVP_PKEY *priv,
                                          BIO *in, int for_retry);
  int OSSL_ECHSTORE_read_pem(OSSL_ECHSTORE *es, BIO *in, int for_retry);
  int OSSL_ECHSTORE_num_entries(OSSL_ECHSTORE *es, int *numentries);
  int OSSL_ECHSTORE_num_keys(OSSL_ECHSTORE *es, int *numkeys);
  int OSSL_ECHSTORE_flush_keys(OSSL_ECHSTORE *es, time_t age);
  int SSL_CTX_set1_echstore(SSL_CTX *ctx, OSSL_ECHSTORE *es);
  int SSL_set1_echstore(SSL *s, OSSL_ECHSTORE *es);
  OSSL_ECHSTORE *SSL_CTX_get1_echstore(const SSL_CTX *ctx);
  OSSL_ECHSTORE *SSL_get1_echstore(const SSL *s);
  int SSL_ech_set1_server_names(SSL *s, const char *inner_name,
                                const char *outer_name, int no_outer);
  int SSL_ech_set1_outer_server_name(SSL *s, const char *outer_name, int no_outer);
  int SSL_ech_set1_outer_alpn_protos(SSL *s, const unsigned char *protos,
                                     const size_t protos_len);
  int SSL_ech_get1_status(SSL *s, char **inner_sni, char **outer_sni);
  int SSL_ech_set1_grease_suite(SSL *s, const char *suite);
  int SSL_ech_set_grease_type(SSL *s, uint16_t type);
  void SSL_ech_set_callback(SSL *s, SSL_ech_cb_func f);
  int SSL_ech_get1_retry_config(SSL *s, unsigned char **ec, size_t *eclen);
  void SSL_CTX_ech_set_callback(SSL_CTX *ctx, SSL_ech_cb_func f);
  int SSL_CTX_ech_set1_outer_alpn_protos(SSL_CTX *ctx,
                                         const unsigned char *protos,
                                         const size_t protos_len);
  int SSL_set1_ech_config_list(SSL *ssl, const uint8_t *ecl, size_t ecl_len);</code></pre><h2>DESCRIPTION</h2>
<p>The Encrypted Client Hello (ECH) APIs described here are built around the concept of an <b>OSSL_ECHSTORE</b> which contains ECH configuration information relevant for an <b>SSL_CTX</b> or <b>SSL</b> connection.</p>
<p>This release only supports ECH shared-mode and has no support for ECH split-mode.</p> <h3>OSSL_ECHSTORE APIs</h3>
<p>The externally opaque type <b>OSSL_ECHSTORE</b> allows applications to create and manage ECHConfigList values, ECH private keys and associated meta-data. The external APIs using <b>OSSL_ECHSTORE</b> are:</p>
<p><b>OSSL_ECHSTORE_new()</b> and <b>OSSL_ECHSTORE_free()</b> create and free the internal storage required.</p>
<p><b>OSSL_ECHSTORE_new_config()</b> allows the caller to create a new private key value and a related &quot;singleton&quot; ECHConfigList structure. (&quot;Singleton&quot; meaning the ECHConfigList only contains one public key.) The <i>echversion</i> is the ECHConfig version to use, which is typically <b>OSSL_ECH_CURRENT_VERSION</b> with a value of 0xfe0d. The <i>max_name_length</i> specifies the maximum known DNS name length that will be present in an ECH extension (if known) and is used for ECH padding but should typically be zero, to indicate no known maximum. The <i>public_name</i> is the DNS name to use in the ECHConfig <i>public_name</i> field, and the <i>suite</i> specifies the <b>OSSL_HPKE_suite</b> to use (see <b>OSSL_HPKE_CTX_new</b>(3) for details.)</p>
<p><b>OSSL_ECHSTORE_write_pem()</b> allows the caller to produce an ECH PEM data structure (conforming to the ECH PEM file format) from the <b>OSSL_ECHSTORE</b> entry identified by the <i>index</i>. (An <i>index</i> of <b>OSSL_ECHSTORE_LAST</b> will select the last entry. An <i>index</i> of <b>OSSL_ECHSTORE_ALL</b> will output all public values, and no private values, otherwise the <i>index</i> selects a specific entry with zero selecting the first entry.) The output will be written to the <i>out</i> <b>BIO</b>.</p>
<p>The <b>OSSL_ECHSTORE</b> APIs above will typically be used via the &quot;openssl ech&quot; command line tool.</p>
<p><b>OSSL_ECHSTORE_read_echconfiglist()</b> reads from the <i>in</i> <b>BIO</b> and parses a base64-encoded ECHConfigList value normally found in the &quot;ech=&quot; SvcParamKey present in an SVCB or HTTPS RR retrieved from the DNS. The resulting set of ECHConfig values, are associated with the <i>es</i> store, and can then be associated with an <b>SSL_CTX</b> or <b>SSL</b> structure for TLS client connections.</p>
<p>Input <b>BIO</b> values (such a <i>in</i> above) must not use unterminated <b>BIO</b>'s.</p>
<p><b>OSSL_ECHSTORE_get1_info()</b> queries the store provided by <i>es</i> and finds the entry within the store specified by <i>index</i>. The number of seconds since that entry was first generated or loaded/decoded is stored in <i>loaded_secs</i>, and the related public name is stored in <i>*public_name</i>. This function also outputs a string useful for logging or display (as described in the &quot;String form of ECHConfig&quot; section) and stores that in <i>*echconfig</i>. It is the callers responsibility to free the strings returned in <i>public_name</i> and <i>echconfig</i> after they have been returned. If the specified entry has a private key associated with it then <i>has_private</i> will be set to 1, otherwise it will be set to 0. Similarly if the ECHConfig for this entry will be included in &quot;retry-configs&quot; then the <i>for_retry</i> will be set to 1 or zero if that ECHConfig will not be included in retry-configs.</p>
<p>The ECH fallback scheme involving retry-configs is described in Section 6.1.1 of RFC 9849.</p>
<p><b>OSSL_ECHSTORE_downselect()</b> provides the caller a way to select one particular ECHConfig value based on the zero-based <i>index</i> from those stored in the <i>es</i>, discarding the rest. This can be used by a client (via <b>openssl-ech</b>(1) and <b>openssl-s_client</b>(1) or equivalent) to pick a specific ECHConfig to use in a TLS connection.</p>
<p><b>OSSL_ECHSTORE_set1_key_and_read_pem()</b> and <b>OSSL_ECHSTORE_read_pem()</b> can be used to load a private key value and associated ECHConfigList from the <b>BIO</b> <i>in</i> into an <b>OSSL_ECHSTORE</b> structure. The former function pairs a previously-loaded private key (in <b>EVP_PKEY</b> format) with an associated base64-encoded ECHConfigList in the <i>in</i> <b>BIO</b>. The latter function reads both from an ECH PEM file. Those can be used (by servers) to enable ECH for an <b>SSL_CTX</b> or <b>SSL</b> connection. In addition to loading those values, the application can also indicate via <i>for_retry</i> which ECHConfig values are to be included in the <i>retry_configs</i> fallback scheme defined by the ECH protocol.</p>
<p>An ECH PEM file may contain a private key and an ECHConfigList with more than one ECHConfig, for example if different public keys, <i>public_name</i> values, or AEAD/KDF settings are to be supported. When such a file is read, the resulting <b>OSSL_ECHSTORE</b> will contain one entry for each ECHConfig in the ECHConfigList, so will be presented to applications as a set of &quot;singleton&quot; ECHConfig values, with the private key associated with each matching public key value.</p>
<p><b>OSSL_ECHSTORE_num_entries()</b> and <b>OSSL_ECHSTORE_num_keys()</b> allow an application to see how many ECH configs (in <i>numentries</i>) and private keys (in <i>numkeys</i>) are present in the <i>es</i> <b>OSSL_ECHSTORE</b> store.</p>
<p><b>OSSL_ECHSTORE_flush_keys()</b> allows a server to flush keys from <i>es</i> that were loaded more than <i>age</i> seconds ago. The general model is that a server can maintain an <b>OSSL_ECHSTORE</b> into which it periodically loads the &quot;latest&quot; set of keys, e.g. hourly, and also discards the keys that are too old, e.g. more than 3 hours old. This allows for more robust private key management even if public key distribution suffers temporary failures.</p>
<p><b>SSL_CTX_set1_echstore()</b> and <b>SSL_set1_echstore()</b> allow clients and servers to associate <i>es</i> (an <b>OSSL_ECHSTORE</b>) with an <b>SSL_CTX</b> or <b>SSL</b> structure. ECH will be enabled for the relevant <b>SSL_CTX</b> or <b>SSL</b> connection when these functions succeed. Any previously associated <b>OSSL_ECHSTORE</b> will be freed via <b>OSSL_ECHSTORE_free()</b>. Internally, <b>OSSL_ECHSTORE</b> values within an <b>SSL_CTX</b> or <b>SSL</b> connection are deep-copied, and are not refcounted.</p>
<p><b>SSL_CTX_get1_echstore()</b> and <b>SSL_get1_echstore()</b> provide access to the <b>OSSL_ECHSTORE</b> associated with an <b>SSL_CTX</b> or <b>SSL</b> connection. The returned <b>OSSL_ECHSTORE</b> can be modified and then re-associated with an <b>SSL_CTX</b> or <b>SSL</b> connection.</p> <h3>Client ECH Controls</h3>
<p><b>SSL_set1_ech_config_list()</b> allows clients to setup ECH by associating an ECHConfigList, <i>ecl</i> with an <b>SSL</b> connection <i>s</i>. This is compatible with current BoringSSL APIs, allowing for smaller code changes for clients that support OpenSSL or BoringSSL. Note that the input <i>ecl</i> here for OpenSSL can be either base64 or binary encoded, but for BoringSSL it must be binary encoded.</p>
<p><b>SSL_ech_set1_server_names()</b> and <b>SSL_ech_set1_outer_server_name()</b> allow clients to more directly control the values to be used for inner and outer Server Name Indication (SNI) values for an <b>SSL</b> connection, <i>s</i>. The <i>inner_name</i> provided will be used as with <b>SSL_set_tlsext_host_name</b>(3) to populate the SNI value for the inner ClientHello. The <i>outer_name</i>, if non-NULL, can over-ride the public_name field of the ECHConfig used for the connection. The <i>no_outer</i> input allows a client to emit an outer ClientHello with no SNI at all. Providing a NULL for the <i>outer_name</i> means to send the <i>public_name</i> provided from the ECHConfigList unless the <i>no_outer</i> provided has the value 1.</p>
<p>If a client has called <b>SSL_CTX_set_alpn_protos</b>(3) or <b>SSL_set_alpn_protos</b>(3) then the ALPN value will be the same in the inner and outer ClientHello messages. <b>SSL_ech_set1_outer_alpn_protos()</b> and <b>SSL_CTX_ech_set1_outer_alpn_protos()</b> allow clients to set a specific value for the ALPN sent in the outer ClientHello of the <b>SSL</b> connection, <i>s</i>. The <i>protos</i> and <i>protos_len</i> inputs must be provided as for <b>SSL_set_alpn_protos</b>(3).</p>
<p>If a client attempts ECH but that fails, or sends an ECH-GREASE'd ClientHello, to an ECH-supporting server, then that server may return a set of ECH retry-config values that the client could choose to use in a subsequent connection. The client can detect this situation if <b>SSL_ech_get1_status()</b> for the <b>SSL</b> connection <i>s</i>, returns a status of <b>SSL_ECH_STATUS_GREASE_ECH</b>, and can then access the ECH retry config values via <b>SSL_ech_get1_retry_config()</b> where the <i>ec</i> value returned will contain a binary-encoded ECHConfigList of length <i>eclen</i>.</p>
<p>If a client makes a real attempt at ECH that fails then the server can also return retry config values, and those can be used if they were authenticated under the outer SNI used for the session. In this case the TLS session fails returning the error <b>SSL_R_ECH_REQUIRED</b>, and the ECH status of <b>SSL_ECH_STATUS_FAILED_ECH</b> indicates that retry config values can be accessed using <b>SSL_ech_get1_retry_config()</b>. The application can then choose to use those in a subsequent attempt to establish a TLS session with the server. If the TLS session fails for some other reason (e.g. a bad server Finished message), then the retry config values will not be returned to the application.</p>
<p>&quot;GREASEing&quot; (defined in RFC8701) is a mechanism intended to discourage protocol ossification that can be used for ECH.</p>
<p><b>SSL_ech_set1_grease_suite()</b> allows a client to GREASE ECH for the <b>SSL</b> connection <i>s</i>, using a specific <b>OSSL_HPKE_SUITE</b> as the value for <i>suite</i> (see <b>OSSL_HPKE_get_grease_value</b>(3)). <b>SSL_ech_set_grease_type()</b> allows a client to add a GREASE'd ECH for the <b>SSL</b> connection <i>s</i>, using the specified ClientHello extension number <i>type</i>.</p>
<p>Clients and servers can query the status of ECH for a <b>SSL</b> connection <i>s</i>, using the <b>SSL_ech_get1_status()</b> function. As SNI handling is core to ECH this will also return the <i>inner_sni</i> and <i>outer_sni</i> values to be used or that were used as well as a status code as the return value. These name values must be freed by the caller. The various status values returned by this function are as described in &quot;Constants&quot;.</p> <h3>Callback Functions</h3>
<p>Applications can set a callback function that will be called when the outcome from an attempt at ECH has been determined. On the server, that happens early, as part of construction of the ServerHello message. On the client, the callback will happen after the SeverHello has been processed. In the event of HelloRetryRequest, the callback will only be triggered when processing the second ServerHello. The callback function will be triggered even if the client is only GREASEing.</p>
<p>The callback function prototype is:</p>

<pre>  typedef unsigned int (*SSL_ech_cb_func)(SSL *s, const char *str);
</pre>
<p>To set a callback function for the <b>SSL</b> connection <i>s</i>, use <b>SSL_ech_set_callback()</b> or <b>SSL_CTX_ech_set_callback()</b> for a <b>SSL_CTX</b> <i>ctx</i> - the <i>f</i> input should match the above prototype.</p>
<p>When the callback function is called, the <i>str</i> will point at a string intended for logging describing the state of ECH processing. Applications should not attempt to parse that string as the value depends on compile time settings, local configuration and the specific processing that happened prior to the callback. Applications that need to branch based on the outcome of ECH processing should instead make a call to <b>SSL_ech_get1_status()</b> from within their callback function.</p>
<p>An example string <i>str</i> as seen on a client might be:</p>

<pre> ech_attempted=1
 ech_attempted_type=0xfe0d
 ech_atttempted_cid=0x5d
 ech_done=1
 ech_grease=0
 ech_returned_len=0
 ech_backend=0
 ech_success=1
 2 ECHConfig values loaded
 cfg(0): [fe0d,5d,cover.defo.ie,[0020,0001,0001],190984309c1a24cb944c005eb79d9c72ca9a4a979194b553dfd0bffc6b5c152d,00,00]
 cfg(1): [fe0d,fd,cover.defo.ie,[0020,0001,0001],46dd4e2c81bb15ef9d194c99b86983844e2a1387e4fb7e7d3b8d368c8e1b4d2a,00,00]
</pre> <h3>Constants</h3>
<p>Some externally visible limits:</p>
<dl> 
<dt><b>OSSL_ECH_MAX_PAYLOAD_LEN</b> 1500, maximum length of an ECH ciphertext to en/decode</dt> 
 
<dt><b>OSSL_ECH_MIN_ECHCONFIG_LEN</b> 32, minimum length of an encoded ECHConfig</dt> 
 
<dt><b>OSSL_ECH_MAX_ECHCONFIG_LEN</b> 1500, maximum length of an encoded ECHConfig</dt> 
 
<dt><b>OSSL_ECH_MAX_ECHCONFIGEXT_LEN</b> 512, maximum length of an ECHConfig extension</dt> 
 
<dt><b>OSSL_ECH_MAX_MAXNAMELEN</b> 255, maximum for ECHConfig max name length</dt> 
 
<dt><b>OSSL_ECH_MAX_PUBLICNAME</b> 255, maximum length of an ECHConfig public name</dt> 
 
<dt><b>OSSL_ECH_MAX_ALPN_LEN</b> 255, maximum overall length of an ALPN</dt> 
 
<dt><b>OSSL_ECH_OUTERS_MAX</b> 20, maximum number of extensions compressed via outer-exts</dt> 
 
<dt><b>OSSL_ECH_ALLEXTS_MAX</b> 32, maximum total number of extensions allowed</dt> 

</dl>
<p>ECH version - the only supported version is 0xfe0d currently.</p>
<dl> 
<dt><b>OSSL_ECH_RFC9849_VERSION</b> 0xfe0d, official ECHConfig version</dt> 
 
<dt><b>OSSL_ECH_CURRENT_VERSION</b> OSSL_ECH_RFC9849_VERSION</dt> 

</dl>
<p>Values for <i>for_retry</i></p>
<dl> 
<dt><b>SSL_ECH_USE_FOR_RETRY</b> 1. use corresponding ECHConfig values</dt> 
 
<dt><b>SSL_ECH_NOT_FOR_RETRY</b> 0. don't use corresponding ECHConfig values</dt> 

</dl>
<p>Indexing an OSSL_ECHSTORE</p>
<dl> 
<dt><b>OSSL_ECHSTORE_LAST</b>, -1 select the last entry in the store</dt> 
 
<dt><b>OSSL_ECHSTORE_ALL</b>, -2 select all entries in the store, e.g. to print public values</dt> 

</dl> <h3>String form of ECHConfig</h3>
<p><b>OSSL_ECHSTORE_get1_info()</b> returns the string form of the ECH public name plus a string describing the content of the ECHConfig for example:</p>

<pre> [fe0d,4d,example.com,[0020,0001,0002],c103d20dddce9b4445829bf01f5b533b728bfa0ebe3a97da33574bc096bb846e,00,00]
</pre>
<p>In the order presented in the example above, the <i>version</i> is 0xfe0d, the <i>config_id</i> is 0x4d, the <i>public_name</i> is &quot;example.com&quot;, there is one ciphersuite with a <i>kem-id</i> of 0x20, <i>kdf-id</i> is 0x01 and <i>aead-id</i> is 0x02; the <i>public_key</i> is the hexadecimal string &quot;c1...6e&quot;, the <i>max-name-length</i> is 0x00 and the <i>extensions</i> length is 0x00 as no ECHConfig extensions are present.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_set1_echstore()</b>, <b>SSL_set1_ech_config_list()</b>, <b>OSSL_ECHSTORE_new_config()</b>, <b>OSSL_ECHSTORE_write_pem()</b>, <b>OSSL_ECHSTORE_read_echconfiglist()</b>, <b>OSSL_ECHSTORE_get1_info()</b>, <b>OSSL_ECHSTORE_downselect()</b>, <b>OSSL_ECHSTORE_set1_key_and_read_pem()</b>, <b>OSSL_ECHSTORE_read_pem()</b>, <b>OSSL_ECHSTORE_num_keys()</b>, <b>OSSL_ECHSTORE_num_entries()</b>, <b>OSSL_ECHSTORE_flush_keys()</b>, <b>SSL_CTX_set1_echstore()</b>, <b>SSL_ech_set_server_names()</b>, <b>SSL_ech_set_outer_server_name()</b>, <b>SSL_ech_set_outer_alpn_protos()</b>, <b>SSL_ech_set_grease_suite()</b>, <b>SSL_ech_set_grease_type()</b>, <b>SSL_ech_get_retry_config()</b> and <b>SSL_CTX_ech_set1_outer_alpn_protos()</b> all return zero on error and one on success.</p>
<p><b>SSL_ech_get1_status()</b> returns one of the following values:</p>
<dl> 
<dt><b>SSL_ECH_STATUS_BACKEND</b> 4, ECH backend: saw an ech_is_inner</dt> 
 
<dt><b>SSL_ECH_STATUS_GREASE_ECH</b> 3, GREASEd and got an ECH in return</dt> 
 
<dt><b>SSL_ECH_STATUS_GREASE</b> 2, ECH GREASE happened</dt> 
 
<dt><b>SSL_ECH_STATUS_SUCCESS</b> 1, Success</dt> 
 
<dt><b>SSL_ECH_STATUS_FAILED</b> 0, Some internal or protocol error</dt> 
 
<dt><b>SSL_ECH_STATUS_BAD_CALL</b> -100, Some in/out arguments were NULL</dt> 
 
<dt><b>SSL_ECH_STATUS_NOT_TRIED</b> -101, ECH wasn't attempted</dt> 
 
<dt><b>SSL_ECH_STATUS_BAD_NAME</b> -102, ECH ok but server or client cert bad</dt> 
 
<dt><b>SSL_ECH_STATUS_NOT_CONFIGURED</b> -103, ECH wasn't configured</dt> 
 
<dt><b>SSL_ECH_STATUS_FAILED_ECH</b> -105, We tried, failed and got an ECH, from a verified name</dt> 
 
<dt><b>SSL_ECH_STATUS_FAILED_ECH_BAD_NAME</b> -106, We tried, failed and got an ECH, from a bad name</dt> 

</dl>
<p><b>SSL_ech_set_callback()</b>, <b>SSL_CTX_ech_set_callback()</b>, <b>OSSL_ECHSTORE_free()</b> have no return value.</p>
<p><b>SSL_CTX_get1_echstore()</b>, <b>SSL_get1_echstore()</b> and <b>OSSL_ECHSTORE_new()</b> return a pointer to an <b>OSSL_ECHSTORE</b>.</p>
<p>Note that <b>SSL_CTX_ech_set1_outer_alpn_protos()</b> and <b>SSL_ech_set1_outer_alpn_protos()</b> return zero on error and 1 on success. This is in contrast to <b>SSL_CTX_set_alpn_protos</b>(3) and <b>SSL_set_alpn_protos</b>(3) which (unusually for OpenSSL) return 0 on success and 1 on error.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Encrypted ClientHello specification: &lt;https://datatracker.ietf.org/doc/rfc9849&gt;</dt> 
 
<dt>ECH PEM file format specification: &lt;https://datatracker.ietf.org/doc/rfc9934&gt;</dt> 
 
<dt>RFC8701: &lt;https://datatracker.ietf.org/doc/rfc8701&gt;</dt> 

</dl>
<p>ECH command line options are described in the manual pages for <b>openssl-s_client</b>(1), <b>openssl-s_server</b>(1) and <b>openssl-ech</b>(1).</p> <h2>HISTORY</h2>
<p>The functionality described here was added in OpenSSL 4.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2025-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
