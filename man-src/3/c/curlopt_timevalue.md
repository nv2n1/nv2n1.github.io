---
title: "curlopt_timevalue(3)"
name: "curlopt_timevalue"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_timevalue/"
description: "curlopt_timevalue – time value for conditional"
---

<p>CURLOPT_TIMEVALUE – time value for conditional</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_TIMEVALUE, long val);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long <i>val</i> as parameter. This should be the time counted as seconds since 1 Jan 1970, and the time is used in a condition as specified with <i><a href="/docs/linux/man/3-curlopt_timecondition/">CURLOPT_TIMECONDITION</a>(3)</i>.</p>
<p>On systems with 32-bit 'long' variables (such as Windows), this option cannot set dates beyond the year 2038. Consider <i>CURLOPT_TIMEVALUE_LARGE(3)</i> instead.</p> <h2>DEFAULT</h2>
<p>0</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    /* January 1, 2020 is 1577833200 */
    curl_easy_setopt(curl, CURLOPT_TIMEVALUE, 1577833200L);
    /* If-Modified-Since the above time stamp */
    curl_easy_setopt(curl, CURLOPT_TIMECONDITION, CURL_TIMECOND_IFMODSINCE);
    /* Perform the request */
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>HISTORY</h2>
<p><b>CURL_TIMECOND_</b>* enums became <i>long</i> types in 8.13.0, prior to this version a <i>long</i> cast was necessary when passed to <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i>.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_timecondition/">CURLOPT_TIMECONDITION</a></b>(3), <b>CURLOPT_TIMEVALUE_LARGE</b>(3)</p>
