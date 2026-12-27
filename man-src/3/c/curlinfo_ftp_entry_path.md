---
title: "CURLINFO_FTP_ENTRY_PATH(3)"
name: "curlinfo_ftp_entry_path"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlinfo_ftp_entry_path/"
description: "CURLINFO_FTP_ENTRY_PATH – entry path in FTP server"
---

<p>CURLINFO_FTP_ENTRY_PATH – entry path in FTP server</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_getinfo(CURL *handle, CURLINFO_FTP_ENTRY_PATH, char **path);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a char pointer to receive a pointer to a string holding the path of the entry path. That is the initial path libcurl ended up in when logging on to the remote FTP or SFTP server. This stores a NULL as pointer if something is wrong.</p>
<p>The <b>path</b> pointer is NULL or points to private memory. You <b>must not</b> free it. The memory gets freed automatically when you call <i><a href="/docs/linux/man/3-curl_easy_cleanup/">curl_easy_cleanup</a>(3)</i> on the corresponding curl handle.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects ftp and sftp</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;ftp://example.com&quot;);
    result = curl_easy_perform(curl);
    if(result == CURLE_OK) {
      /* extract the entry path */
      char *ep = NULL;
      result = curl_easy_getinfo(curl, CURLINFO_FTP_ENTRY_PATH, &amp;ep);
      if(!result &amp;&amp; ep) {
        printf(&quot;Entry path was: %s\n&quot;, ep);
      }
    }
    curl_easy_cleanup(curl);
  }
}</pre> <h2>HISTORY</h2>
<p>Works for SFTP since 7.21.4</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.15.4</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3)</p>
