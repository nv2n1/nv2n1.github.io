---
title: "CURLOPT_SSLCERT_BLOB(3)"
name: "curlopt_sslcert_blob"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_sslcert_blob/"
description: "CURLOPT_SSLCERT_BLOB – SSL client certificate from memory blob"
---

<p>CURLOPT_SSLCERT_BLOB – SSL client certificate from memory blob</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_SSLCERT_BLOB,
                          struct curl_blob *stblob);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a curl_blob structure, which contains (pointer and size) a client certificate. The format must be &quot;P12&quot; on Schannel. The format must be &quot;P12&quot; or &quot;PEM&quot; on OpenSSL. The format must be &quot;DER&quot; or &quot;PEM&quot; on mbedTLS. The format must be specified with <i><a href="/docs/linux/man/3-curlopt_sslcerttype/">CURLOPT_SSLCERTTYPE</a>(3)</i>.</p>
<p>If the blob is initialized with the flags member of struct curl_blob set to CURL_BLOB_COPY, the application does not have to keep the buffer around after setting this.</p>
<p>This option is an alternative to <i><a href="/docs/linux/man/3-curlopt_sslcert/">CURLOPT_SSLCERT</a>(3)</i> which instead expects a filename as input.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all TLS based protocols: HTTPS, FTPS, IMAPS, POP3S, SMTPS etc.</p>
<p>This option works only with the following TLS backends: OpenSSL, Schannel, mbedTLS and wolfSSL</p> <h2>EXAMPLE</h2>
<pre>extern char *certificateData; /* point to data */
extern size_t filesize; /* size of data */
int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    struct curl_blob stblob;
    stblob.data = certificateData;
    stblob.len = filesize;
    stblob.flags = CURL_BLOB_COPY;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    curl_easy_setopt(curl, CURLOPT_SSLCERT_BLOB, &amp;stblob);
    curl_easy_setopt(curl, CURLOPT_SSLCERTTYPE, &quot;P12&quot;);
    curl_easy_setopt(curl, CURLOPT_KEYPASSWD, &quot;s3cret&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.71.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_keypasswd/">CURLOPT_KEYPASSWD</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_sslcerttype/">CURLOPT_SSLCERTTYPE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_sslkey/">CURLOPT_SSLKEY</a></b>(3)</p>
