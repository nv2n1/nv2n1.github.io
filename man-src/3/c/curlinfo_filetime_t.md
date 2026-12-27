---
title: "CURLINFO_FILETIME_T(3)"
name: "curlinfo_filetime_t"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlinfo_filetime_t/"
description: "CURLINFO_FILETIME_T – remote time of the retrieved resource"
---

<p>CURLINFO_FILETIME_T – remote time of the retrieved resource</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_getinfo(CURL *handle, CURLINFO_FILETIME_T,
                           curl_off_t *timep);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a curl_off_t to receive the remote time of the retrieved document in number of seconds since January 1 1970 in the GMT/UTC time zone. If you get -1, it can be because of many reasons (it might be unknown, the server might hide it or the server does not support the command that tells document time etc) and the time of the document is unknown.</p>
<p>You must ask libcurl to collect this information before the transfer is made, by using the <i><a href="/docs/linux/man/3-curlopt_filetime/">CURLOPT_FILETIME</a>(3)</i> option or you unconditionally get a -1 back.</p>
<p>This option is an alternative to <i>CURLINFO_FILETIME(3)</i> to allow systems with 32 bit long variables to extract dates outside of the 32-bit timestamp range.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects ftp, http and sftp</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    /* Ask for filetime */
    curl_easy_setopt(curl, CURLOPT_FILETIME, 1L);
    result = curl_easy_perform(curl);
    if(result == CURLE_OK) {
      curl_off_t filetime;
      result = curl_easy_getinfo(curl, CURLINFO_FILETIME_T, &amp;filetime);
      if((result == CURLE_OK) &amp;&amp; (filetime != -1)) {
        time_t file_time = (time_t)filetime;
        printf(&quot;filetime: %s&quot;, ctime(&amp;file_time));
      }
    }
    /* always cleanup */
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.59.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_filetime/">CURLOPT_FILETIME</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3)</p>
