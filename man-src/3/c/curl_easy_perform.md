---

title: "curl_easy_perform(3)"
name: "curl_easy_perform"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_easy_perform/"
description: "curl_easy_perform – perform a blocking network transfer"
---

<p>curl_easy_perform – perform a blocking network transfer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_perform(CURL *easy_handle);</code></pre><h2>DESCRIPTION</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_perform/">curl_easy_perform</a>(3)</i> performs a network transfer in a blocking manner and returns when done, or earlier if it fails. For non-blocking behavior, see <i><a href="/docs/linux/man/3-curl_multi_perform/">curl_multi_perform</a>(3)</i>.</p>
<p>Invoke this function after <i><a href="/docs/linux/man/3-curl_easy_init/">curl_easy_init</a>(3)</i> and all the <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> calls are made, and it performs the transfer as described in the options. It must be called with the same <b>easy_handle</b> as input as the <i><a href="/docs/linux/man/3-curl_easy_init/">curl_easy_init</a>(3)</i> call returned.</p>
<p>You can do any amount of calls to <i><a href="/docs/linux/man/3-curl_easy_perform/">curl_easy_perform</a>(3)</i> while using the same <b>easy_handle</b>. If you intend to transfer more than one file, you are even encouraged to do so. libcurl attempts to reuse existing connections for the following transfers, thus making the operations faster, less CPU intense and using less network resources. You probably want to use <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> between the invokes to set options for the following <i><a href="/docs/linux/man/3-curl_easy_perform/">curl_easy_perform</a>(3)</i> call.</p>
<p>You must never call this function simultaneously from two places using the same <b>easy_handle</b>. Let the function return first before invoking it another time. If you want parallel transfers, you must use several curl easy_handles.</p>
<p>A network transfer moves data to a peer or from a peer. An application tells libcurl how to receive data by setting the <i><a href="/docs/linux/man/3-curlopt_writefunction/">CURLOPT_WRITEFUNCTION</a>(3)</i> and <i><a href="/docs/linux/man/3-curlopt_writedata/">CURLOPT_WRITEDATA</a>(3)</i> options. To tell libcurl what data to send, there are a few more alternatives but two common ones are <i><a href="/docs/linux/man/3-curlopt_readfunction/">CURLOPT_READFUNCTION</a>(3)</i> and <i><a href="/docs/linux/man/3-curlopt_postfields/">CURLOPT_POSTFIELDS</a>(3)</i>.</p>
<p>While the <b>easy_handle</b> is added to a multi handle, it cannot be used by <i><a href="/docs/linux/man/3-curl_easy_perform/">curl_easy_perform</a>(3)</i>.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.1</p> <h2>RETURN VALUE</h2>
<p>This function returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>. If <i><a href="/docs/linux/man/3-curlopt_errorbuffer/">CURLOPT_ERRORBUFFER</a>(3)</i> was set with <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> there can be an error message stored in the error buffer when non-zero is returned.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_easy_init/">curl_easy_init</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3), <b><a href="/docs/linux/man/3-curl_multi_add_handle/">curl_multi_add_handle</a></b>(3), <b><a href="/docs/linux/man/3-curl_multi_perform/">curl_multi_perform</a></b>(3), <b><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a></b>(3)</p>
