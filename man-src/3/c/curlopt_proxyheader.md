---
title: "curlopt_proxyheader(3)"
name: "curlopt_proxyheader"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_proxyheader/"
description: "curlopt_proxyheader – set of HTTP headers to pass to proxy"
---

<p>CURLOPT_PROXYHEADER – set of HTTP headers to pass to proxy</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_PROXYHEADER,
                          struct curl_slist *headers);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a linked list of HTTP headers to pass in your HTTP request sent to a proxy. The rules for this list is identical to the <i><a href="/docs/linux/man/3-curlopt_httpheader/">CURLOPT_HTTPHEADER</a>(3)</i> option's.</p>
<p>The headers set with this option is only ever used in requests sent to a proxy - when there is also a request sent to a host.</p>
<p>The first line in a request (containing the method, usually a GET or POST) is NOT a header and cannot be replaced using this option. Only the lines following the request-line are headers. Adding this method line in this list of headers causes your request to send an invalid header.</p>
<p>Using this option multiple times makes the last set list override the previous ones. Set it to NULL to disable its use again.</p>
<p>libcurl does not copy the list, it needs to be kept around until after the transfer has completed.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  struct curl_slist *list;
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    curl_easy_setopt(curl, CURLOPT_PROXY, &quot;http://proxy.example.com:80&quot;);
    list = curl_slist_append(NULL, &quot;Shoesize: 10&quot;);
    list = curl_slist_append(list, &quot;Accept:&quot;);
    curl_easy_setopt(curl, CURLOPT_PROXYHEADER, list);
    result = curl_easy_perform(curl);
    curl_slist_free_all(list); /* free the list again */
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.37.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_headeropt/">CURLOPT_HEADEROPT</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_httpheader/">CURLOPT_HTTPHEADER</a></b>(3)</p>
