---

title: "curl_easy_cleanup(3)"
name: "curl_easy_cleanup"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_easy_cleanup/"
description: "curl_easy_cleanup – free an easy handle"
---

<p>curl_easy_cleanup – free an easy handle</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
void curl_easy_cleanup(CURL *handle);</code></pre><h2>DESCRIPTION</h2>
<p>This function is the opposite of <i><a href="/docs/linux/man/3-curl_easy_init/">curl_easy_init</a>(3)</i>. It closes down and frees all resources previously associated with this easy handle.</p>
<p>This call closes all connections this handle has used and possibly has kept open until now unless the easy handle was attached to a multi handle while doing the transfers. Do not call this function if you intend to transfer more files, reusing handles is a key to good performance with libcurl.</p>
<p>Occasionally you may get your progress callback or header callback called from within <i><a href="/docs/linux/man/3-curl_easy_cleanup/">curl_easy_cleanup</a>(3)</i> (if previously set for the handle using <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i>). Like if libcurl decides to shut down the connection and the protocol is of a kind that requires a command/response sequence before disconnect. Examples of such protocols are FTP, POP3 and IMAP.</p>
<p>Any use of the easy <b>handle</b> after this function has been called and have returned, is illegal.</p>
<p>To close an easy handle that has been used with the multi interface, make sure to first call <i><a href="/docs/linux/man/3-curl_multi_remove_handle/">curl_multi_remove_handle</a>(3)</i> to remove it from the multi handle before it is closed.</p>
<p>Passing in a NULL pointer in <i>handle</i> makes this function return immediately with no action.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    result = curl_easy_perform(curl);
    if(result != CURLE_OK)
      printf(&quot;error: %s\n&quot;, curl_easy_strerror(result));
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.1</p> <h2>RETURN VALUE</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_easy_duphandle/">curl_easy_duphandle</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_init/">curl_easy_init</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_reset/">curl_easy_reset</a></b>(3), <b><a href="/docs/linux/man/3-curl_multi_cleanup/">curl_multi_cleanup</a></b>(3), <b><a href="/docs/linux/man/3-curl_multi_remove_handle/">curl_multi_remove_handle</a></b>(3)</p>
