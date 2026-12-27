---
title: "CURLINFO_COOKIELIST(3)"
name: "curlinfo_cookielist"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlinfo_cookielist/"
description: "CURLINFO_COOKIELIST – all known cookies"
---

<p>CURLINFO_COOKIELIST – all known cookies</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_getinfo(CURL *handle, CURLINFO_COOKIELIST,
                           struct curl_slist **cookies);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a 'struct curl_slist *' to receive a linked-list of all cookies curl knows (expired ones, too). Do not forget to call <i><a href="/docs/linux/man/3-curl_slist_free_all/">curl_slist_free_all</a>(3)</i> on the list after it has been used. If there are no cookies (cookies for the handle have not been enabled or none have been received) the 'struct curl_slist *' is made a NULL pointer.</p>
<p>Cookies that were imported in the Set-Cookie format without a domain name are not exported by this option.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    /* enable the cookie engine */
    curl_easy_setopt(curl, CURLOPT_COOKIEFILE, &quot;&quot;);
    result = curl_easy_perform(curl);
    if(result == CURLE_OK) {
      /* extract all known cookies */
      struct curl_slist *cookies = NULL;
      result = curl_easy_getinfo(curl, CURLINFO_COOKIELIST, &amp;cookies);
      if(!result &amp;&amp; cookies) {
        /* a linked list of cookies in cookie file format */
        struct curl_slist *each = cookies;
        while(each) {
          printf(&quot;%s\n&quot;, each-&gt;data);
          each = each-&gt;next;
        }
        /* we must free these cookies when we are done */
        curl_slist_free_all(cookies);
      }
    }
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.14.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_cookielist/">CURLOPT_COOKIELIST</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3)</p>
