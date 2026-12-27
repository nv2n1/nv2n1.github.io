---
title: "CURLINFO_PRIMARY_IP(3)"
name: "curlinfo_primary_ip"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlinfo_primary_ip/"
description: "CURLINFO_PRIMARY_IP – IP address of last connection"
---

<p>CURLINFO_PRIMARY_IP – IP address of last connection</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_getinfo(CURL *handle, CURLINFO_PRIMARY_IP, char **ip);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a char pointer to receive the pointer to a null-terminated string holding the IP address of the most recent connection done with this <b>curl</b> handle. This string may be IPv6 when that is enabled. Note that you get a pointer to a memory area that is reused at next request so you need to copy the string if you want to keep the information.</p>
<p>The <b>ip</b> pointer is NULL or points to private memory. You <b>must not</b> free it. The memory gets freed automatically when you call <i><a href="/docs/linux/man/3-curl_easy_cleanup/">curl_easy_cleanup</a>(3)</i> on the corresponding curl handle.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  char *ip;
  CURLcode result;
  CURL *curl = curl_easy_init();
  curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
  /* Perform the transfer */
  result = curl_easy_perform(curl);
  /* Check for errors */
  if((result == CURLE_OK) &amp;&amp;
     !curl_easy_getinfo(curl, CURLINFO_PRIMARY_IP, &amp;ip) &amp;&amp; ip) {
    printf(&quot;IP: %s\n&quot;, ip);
  }
  /* always cleanup */
  curl_easy_cleanup(curl);
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.19.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_LOCAL_IP</b>(3), <b>CURLINFO_LOCAL_PORT</b>(3), <b>CURLINFO_PRIMARY_PORT</b>(3), <b><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3)</p>
