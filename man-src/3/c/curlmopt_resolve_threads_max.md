---
title: "CURLMOPT_RESOLVE_THREADS_MAX(3)"
name: "curlmopt_resolve_threads_max"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlmopt_resolve_threads_max/"
description: "CURLMOPT_RESOLVE_THREADS_MAX – max threads for threaded DNS resolver"
---

<p>CURLMOPT_RESOLVE_THREADS_MAX – max threads for threaded DNS resolver</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLMcode curl_multi_setopt(CURLM *handle, CURLMOPT_RESOLVE_THREADS_MAX,
                            long amount);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long for the <b>amount</b>. The set number is used as the maximum number of threads to be used for the threaded DNS resolver. It has to be a positive number in the range of 32 bits.</p>
<p>When libcurl is built with a threaded resolver, which is the default on many systems, it uses a thread pool to lookup addresses and other properties of hostnames so other transfers are not blocked by this.</p>
<p>Threads are started on demand to perform the resolving and shut down again after a period of inactivity. When the maximum number of threads is reached, outstanding resolves are held in a queue and served when a thread becomes available.</p>
<p>The default maximum is expected to work fine for many situations. Application may override it using this option for the multi handle.</p>
<p>Changing this value while there are resolves in progress is possible. Increasing the value takes effect right away. Lowering the value does not close down any resolves, but ends threads above the new maximum once the resolving is done.</p> <h2>DEFAULT</h2>
<p>20.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURLM *m = curl_multi_init();
  /* never use more than 5 threads for resolving */
  curl_multi_setopt(m, CURLMOPT_RESOLVE_THREADS_MAX, 5L);
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 8.20.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_multi_setopt/">curl_multi_setopt</a>(3)</i> returns a CURLMcode indicating success or error.</p>
<p>CURLM_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_ipresolve/">CURLOPT_IPRESOLVE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_resolve/">CURLOPT_RESOLVE</a></b>(3)</p>
