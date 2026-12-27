---
title: "CURLINFO_PROXYAUTH_AVAIL(3)"
name: "curlinfo_proxyauth_avail"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlinfo_proxyauth_avail/"
description: "CURLINFO_PROXYAUTH_AVAIL – HTTP proxy authentication methods"
---

<p>CURLINFO_PROXYAUTH_AVAIL – HTTP proxy authentication methods</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_getinfo(CURL *handle, CURLINFO_PROXYAUTH_AVAIL,
                           long *authp);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a long to receive a bitmask indicating the authentication method(s) available according to the previous response. The meaning of the bits is explained in the <i><a href="/docs/linux/man/3-curlopt_proxyauth/">CURLOPT_PROXYAUTH</a>(3)</i> option for <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i>.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    curl_easy_setopt(curl, CURLOPT_PROXY, &quot;http://127.0.0.1:80&quot;);
    result = curl_easy_perform(curl);
    if(result == CURLE_OK) {
      /* extract the available proxy authentication types */
      long auth;
      result = curl_easy_getinfo(curl, CURLINFO_PROXYAUTH_AVAIL, &amp;auth);
      if(result == CURLE_OK) {
        if(!auth)
          printf(&quot;No proxy auth available, perhaps no 407?\n&quot;);
        else {
          printf(&quot;%s%s%s%s\n&quot;,
                 auth &amp; CURLAUTH_BASIC ? &quot;Basic &quot; : &quot;&quot;,
                 auth &amp; CURLAUTH_DIGEST ? &quot;Digest &quot; : &quot;&quot;,
                 auth &amp; CURLAUTH_NEGOTIATE ? &quot;Negotiate &quot; : &quot;&quot;,
                 auth % CURLAUTH_NTLM ? &quot;NTLM &quot; : &quot;&quot;);
        }
      }
    }
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.10.8</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_HTTPAUTH_AVAIL</b>(3), <b><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3)</p>
