---
title: "CURLOPT_PROXY_ISSUERCERT_BLOB(3)"
name: "curlopt_proxy_issuercert_blob"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_proxy_issuercert_blob/"
description: "CURLOPT_PROXY_ISSUERCERT_BLOB – proxy issuer SSL certificate from memory blob"
---

<p>CURLOPT_PROXY_ISSUERCERT_BLOB – proxy issuer SSL certificate from memory blob</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_PROXY_ISSUERCERT_BLOB,
                          struct curl_blob *blob);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a curl_blob struct, which contains information (pointer and size) about a memory block with binary data of a CA certificate in PEM format. If the option is set, an additional check against the peer certificate is performed to verify the issuer of the HTTPS proxy is indeed the one associated with the certificate provided by the option. This additional check is useful in multi-level PKI where one needs to enforce that the peer certificate is from a specific branch of the tree.</p>
<p>This option should be used in combination with the <i>CURLOPT_PROXY_SSL_VERIFYPEER(3)</i> option. Otherwise, the result of the check is not considered as failure.</p>
<p>A specific error code (CURLE_SSL_ISSUER_ERROR) is defined with the option, which is returned if the setup of the SSL/TLS session has failed due to a mismatch with the issuer of peer certificate (<i>CURLOPT_PROXY_SSL_VERIFYPEER(3)</i> has to be set too for the check to fail).</p>
<p>If the blob is initialized with the flags member of struct curl_blob set to CURL_BLOB_COPY, the application does not have to keep the buffer around after setting this.</p>
<p>This option is an alternative to <i>CURLOPT_PROXY_ISSUERCERT(3)</i> which instead expects a filename as input.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all TLS based protocols: HTTPS, FTPS, IMAPS, POP3S, SMTPS etc.</p>
<p>This option works only with the following TLS backends: OpenSSL</p> <h2>EXAMPLE</h2>
<pre>extern char *certificateData; /* point to the data */
size_t filesize; /* size of the data */
int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    struct curl_blob blob;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    /* using an HTTPS proxy */
    curl_easy_setopt(curl, CURLOPT_PROXY, &quot;https://proxy.example:443&quot;);
    blob.data = certificateData;
    blob.len = filesize;
    blob.flags = CURL_BLOB_COPY;
    curl_easy_setopt(curl, CURLOPT_PROXY_ISSUERCERT_BLOB, &amp;blob);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.71.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLOPT_ISSUERCERT_BLOB</b>(3), <b>CURLOPT_PROXY_SSL_VERIFYHOST</b>(3), <b>CURLOPT_PROXY_SSL_VERIFYPEER</b>(3), <b><a href="/docs/linux/man/3-curlopt_ssl_verifyhost/">CURLOPT_SSL_VERIFYHOST</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_ssl_verifypeer/">CURLOPT_SSL_VERIFYPEER</a></b>(3)</p>
