---
title: "CURLMINFO_XFERS_DONE(3)"
name: "curlminfo_xfers_done"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlminfo_xfers_done/"
description: "CURLMINFO_XFERS_DONE – Number of finished unprocessed easy handles"
---

<p>CURLMINFO_XFERS_DONE – Number of finished unprocessed easy handles</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLMcode curl_multi_get_offt(CURLM *handle, CURLMINFO_XFERS_DONE,
                              curl_off_t *pvalue);</code></pre><h2>DESCRIPTION</h2>
<p>The number of easy handles currently finished, but not yet processed via <i><a href="/docs/linux/man/3-curl_multi_info_read/">curl_multi_info_read</a>(3)</i>.</p> <h2>DEFAULT</h2>
<p>n/a</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURLM *m = curl_multi_init();
  curl_off_t value;
  curl_multi_get_offt(m, CURLMINFO_XFERS_DONE, &amp;value);
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 8.16.0</p> <h2>RETURN VALUE</h2>
<p><i>curl_multi_get_offt(3)</i> returns a CURLMcode indicating success or error.</p>
<p>CURLM_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLMINFO_XFERS_CURRENT</b>(3), <b>CURLMINFO_XFERS_RUNNING</b>(3)</p>
