---
title: "CURLINFO_CAINFO(3)"
name: "curlinfo_cainfo"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlinfo_cainfo/"
description: "CURLINFO_CAINFO – default built-in CA certificate path"
---

<p>CURLINFO_CAINFO – default built-in CA certificate path</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_getinfo(CURL *handle, CURLINFO_CAINFO, char **path);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a char pointer to receive the pointer to a null-terminated string holding the default built-in path used for the <i><a href="/docs/linux/man/3-curlopt_cainfo/">CURLOPT_CAINFO</a>(3)</i> option unless set by the user.</p>
<p>Note that in a situation where libcurl has been built to support multiple TLS libraries, this option might return a string even if the specific TLS library currently set to be used does not support <i><a href="/docs/linux/man/3-curlopt_cainfo/">CURLOPT_CAINFO</a>(3)</i>.</p>
<p>This is a path identifying a single file containing CA certificates.</p>
<p>The <b>path</b> pointer is set to NULL if there is no default path.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all TLS based protocols: HTTPS, FTPS, IMAPS, POP3S, SMTPS etc.</p>
<p>All TLS backends support this option.</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    char *cainfo = NULL;
    curl_easy_getinfo(curl, CURLINFO_CAINFO, &amp;cainfo);
    if(cainfo) {
      printf(&quot;default ca info path: %s\n&quot;, cainfo);
    }
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.84.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_CAPATH</b>(3), <b><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3)</p>
