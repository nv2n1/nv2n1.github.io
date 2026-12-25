---
title: "curlopt_accepttimeout_ms(3)"
name: "curlopt_accepttimeout_ms"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_accepttimeout_ms/"
description: "curlopt_accepttimeout_ms – timeout waiting for FTP server to connect back"
---

<p>CURLOPT_ACCEPTTIMEOUT_MS – timeout waiting for FTP server to connect back</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_ACCEPTTIMEOUT_MS, long ms);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long telling libcurl the maximum number of milliseconds to wait for a server to connect back to libcurl when an active FTP connection is used. When active FTP is used, the client (libcurl) tells the server to do a TCP connect back to the client, instead of vice versa for passive FTP.</p>
<p>This option has no purpose for passive FTP.</p> <h2>DEFAULT</h2>
<p>60000 milliseconds</p> <h2>PROTOCOLS</h2>
<p>This functionality affects ftp only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;ftp://example.com/path/file&quot;);
    /* wait no more than 5 seconds for the FTP server to connect */
    curl_easy_setopt(curl, CURLOPT_ACCEPTTIMEOUT_MS, 5000L);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.24.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_connecttimeout_ms/">CURLOPT_CONNECTTIMEOUT_MS</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_debugfunction/">CURLOPT_DEBUGFUNCTION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_ftpport/">CURLOPT_FTPPORT</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_stderr/">CURLOPT_STDERR</a></b>(3)</p>
