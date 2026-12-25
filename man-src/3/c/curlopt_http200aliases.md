---
title: "curlopt_http200aliases(3)"
name: "curlopt_http200aliases"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_http200aliases/"
description: "curlopt_http200aliases – alternative matches for HTTP 200 OK"
---

<p>CURLOPT_HTTP200ALIASES – alternative matches for HTTP 200 OK</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_HTTP200ALIASES,
                          struct curl_slist *aliases);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a linked list of <i>aliases</i> to be treated as valid HTTP 200 responses. Some servers respond with a custom header response line. For example, SHOUTcast servers respond with &quot;ICY 200 OK&quot;. Also some old Icecast 1.3.x servers respond like that for certain user agent headers or in absence of such. By including this string in your list of aliases, the response gets treated as a valid HTTP header line such as &quot;HTTP/1.0 200 OK&quot;.</p>
<p>The linked list should be a fully valid list of struct curl_slist structs, and be properly filled in. Use <i><a href="/docs/linux/man/3-curl_slist_append/">curl_slist_append</a>(3)</i> to create the list and <i><a href="/docs/linux/man/3-curl_slist_free_all/">curl_slist_free_all</a>(3)</i> to clean up an entire list.</p>
<p>The alias itself is not parsed for any version strings. The protocol is assumed to match HTTP 1.0 when an alias match.</p>
<p>Using this option multiple times makes the last set list override the previous ones. Set it to NULL to disable its use again.</p>
<p>libcurl does not copy the list, it needs to be kept around until after the transfer has completed.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    struct curl_slist *list;
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    list = curl_slist_append(NULL, &quot;ICY 200 OK&quot;);
    list = curl_slist_append(list, &quot;WEIRDO 99 FINE&quot;);
    curl_easy_setopt(curl, CURLOPT_HTTP200ALIASES, list);
    result = curl_easy_perform(curl);
    curl_slist_free_all(list); /* free the list again */
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.10.3</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLOPT_HTTP09_ALLOWED</b>(3), <b><a href="/docs/linux/man/3-curlopt_http_version/">CURLOPT_HTTP_VERSION</a></b>(3)</p>
