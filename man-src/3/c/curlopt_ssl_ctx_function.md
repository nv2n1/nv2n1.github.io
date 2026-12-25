---
title: "curlopt_ssl_ctx_function(3)"
name: "curlopt_ssl_ctx_function"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_ssl_ctx_function/"
description: "curlopt_ssl_ctx_function – SSL context callback"
---

<p>CURLOPT_SSL_CTX_FUNCTION – SSL context callback</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode ssl_ctx_callback(CURL *curl, void *ssl_ctx, void *clientp);
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_SSL_CTX_FUNCTION,
                          ssl_ctx_callback);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to your callback function, which should match the prototype shown above.</p>
<p>This callback function gets called by libcurl immediately before the initialization of an SSL connection after having processed all other SSL related options to give a last chance to an application to modify the behavior of the SSL initialization. The <i>ssl_ctx</i> parameter is a pointer to the SSL library's <i>SSL_CTX</i> for OpenSSL or wolfSSL, a pointer to <i>mbedtls_ssl_config</i> for mbedTLS. If an error is returned from the callback no attempt to establish a connection is made and the perform operation returns the callback's error code. Set the <i>clientp</i> argument passed in to this callback with the <i><a href="/docs/linux/man/3-curlopt_ssl_ctx_data/">CURLOPT_SSL_CTX_DATA</a>(3)</i> option.</p>
<p>This function gets called for all new connections made to a server, during the SSL negotiation. While <i>ssl_ctx</i> points to a newly initialized object each time, the pointer may still be the same as in a prior call.</p>
<p>To use this callback, a non-trivial amount of knowledge of your SSL library is necessary. For example, you can use this function to call library-specific callbacks to add additional validation code for certificates, and even to change the actual URI of an HTTPS request.</p>
<p>For OpenSSL, asynchronous certificate verification via <i>SSL_set_retry_verify</i> is supported. When <i>SSL_set_retry_verify</i> is set, the transfer is paused. When verification should continue, call <i><a href="/docs/linux/man/3-curl_easy_pause/">curl_easy_pause</a>(3)</i> to unpause the transfer. (Added in 8.3.0, Pausing added in 8.16.0)</p>
<p>The <i><a href="/docs/linux/man/3-curlopt_ssl_ctx_function/">CURLOPT_SSL_CTX_FUNCTION</a>(3)</i> callback allows the application to reach in and modify SSL details in the connection without libcurl itself knowing anything about it, which then subsequently can lead to libcurl unknowingly reusing SSL connections with different properties. To remedy this you may set <i><a href="/docs/linux/man/3-curlopt_forbid_reuse/">CURLOPT_FORBID_REUSE</a>(3)</i> from the callback function.</p>
<p>A connection that is set up with this callback can be put in the connection pool by libcurl and then reused in following transfers without the callback being called. The connection may even be selected from the pool to be used for transfers not using this callback. If the callback should only be valid for the specific transfer the callback verifies, it should be marked unsuitable for reuse with <i><a href="/docs/linux/man/3-curlopt_forbid_reuse/">CURLOPT_FORBID_REUSE</a>(3)</i>.</p>
<p>If you are using DNS-over-HTTPS (DoH) via <i>CURLOPT_DOH_URL(3)</i> then this callback is also called for those transfers and the curl handle is set to an internal handle. <b>This behavior is subject to change.</b> We recommend setting <i><a href="/docs/linux/man/3-curlopt_private/">CURLOPT_PRIVATE</a>(3)</i> on your curl handle so you can identify it correctly in the context callback. If you have a reason to modify DoH SSL context please let us know on the curl-library mailing list because we are considering removing this capability.</p>
<p>libcurl does not guarantee the lifetime of the passed in object once this callback function has returned. Your application must not assume that it can keep using the SSL context or data derived from it once this function is completed.</p>
<p>For libcurl builds using TLS backends that support CA caching and <i>CURLOPT_CA_CACHE_TIMEOUT(3)</i> is not set to zero, multiple calls to this callback may be done with the same CA store in memory.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all TLS based protocols: HTTPS, FTPS, IMAPS, POP3S, SMTPS etc.</p>
<p>This option works only with the following TLS backends: OpenSSL, mbedTLS and wolfSSL</p> <h2>EXAMPLE</h2>
<pre>/* OpenSSL specific */
#include &lt;openssl/ssl.h&gt;
#include &lt;curl/curl.h&gt;
#include &lt;stdio.h&gt;
static CURLcode sslctx_function(CURL *curl, void *sslctx, void *pointer)
{
  X509_STORE *store;
  X509 *cert = NULL;
  BIO *bio;
  char *mypem = pointer;
  /* get a BIO */
  bio = BIO_new_mem_buf(mypem, -1);
  /* use it to read the PEM formatted certificate from memory into an
   * X509 structure that SSL can use
   */
  PEM_read_bio_X509(bio, &amp;cert, 0, NULL);
  if(!cert)
    printf(&quot;PEM_read_bio_X509 failed...\n&quot;);
  /* get a pointer to the X509 certificate store (which may be empty) */
  store = SSL_CTX_get_cert_store((SSL_CTX *)sslctx);
  /* add our certificate to this store */
  if(X509_STORE_add_cert(store, cert) == 0)
    printf(&quot;error adding certificate\n&quot;);
  /* decrease reference counts */
  X509_free(cert);
  BIO_free(bio);
  /* all set to go */
  return CURLE_OK;
}
int main(void)
{
  CURL *curl;
  CURLcode result;
  /* CA cert in PEM format, replace the XXXs */
  char *mypem =
    &quot;-----BEGIN CERTIFICATE-----\n&quot;
    &quot;XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX\n&quot;
    &quot;XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX\n&quot;
    &quot;XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX\n&quot;
    &quot;XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX\n&quot;
    &quot;XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX\n&quot;
    &quot;XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX\n&quot;
    &quot;-----END CERTIFICATE-----\n&quot;;
  curl_global_init(CURL_GLOBAL_ALL);
  curl = curl_easy_init();
  curl_easy_setopt(curl, CURLOPT_SSLCERTTYPE, &quot;PEM&quot;);
  curl_easy_setopt(curl, CURLOPT_SSL_VERIFYPEER, 1L);
  curl_easy_setopt(curl, CURLOPT_URL, &quot;https://www.example.com/&quot;);
  curl_easy_setopt(curl, CURLOPT_SSL_CTX_FUNCTION, *sslctx_function);
  curl_easy_setopt(curl, CURLOPT_SSL_CTX_DATA, mypem);
  result = curl_easy_perform(curl);
  if(result == CURLE_OK)
    printf(&quot;*** transfer succeeded ***\n&quot;);
  else
    printf(&quot;*** transfer failed ***\n&quot;);
  curl_easy_cleanup(curl);
  curl_global_cleanup();
  return (int)result;
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.10.6</p> <h2>RETURN VALUE</h2>
<p>CURLE_OK if supported; or an error such as:</p>
<p>CURLE_NOT_BUILT_IN - Not supported by the SSL backend</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_cainfo/">CURLOPT_CAINFO</a></b>(3), <b>CURLOPT_CAINFO_BLOB</b>(3), <b>CURLOPT_CA_CACHE_TIMEOUT</b>(3), <b><a href="/docs/linux/man/3-curlopt_ssl_ctx_data/">CURLOPT_SSL_CTX_DATA</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_ssl_verifyhost/">CURLOPT_SSL_VERIFYHOST</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_ssl_verifypeer/">CURLOPT_SSL_VERIFYPEER</a></b>(3)</p>
