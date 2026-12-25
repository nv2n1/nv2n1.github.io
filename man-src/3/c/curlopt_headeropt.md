---
title: "curlopt_headeropt(3)"
name: "curlopt_headeropt"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_headeropt/"
description: "curlopt_headeropt – send HTTP headers to both proxy and host or separately"
---

<p>CURLOPT_HEADEROPT – send HTTP headers to both proxy and host or separately</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_HEADEROPT, long bitmask);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long that is a bitmask of options of how to deal with headers. The two mutually exclusive options are:</p>
<p><b>CURLHEADER_UNIFIED</b> - the headers specified in <i><a href="/docs/linux/man/3-curlopt_httpheader/">CURLOPT_HTTPHEADER</a>(3)</i> are used in requests both to servers and proxies. With this option enabled, <i><a href="/docs/linux/man/3-curlopt_proxyheader/">CURLOPT_PROXYHEADER</a>(3)</i> does not have any effect.</p>
<p><b>CURLHEADER_SEPARATE</b> - makes <i><a href="/docs/linux/man/3-curlopt_httpheader/">CURLOPT_HTTPHEADER</a>(3)</i> headers only get sent to a server and not to a proxy. Proxy headers must be set with <i><a href="/docs/linux/man/3-curlopt_proxyheader/">CURLOPT_PROXYHEADER</a>(3)</i> to get used. Note that if a non-CONNECT request is sent to a proxy, libcurl sends both server headers and proxy headers. When doing CONNECT, libcurl sends <i><a href="/docs/linux/man/3-curlopt_proxyheader/">CURLOPT_PROXYHEADER</a>(3)</i> headers only to the proxy and then <i><a href="/docs/linux/man/3-curlopt_httpheader/">CURLOPT_HTTPHEADER</a>(3)</i> headers only to the server.</p> <h2>DEFAULT</h2>
<p>CURLHEADER_SEPARATE (changed in 7.42.1, used CURLHEADER_UNIFIED before then)</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    struct curl_slist *list;
    list = curl_slist_append(NULL, &quot;Shoesize: 10&quot;);
    list = curl_slist_append(list, &quot;Accept:&quot;);
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    curl_easy_setopt(curl, CURLOPT_PROXY, &quot;http://localhost:8080&quot;);
    curl_easy_setopt(curl, CURLOPT_HTTPHEADER, list);
    /* HTTPS over a proxy makes a separate CONNECT to the proxy, so tell
       libcurl to not send the custom headers to the proxy. Keep them
       separate. */
    curl_easy_setopt(curl, CURLOPT_HEADEROPT, CURLHEADER_SEPARATE);
    result = curl_easy_perform(curl);
    curl_slist_free_all(list);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>HISTORY</h2>
<p><b>CURLHEADER_</b>* macros became <i>long</i> types in 8.16.0, prior to this version a <i>long</i> cast was necessary when passed to <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i>.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.37.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_httpheader/">CURLOPT_HTTPHEADER</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_proxyheader/">CURLOPT_PROXYHEADER</a></b>(3)</p>
