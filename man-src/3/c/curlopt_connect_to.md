---
title: "CURLOPT_CONNECT_TO(3)"
name: "curlopt_connect_to"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_connect_to/"
description: "CURLOPT_CONNECT_TO – connect to another host and port instead"
---

<p>CURLOPT_CONNECT_TO – connect to another host and port instead</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_CONNECT_TO,
                          struct curl_slist *connect_to);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a linked list of strings with &quot;connect to&quot; information to use for establishing network connections with this handle. The linked list should be a fully valid list of <b>struct curl_slist</b> structs properly filled in. Use <i><a href="/docs/linux/man/3-curl_slist_append/">curl_slist_append</a>(3)</i> to create the list and <i><a href="/docs/linux/man/3-curl_slist_free_all/">curl_slist_free_all</a>(3)</i> to clean up an entire list.</p>
<p>Each single string should be written using the format HOST:PORT:CONNECT-TO-HOST:CONNECT-TO-PORT where HOST is the host of the request, PORT is the port of the request, CONNECT-TO-HOST is the hostname to connect to, and CONNECT-TO-PORT is the port to connect to.</p>
<p>The first string that matches the request's host and port is used.</p>
<p>Dotted numerical IP addresses are supported for HOST and CONNECT-TO-HOST. A numerical IPv6 address must be written within [brackets].</p>
<p>Any of the four values may be empty. When the HOST or PORT is empty, the host or port always match (the request's host or port is ignored). When CONNECT-TO-HOST or CONNECT-TO-PORT is empty, the &quot;connect to&quot; feature is disabled for the host or port, and the request's host or port are used to establish the network connection.</p>
<p>This option is suitable to direct the request at a specific server, e.g. at a specific cluster node in a cluster of servers.</p>
<p>The &quot;connect to&quot; host and port are only used to establish the network connection. They do NOT affect the host and port that are used for TLS/SSL (e.g. SNI, certificate verification) or for the application protocols.</p>
<p>In contrast to <i><a href="/docs/linux/man/3-curlopt_resolve/">CURLOPT_RESOLVE</a>(3)</i>, the option <i>CURLOPT_CONNECT_TO(3)</i> does not pre-populate the DNS cache and therefore it does not affect future transfers of other easy handles that have been added to the same multi handle.</p>
<p>The &quot;connect to&quot; host and port are ignored if they are equal to the host and the port in the request URL, because connecting to the host and the port in the request URL is the default behavior.</p>
<p>If an HTTP proxy is used for a request having a special &quot;connect to&quot; host or port, and the &quot;connect to&quot; host or port differs from the request's host and port, the HTTP proxy is automatically switched to tunnel mode for this specific request. This is necessary because it is not possible to connect to a specific host or port in normal (non-tunnel) mode.</p>
<p>When this option is passed to <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i>, libcurl does not copy the list so you <b>must</b> keep it around until you no longer use this <i>handle</i> for a transfer before you call <i><a href="/docs/linux/man/3-curl_slist_free_all/">curl_slist_free_all</a>(3)</i> on the list.</p>
<p>Using this option multiple times makes the last set list override the previous ones. Set it to NULL to disable its use again.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl;
  struct curl_slist *connect_to = NULL;
  connect_to = curl_slist_append(NULL, &quot;example.com::server1.example.com:&quot;);
  curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_CONNECT_TO, connect_to);
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    result = curl_easy_perform(curl);
    /* always cleanup */
    curl_easy_cleanup(curl);
  }
  curl_slist_free_all(connect_to);
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.49.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_followlocation/">CURLOPT_FOLLOWLOCATION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_httpproxytunnel/">CURLOPT_HTTPPROXYTUNNEL</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_resolve/">CURLOPT_RESOLVE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_url/">CURLOPT_URL</a></b>(3)</p>
