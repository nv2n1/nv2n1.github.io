---
title: "CURLINFO_RESPONSE_CODE(3)"
name: "curlinfo_response_code"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlinfo_response_code/"
description: "CURLINFO_RESPONSE_CODE – last response code"
---

<p>CURLINFO_RESPONSE_CODE – last response code</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_getinfo(CURL *handle, CURLINFO_RESPONSE_CODE, long *codep);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a long to receive the last received HTTP, FTP, SMTP or LDAP (OpenLDAP only) response code. This option was previously known as CURLINFO_HTTP_CODE in libcurl 7.10.7 and earlier. The stored value is zero if no server response code has been received.</p>
<p>Note that a proxy's CONNECT response should be read with <i>CURLINFO_HTTP_CONNECTCODE(3)</i> and not this.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects ftp, http, ldap and smtp</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    result = curl_easy_perform(curl);
    if(result == CURLE_OK) {
      long response_code;
      curl_easy_getinfo(curl, CURLINFO_RESPONSE_CODE, &amp;response_code);
    }
    curl_easy_cleanup(curl);
  }
}</pre> <h2>NOTES</h2>
<p>The former name, CURLINFO_HTTP_CODE, was added in 7.4.1. Support for SMTP responses added in 7.25.0, for OpenLDAP in 7.81.0.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.10.8</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_HTTP_CONNECTCODE</b>(3), <b><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3)</p>
