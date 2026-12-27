---
title: "CURLOPT_SSL_FALSESTART(3)"
name: "curlopt_ssl_falsestart"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_ssl_falsestart/"
description: "CURLOPT_SSL_FALSESTART – TLS false start"
---

<p>CURLOPT_SSL_FALSESTART – TLS false start</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_SSL_FALSESTART, long enable);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long as parameter set to 1L to enable or 0 to disable.</p>
<p>This option determines whether libcurl should use false start during the TLS handshake. False start is a mode where a TLS client starts sending application data before verifying the server's Finished message, thus saving a round trip when performing a full handshake.</p> <h2>DEFAULT</h2>
<p>0</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all TLS based protocols: HTTPS, FTPS, IMAPS, POP3S, SMTPS etc.</p>
<p>No TLS backend supports this option.</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    curl_easy_setopt(curl, CURLOPT_SSL_FALSESTART, 1L);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>DEPRECATED</h2>
<p>Deprecated since 8.15.0.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.42.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLOPT_TCP_FASTOPEN</b>(3)</p>
