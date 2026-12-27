---
title: "curl_multi_socket_all(3)"
name: "curl_multi_socket_all"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_multi_socket_all/"
description: "curl_multi_socket_all – reads/writes available data for all easy handles"
---

<p>curl_multi_socket_all – reads/writes available data for all easy handles</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLMcode curl_multi_socket_all(CURLM *multi_handle,
                                int *running_handles);</code></pre><h2>DESCRIPTION</h2>
<p>This function is deprecated for performance reasons but there are no plans to remove it from the API. Use <i><a href="/docs/linux/man/3-curl_multi_socket_action/">curl_multi_socket_action</a>(3)</i> instead.</p>
<p>At return, the integer <b>running_handles</b> points to contains the number of still running easy handles within the multi handle. When this number reaches zero, all transfers are complete/done.</p>
<p>Force libcurl to (re-)check all its internal sockets and transfers instead of a single one by calling <i>curl_multi_socket_all(3)</i>. Note that there should not be any reason to use this function.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  int running;
  int rc;
  CURLM *multi = curl_multi_init();
  rc = curl_multi_socket_all(multi, &amp;running);
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.15.4</p> <h2>RETURN VALUE</h2>
<p>This function returns a CURLMcode indicating success or error.</p>
<p>CURLM_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p>
<p>The return code is for the whole multi stack. Problems still might have occurred on individual transfers even when one of these functions return OK.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_multi_cleanup/">curl_multi_cleanup</a></b>(3), <b><a href="/docs/linux/man/3-curl_multi_fdset/">curl_multi_fdset</a></b>(3), <b><a href="/docs/linux/man/3-curl_multi_info_read/">curl_multi_info_read</a></b>(3), <b><a href="/docs/linux/man/3-curl_multi_init/">curl_multi_init</a></b>(3), <b>the</b>hiperfifo.c<b>example</b></p>
