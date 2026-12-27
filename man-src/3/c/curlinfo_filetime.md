---
title: "CURLINFO_FILETIME(3)"
name: "curlinfo_filetime"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlinfo_filetime/"
description: "CURLINFO_FILETIME – remote time of the retrieved document"
---

<p>CURLINFO_FILETIME – remote time of the retrieved document</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_getinfo(CURL *handle, CURLINFO_FILETIME, long *timep);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a long to receive the remote time of the retrieved document in number of seconds since January 1 1970 in the GMT/UTC time zone. If you get -1, it can be because of many reasons (it might be unknown, the server might hide it or the server does not support the command that tells document time etc) and the time of the document is unknown.</p>
<p>You must ask libcurl to collect this information before the transfer is made, by using the <i><a href="/docs/linux/man/3-curlopt_filetime/">CURLOPT_FILETIME</a>(3)</i> option or you unconditionally get a -1 back.</p>
<p>Consider <i>CURLINFO_FILETIME_T(3)</i> instead to be able to extract dates beyond the year 2038 on systems using 32-bit longs (Windows).</p> <h2>PROTOCOLS</h2>
<p>This functionality affects ftp, http and sftp</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    /* Ask for filetime */
    curl_easy_setopt(curl, CURLOPT_FILETIME, 1L);
    result = curl_easy_perform(curl);
    if(result == CURLE_OK) {
      long filetime = 0;
      result = curl_easy_getinfo(curl, CURLINFO_FILETIME, &amp;filetime);
      if((result == CURLE_OK) &amp;&amp; (filetime != -1)) {
        time_t file_time = (time_t)filetime;
        printf(&quot;filetime: %s&quot;, ctime(&amp;file_time));
      }
    }
    /* always cleanup */
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.5</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_filetime/">CURLOPT_FILETIME</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3)</p>
