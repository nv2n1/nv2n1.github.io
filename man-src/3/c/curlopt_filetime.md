---
title: "curlopt_filetime(3)"
name: "curlopt_filetime"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_filetime/"
description: "curlopt_filetime – get the modification time of the remote resource"
---

<p>CURLOPT_FILETIME – get the modification time of the remote resource</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_FILETIME, long gettime);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long. If it is 1, libcurl attempts to get the modification time of the remote document in this operation. This requires that the remote server sends the time or replies to a time querying command. The <i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> function with the <i>CURLINFO_FILETIME(3)</i> argument can be used after a transfer to extract the received time (if any).</p> <h2>DEFAULT</h2>
<p>0</p> <h2>PROTOCOLS</h2>
<p>This functionality affects file, ftp, http, sftp and smb</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/path.html&quot;);
    /* Ask for filetime */
    curl_easy_setopt(curl, CURLOPT_FILETIME, 1L);
    result = curl_easy_perform(curl);
    if(result == CURLE_OK) {
      long filetime;
      result = curl_easy_getinfo(curl, CURLINFO_FILETIME, &amp;filetime);
      if((result == CURLE_OK) &amp;&amp; (filetime &gt;= 0)) {
        time_t file_time = (time_t)filetime;
        printf(&quot;filetime: %s&quot;, ctime(&amp;file_time));
      }
    }
    /* always cleanup */
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.5</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_FILETIME</b>(3), <b><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a></b>(3)</p>
