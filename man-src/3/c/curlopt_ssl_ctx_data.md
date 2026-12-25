---
title: "curlopt_ssl_ctx_data(3)"
name: "curlopt_ssl_ctx_data"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_ssl_ctx_data/"
description: "curlopt_ssl_ctx_data – pointer passed to SSL context callback"
---

<p>CURLOPT_SSL_CTX_DATA – pointer passed to SSL context callback</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_SSL_CTX_DATA, void *pointer);</code></pre><h2>DESCRIPTION</h2>
<p>Data <i>pointer</i> to pass to the ssl context callback set by the option <i><a href="/docs/linux/man/3-curlopt_ssl_ctx_function/">CURLOPT_SSL_CTX_FUNCTION</a>(3)</i>, this is the pointer you get as third parameter.</p> <h2>DEFAULT</h2>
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
}</pre> <h2>HISTORY</h2>
<p>Added in 7.11.0 for OpenSSL, in 7.42.0 for wolfSSL, in 7.54.0 for mbedTLS.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.10.6</p> <h2>RETURN VALUE</h2>
<p>CURLE_OK if supported; or an error such as:</p>
<p>CURLE_NOT_BUILT_IN - Not supported by the SSL backend</p>
<p>CURLE_UNKNOWN_OPTION</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_sslversion/">CURLOPT_SSLVERSION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_ssl_ctx_function/">CURLOPT_SSL_CTX_FUNCTION</a></b>(3)</p>
