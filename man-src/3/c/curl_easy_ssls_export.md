---
title: "curl_easy_ssls_export(3)"
name: "curl_easy_ssls_export"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_easy_ssls_export/"
description: "curl_easy_ssls_export – export SSL sessions"
---

<p>curl_easy_ssls_export – export SSL sessions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
typedef CURLcode curl_ssls_export_function(CURL *handle,
                                           void *userptr,
                                           const char *session_key,
                                           const unsigned char *shmac,
                                           size_t shmac_len,
                                           const unsigned char *sdata,
                                           size_t sdata_len,
                                           curl_off_t valid_until,
                                           int ietf_tls_id,
                                           const char *alpn,
                                           size_t earlydata_max);
CURLcode curl_easy_ssls_export(CURL *handle,
                               curl_ssls_export_function *export_fn,
                               void *userptr);</code></pre><h2>DESCRIPTION</h2>
<p>This function iterates over all SSL session tickets that belong to the easy handle and invokes the <b>export_fn</b> callback on each of them, as long as the callback returns <b>CURLE_OK</b>.</p>
<p>The callback may then store this information and use <i>curl_easy_ssls_import(3)</i> in another libcurl instance to add SSL session tickets again. Reuse of SSL session tickets may result in faster handshakes and some connections might be able to send request data in the initial packets (0-RTT).</p>
<p>From all the parameters passed to the <b>export_fn</b> only two need to be persisted: either <b>session_key</b> or <b>shamc</b> and always <b>sdata</b>. All other parameters are informative, e.g. allow the callback to act only on specific session tickets.</p>
<p>Note that SSL sessions that involve a client certificate or SRP username/password are not exported.</p> <h2>Export Function Parameter</h2>
<dl> 
<dt>Session Key</dt> 
<dd>This is a printable, null-terminated string that starts with <b>hostname:port</b> the session ticket is originating from and also contains all relevant SSL parameters used in the connection. The key also carries the name and version number of the TLS backend used. <p>It is recommended to only persist <b>session_key</b> when it can be protected from outside access. Since the hostname appears in plain text, it would allow any third party to see how curl has been used for.</p> </dd> 
<dt>Salted Hash</dt> 
<dd>A binary blob of <b>shmac_len</b> bytes that contains a random salt and a cryptographic hash of the salt and <b>session_key</b>. The salt is generated for every session individually. Storing <b>shmac</b> is recommended when placing session tickets in a file, for example. <p>A third party may brute-force known hostnames, but cannot &quot;grep&quot; for them.</p> </dd> 
<dt>Session Data</dt> 
<dd>A binary blob of <b>sdata_len</b> bytes, <b>sdata</b> contains all relevant SSL session ticket information for a later import - apart from <b>session_key</b> and <b>shmac</b>.</dd> 
<dt>valid_until</dt> 
<dd>Seconds since EPOCH (1970-01-01) until the session ticket is considered valid.</dd> 
<dt>TLS Version</dt> 
<dd>The IETF assigned number for the TLS version the session ticket originates from. This is <b>0x0304</b> for TLSv1.3, <b>0x0303</b> for 1.2, etc. Session tickets from version 1.3 have better security properties, so an export might store only those.</dd> 
<dt>ALPN</dt> 
<dd>The ALPN protocol that had been negotiated with the host. This may be <b>NULL</b> if negotiation gave no result or had not been attempted.</dd> 
<dt>Early Data</dt> 
<dd>The maximum amount of bytes the server supports to receive in early data (0-RTT). This is 0 unless the server explicitly indicates support.</dd>
</dl> <h2>PROTOCOLS</h2>
<p>This functionality affects all TLS based protocols: HTTPS, FTPS, IMAPS, POP3S, SMTPS etc.</p>
<p>This option works only with the following TLS backends: GnuTLS, OpenSSL, mbedTLS and wolfSSL</p> <h2>EXAMPLE</h2>
<pre>CURLcode my_export_cb(CURL *handle,
                      void *userptr,
                      const char *session_key,
                      const unsigned char *shmac,
                      size_t shmac_len,
                      const unsigned char *sdata,
                      size_t sdata_len,
                      curl_off_t valid_until,
                      int ietf_tls_id,
                      const char *alpn,
                      size_t earlydata_max)
{
  /* persist sdata */
  return CURLE_OK;
}
int main(void)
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
    curl_easy_setopt(curl, CURLOPT_SHARE, share);
    /* run a transfer, all TLS sessions received will be added
     * to the share. */
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    curl_easy_perform(curl);
    /* export the TLS sessions collected in the share */
    result = curl_easy_ssls_export(curl, my_export_cb, NULL);
    /* always cleanup */
    curl_easy_cleanup(curl);
  }
  curl_share_cleanup(share);
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 8.12.0</p> <h2>RETURN VALUE</h2>
<p>This function returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>. If <i><a href="/docs/linux/man/3-curlopt_errorbuffer/">CURLOPT_ERRORBUFFER</a>(3)</i> was set with <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> there can be an error message stored in the error buffer when non-zero is returned.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_share/">CURLOPT_SHARE</a></b>(3), <b>curl_easy_ssls_import</b>(3), <b><a href="/docs/linux/man/3-curl_share_setopt/">curl_share_setopt</a></b>(3)</p>
