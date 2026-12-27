---
title: "CURLMOPT_QUICK_EXIT(3)"
name: "curlmopt_quick_exit"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlmopt_quick_exit/"
description: "CURLOPT_QUICK_EXIT – allow libcurl to exit quickly"
---

<p>CURLOPT_QUICK_EXIT – allow libcurl to exit quickly</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLMcode curl_multi_setopt(CURLM *handle, CURLMOPT_QUICK_EXIT,
                            long value);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long as a parameter, 1L meaning that when recovering from a timeout, libcurl should skip lengthy cleanups that are intended to avoid all kinds of leaks (threads etc.), as the caller program is about to call exit() anyway. This allows for a swift termination after a DNS timeout for example, by canceling and/or forgetting about a resolver thread, at the expense of a possible (though short-lived) leak of associated resources.</p> <h2>DEFAULT</h2>
<p>20.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURLM *m = curl_multi_init();
  /* do not join threads when cleaning up this multi handle */
  curl_multi_setopt(m, CURLMOPT_QUICK_EXIT, 1L);
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 8.20.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_multi_setopt/">curl_multi_setopt</a>(3)</i> returns a CURLMcode indicating success or error.</p>
<p>CURLM_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLOPT_QUICK_EXIT</b>(3)</p>
