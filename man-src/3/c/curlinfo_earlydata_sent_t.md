---
title: "CURLINFO_EARLYDATA_SENT_T(3)"
name: "curlinfo_earlydata_sent_t"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlinfo_earlydata_sent_t/"
description: "CURLINFO_EARLYDATA_SENT_T – number of bytes sent as TLS early data"
---

<p>CURLINFO_EARLYDATA_SENT_T – number of bytes sent as TLS early data</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_getinfo(CURL *handle, CURLINFO_EARLYDATA_SENT_T,
                           curl_off_t *amount);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to an <i>curl_off_t</i> to receive the total amount of bytes that were sent to the server as TLSv1.3 early data. When no TLS early data is used, this reports 0.</p>
<p>TLS early data is only attempted when CURLSSLOPT_EARLYDATA is set for the transfer. In addition, it is only used by libcurl when a TLS session exists that announces support.</p>
<p>The amount is <b>negative</b> when the sent data was rejected by the server. TLS allows a server that announces support for early data to reject any attempt to use it at its own discretion. When for example 127 bytes had been sent, but were rejected, it reports -127 as the amount &quot;sent&quot;.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all TLS based protocols: HTTPS, FTPS, IMAPS, POP3S, SMTPS etc.</p>
<p>This option works only with the following TLS backends: GnuTLS</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    /* Perform the request */
    result = curl_easy_perform(curl);
    if(result == CURLE_OK) {
      curl_off_t amount;
      result = curl_easy_getinfo(curl, CURLINFO_EARLYDATA_SENT_T, &amp;amount);
      if(result == CURLE_OK) {
        printf(&quot;TLS earlydata: %&quot; CURL_FORMAT_CURL_OFF_T &quot; bytes\n&quot;, amount);
      }
    }
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 8.11.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3)</p>
