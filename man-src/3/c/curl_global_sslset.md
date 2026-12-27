---
title: "curl_global_sslset(3)"
name: "curl_global_sslset"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_global_sslset/"
description: "curl_global_sslset – select SSL backend to use"
---

<p>curl_global_sslset – select SSL backend to use</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLsslset curl_global_sslset(curl_sslbackend id,
                              const char *name,
                              const curl_ssl_backend ***avail);</code></pre><h2>DESCRIPTION</h2>
<p>This function configures at runtime which SSL backend to use with libcurl. This function can only be used to select an SSL backend once, and it must be called <b>before</b> <i><a href="/docs/linux/man/3-curl_global_init/">curl_global_init</a>(3)</i>.</p>
<p>The backend can be identified by the <i>id</i> (e.g. <b>CURLSSLBACKEND_OPENSSL</b>). The backend can also be specified via the <i>name</i> parameter for a case insensitive match (passing <b>CURLSSLBACKEND_NONE</b> as <i>id</i>). If both <i>id</i> and <i>name</i> are specified, the <i>name</i> is ignored.</p>
<p>If neither <i>id</i> nor <i>name</i> are specified, the function fails with <b>CURLSSLSET_UNKNOWN_BACKEND</b> and set the <i>avail</i> pointer to the NULL-terminated list of available backends. The available backends are those that this particular build of libcurl supports.</p>
<p>Since libcurl 7.60.0, the <i>avail</i> pointer is always set to the list of alternatives if non-NULL.</p>
<p>Upon success, the function returns <b>CURLSSLSET_OK</b>.</p>
<p>If the specified SSL backend is not available, the function returns <b>CURLSSLSET_UNKNOWN_BACKEND</b> and sets the <i>avail</i> pointer to a NULL-terminated list of available SSL backends. In this case, you may call the function again to try to select a different backend.</p>
<p>The SSL backend can be set only once. If it has already been set, a subsequent attempt to change it results in a <b>CURLSSLSET_TOO_LATE</b> getting returned.</p>
<p>This function is thread-safe since libcurl 7.84.0 if <i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i> has the CURL_VERSION_THREADSAFE feature bit set (most platforms).</p>
<p>If this is not thread-safe, you must not call this function when any other thread in the program (i.e. a thread sharing the same memory) is running. This does not only mean no other thread that is using libcurl.</p> <h2>Names</h2>
<p>SSL backend names (case-insensitive): GnuTLS, mbedTLS, OpenSSL, Rustls, Schannel, wolfSSL</p>
<p>The name &quot;OpenSSL&quot; is used for all versions of OpenSSL and its associated forks/flavors in this function. OpenSSL, BoringSSL, LibreSSL, quictls and AmiSSL are all supported by libcurl, but in the eyes of <i>curl_global_sslset(3)</i> they are all called &quot;OpenSSL&quot;. They all mostly provide the same API. <i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i> can return more specific info about the exact OpenSSL flavor and version number in use.</p> <h2>struct</h2>
<pre>typedef struct {
  curl_sslbackend id;
  const char *name;
} curl_ssl_backend;
typedef enum {
  CURLSSLBACKEND_NONE = 0,
  CURLSSLBACKEND_OPENSSL = 1, /* or one of its forks */
  CURLSSLBACKEND_GNUTLS = 2,
  CURLSSLBACKEND_NSS = 3,
  CURLSSLBACKEND_GSKIT = 5, /* deprecated */
  CURLSSLBACKEND_POLARSSL = 6, /* deprecated */
  CURLSSLBACKEND_WOLFSSL = 7,
  CURLSSLBACKEND_SCHANNEL = 8,
  CURLSSLBACKEND_SECURETRANSPORT = 9, /* deprecated */
  CURLSSLBACKEND_AXTLS = 10, /* deprecated */
  CURLSSLBACKEND_MBEDTLS = 11,
  CURLSSLBACKEND_MESALINK = 12, /* deprecated */
  CURLSSLBACKEND_BEARSSL = 13, /* deprecated */
  CURLSSLBACKEND_RUSTLS = 14
} curl_sslbackend;</pre> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  int i;
  /* choose a specific backend */
  curl_global_sslset(CURLSSLBACKEND_WOLFSSL, NULL, NULL);
  /* list the available ones */
  const curl_ssl_backend **list;
  curl_global_sslset(CURLSSLBACKEND_NONE, NULL, &amp;list);
  for(i = 0; list[i]; i++)
    printf(&quot;SSL backend #%d: '%s' (ID: %d)\n&quot;,
           i, list[i]-&gt;name, list[i]-&gt;id);
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.56.0</p> <h2>RETURN VALUE</h2>
<p>If this function returns <i>CURLSSLSET_OK</i>, the backend was successfully selected.</p>
<p>If the chosen backend is unknown (or support for the chosen backend has not been compiled into libcurl), the function returns <i>CURLSSLSET_UNKNOWN_BACKEND</i>.</p>
<p>If the backend had been configured previously, or if <i><a href="/docs/linux/man/3-curl_global_init/">curl_global_init</a>(3)</i> has already been called, the function returns <i>CURLSSLSET_TOO_LATE</i>.</p>
<p>If this libcurl was built completely without SSL support, with no backends at all, this function returns <i>CURLSSLSET_NO_BACKENDS</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_global_init/">curl_global_init</a></b>(3), <b><a href="/docs/linux/man/3-libcurl/">libcurl</a></b>(3)</p>
