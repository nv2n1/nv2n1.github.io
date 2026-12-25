---

title: "curl_multi_remove_handle(3)"
name: "curl_multi_remove_handle"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_multi_remove_handle/"
description: "curl_multi_remove_handle – remove an easy handle from a multi session"
---

<p>curl_multi_remove_handle – remove an easy handle from a multi session</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLMcode curl_multi_remove_handle(CURLM *multi_handle, CURL *easy_handle);</code></pre><h2>DESCRIPTION</h2>
<p>Removes a given <i>easy_handle</i> from the <i>multi_handle</i>. This makes the specified easy handle be removed from this multi handle's control.</p>
<p>When the easy handle has been removed from a multi stack, it is again perfectly legal to invoke <i><a href="/docs/linux/man/3-curl_easy_perform/">curl_easy_perform</a>(3)</i> on this easy handle.</p>
<p>Removing an easy handle while being in use is perfectly legal and effectively halts the transfer in progress involving that easy handle. All other easy handles and transfers remain unaffected.</p>
<p>It is fine to remove a handle at any time during a transfer, but not from within any libcurl callback function.</p>
<p>Removing an easy handle from the multi handle before the corresponding transfer is complete might cause libcurl to close the connection - if the state of it and the internal protocol handler deem it necessary. Otherwise libcurl keeps the connection alive in the connection pool associated with the multi handle, ready to get reused for a future transfer using this multi handle.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURLM *multi = curl_multi_init();
  int queued = 0;
  /* when an easy handle has completed, remove it */
  CURLMsg *msg = curl_multi_info_read(multi, &amp;queued);
  if(msg) {
    if(msg-&gt;msg == CURLMSG_DONE) {
      /* a transfer ended */
      fprintf(stderr, &quot;Transfer completed\n&quot;);
      curl_multi_remove_handle(multi, msg-&gt;easy_handle);
    }
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.9.6</p> <h2>RETURN VALUE</h2>
<p>This function returns a CURLMcode indicating success or error.</p>
<p>CURLM_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_multi_add_handle/">curl_multi_add_handle</a></b>(3), <b><a href="/docs/linux/man/3-curl_multi_cleanup/">curl_multi_cleanup</a></b>(3), <b><a href="/docs/linux/man/3-curl_multi_init/">curl_multi_init</a></b>(3)</p>
