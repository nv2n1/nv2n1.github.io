---
title: "curl_easy_ssls_import(3)"
name: "curl_easy_ssls_import"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_easy_ssls_import/"
description: "curl_easy_ssls_import – import SSL sessions"
---

<p>curl_easy_ssls_import – import SSL sessions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_ssls_import(CURL *handle,
                               const char *session_key,
                               const unsigned char *shmac, size_t shmac_len,
                               const unsigned char *sdata, size_t sdata_len);</code></pre><h2>DESCRIPTION</h2>
<p>This function imports a previously exported SSL session ticket. <b>sdata</b> and <b>sdata_len</b> must always be provided. If <b>session_key</b> is <b>NULL</b>, then <b>shmac</b> and <b>shmac_len</b> must be given as received during the export. See <i>curl_easy_ssls_export(3)</i> for a description of those.</p>
<p>Import of session tickets from other curl versions may fail due to changes in the handling of <b>shmac</b> or <b>sdata</b>. A session ticket which has already expired is silently discarded.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all TLS based protocols: HTTPS, FTPS, IMAPS, POP3S, SMTPS etc.</p>
<p>This option works only with the following TLS backends: GnuTLS, OpenSSL, mbedTLS and wolfSSL</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURLSHcode sh;
  CURLSH *share = curl_share_init();
  CURLcode result;
  CURL *curl;
  sh = curl_share_setopt(share, CURLSHOPT_SHARE, CURL_LOCK_DATA_SSL_SESSION);
  if(sh)
    printf(&quot;Error: %s\n&quot;, curl_share_strerror(sh));
  curl = curl_easy_init();
  if(curl) {
    extern unsigned char *shmac, *sdata;
    size_t hlen = 4, slen = 5;
    curl_easy_setopt(curl, CURLOPT_SHARE, share);
    /* read shmac and sdata from storage */
    result = curl_easy_ssls_import(curl, NULL, shmac, hlen, sdata, slen);
    /* always cleanup */
    curl_easy_cleanup(curl);
  }
  curl_share_cleanup(share);
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 8.12.0</p> <h2>RETURN VALUE</h2>
<p>This function returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>. If <i><a href="/docs/linux/man/3-curlopt_errorbuffer/">CURLOPT_ERRORBUFFER</a>(3)</i> was set with <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> there can be an error message stored in the error buffer when non-zero is returned.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_share/">CURLOPT_SHARE</a></b>(3), <b>curl_easy_ssls_export</b>(3), <b><a href="/docs/linux/man/3-curl_share_setopt/">curl_share_setopt</a></b>(3)</p>
