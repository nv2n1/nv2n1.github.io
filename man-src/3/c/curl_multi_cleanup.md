---

title: "curl_multi_cleanup(3)"
name: "curl_multi_cleanup"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_multi_cleanup/"
description: "curl_multi_cleanup – close down a multi session"
---

<p>curl_multi_cleanup – close down a multi session</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLMcode curl_multi_cleanup(CURLM *multi_handle);</code></pre><h2>DESCRIPTION</h2>
<p>This function is the opposite of <i><a href="/docs/linux/man/3-curl_multi_init/">curl_multi_init</a>(3)</i>. Cleans up and removes a whole multi stack. It does not free or touch any individual easy handles in any way - they still need to be closed individually, using the usual <i><a href="/docs/linux/man/3-curl_easy_cleanup/">curl_easy_cleanup</a>(3)</i> way. The order of cleaning up should be:</p>
<p>1 - <i><a href="/docs/linux/man/3-curl_multi_remove_handle/">curl_multi_remove_handle</a>(3)</i> before any easy handles are cleaned up</p>
<p>2 - <i><a href="/docs/linux/man/3-curl_easy_cleanup/">curl_easy_cleanup</a>(3)</i> can now be called independently since the easy handle is no longer connected to the multi handle</p>
<p>3 - <i><a href="/docs/linux/man/3-curl_multi_cleanup/">curl_multi_cleanup</a>(3)</i> should be called when all easy handles are removed</p>
<p>When this function is called, remaining entries in the connection pool held by the multi handle are shut down, which might trigger calls to the <i><a href="/docs/linux/man/3-curlmopt_socketfunction/">CURLMOPT_SOCKETFUNCTION</a>(3)</i> callback.</p>
<p>Passing in a NULL pointer in <i>multi_handle</i> makes this function return CURLM_BAD_HANDLE immediately with no other action.</p>
<p>Any use of the <b>multi_handle</b> after this function has been called and have returned, is illegal.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURLM *multi = curl_multi_init();
  /* when the multi transfer is done ... */
  /* remove all easy handles, then: */
  curl_multi_cleanup(multi);
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.9.6</p> <h2>RETURN VALUE</h2>
<p>This function returns a CURLMcode indicating success or error.</p>
<p>CURLM_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_easy_cleanup/">curl_easy_cleanup</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_init/">curl_easy_init</a></b>(3), <b>curl_multi_get_handles</b>(3), <b><a href="/docs/linux/man/3-curl_multi_init/">curl_multi_init</a></b>(3)</p>
