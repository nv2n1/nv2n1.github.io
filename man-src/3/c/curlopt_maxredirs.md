---
title: "curlopt_maxredirs(3)"
name: "curlopt_maxredirs"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_maxredirs/"
description: "curlopt_maxredirs – maximum number of redirects allowed"
---

<p>CURLOPT_MAXREDIRS – maximum number of redirects allowed</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_MAXREDIRS, long amount);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long. The set number is the redirection limit <i>amount</i>. If that many redirections have been followed, the next redirect triggers the error (<i>CURLE_TOO_MANY_REDIRECTS</i>). This option only makes sense if the <i><a href="/docs/linux/man/3-curlopt_followlocation/">CURLOPT_FOLLOWLOCATION</a>(3)</i> is used at the same time.</p>
<p>Setting the limit to 0 makes libcurl refuse any redirect.</p>
<p>Set it to -1 for an infinite number of redirects. This allows your application to get stuck in never-ending redirect loops.</p> <h2>DEFAULT</h2>
<p>30 (since 8.3.0), it was previously unlimited.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    /* enable redirect following */
    curl_easy_setopt(curl, CURLOPT_FOLLOWLOCATION, 1L);
    /* allow three redirects */
    curl_easy_setopt(curl, CURLOPT_MAXREDIRS, 3L);
    /* Perform the request */
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.5</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_REDIRECT_COUNT</b>(3), <b>CURLINFO_REDIRECT_URL</b>(3), <b><a href="/docs/linux/man/3-curlopt_followlocation/">CURLOPT_FOLLOWLOCATION</a></b>(3)</p>
