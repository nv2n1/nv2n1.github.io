---
title: "CURLMINFO_XFERS_CURRENT(3)"
name: "curlminfo_xfers_current"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlminfo_xfers_current/"
description: "CURLMINFO_XFERS_CURRENT – Number of easy handles currently added"
---

<p>CURLMINFO_XFERS_CURRENT – Number of easy handles currently added</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLMcode curl_multi_get_offt(CURLM *handle, CURLMINFO_XFERS_CURRENT,
                              curl_off_t *pvalue);</code></pre><h2>DESCRIPTION</h2>
<p>Returns the number of easy handles currently added to the multi handle. This does not include already removed handles. It does include internal handles that get added for tasks (like resolving via DoH, for example).</p>
<p>For the total number of easy handles ever added to the multi, see <i>CURLMINFO_XFERS_ADDED(3)</i>.</p> <h2>DEFAULT</h2>
<p>n/a</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURLM *m = curl_multi_init();
  curl_off_t value;
  curl_multi_get_offt(m, CURLMINFO_XFERS_CURRENT, &amp;value);
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 8.16.0</p> <h2>RETURN VALUE</h2>
<p><i>curl_multi_get_offt(3)</i> returns a CURLMcode indicating success or error.</p>
<p>CURLM_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLMINFO_XFERS_PENDING</b>(3), <b>CURLMINFO_XFERS_RUNNING</b>(3)</p>
