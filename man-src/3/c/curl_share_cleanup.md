---

title: "curl_share_cleanup(3)"
name: "curl_share_cleanup"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_share_cleanup/"
description: "curl_share_cleanup – close a shared object"
---

<p>curl_share_cleanup – close a shared object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLSHcode curl_share_cleanup(CURLSH *share_handle);</code></pre><h2>DESCRIPTION</h2>
<p>This function deletes a shared object. The share handle cannot be used anymore when this function has been called. The share fails the call if it is still being used in any easy handle.</p>
<p>Passing in a NULL pointer in <i>share_handle</i> makes this function return immediately with no action.</p>
<p>Any use of the <b>share_handle</b> after this function has been called and have returned, is illegal.</p>
<p>For applications that use a share in several threads, it is critical that the destruction of the share is only done when all other threads have stopped using it. While libcurl tracks how many easy handles are using a share, it can not observe how many pointers to the share the application has.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURLSHcode sh;
  CURLSH *share = curl_share_init();
  sh = curl_share_setopt(share, CURLSHOPT_SHARE, CURL_LOCK_DATA_CONNECT);
  /* use the share, then ... */
  curl_share_cleanup(share);
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.10</p> <h2>RETURN VALUE</h2>
<p>CURLSHE_OK (zero) means that the option was set properly, non-zero means an error occurred as <i>&lt;curl/curl.h&gt;</i> defines. See the <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i> man page for the full list with descriptions. If an error occurs, then the share object is not deleted.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_share_init/">curl_share_init</a></b>(3), <b><a href="/docs/linux/man/3-curl_share_setopt/">curl_share_setopt</a></b>(3)</p>
