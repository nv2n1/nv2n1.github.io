---
title: "curlopt_timecondition(3)"
name: "curlopt_timecondition"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_timecondition/"
description: "curlopt_timecondition – select condition for a time request"
---

<p>CURLOPT_TIMECONDITION – select condition for a time request</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_TIMECONDITION, long cond);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long as parameter. This defines how the <i><a href="/docs/linux/man/3-curlopt_timevalue/">CURLOPT_TIMEVALUE</a>(3)</i> time value is treated. You can set this parameter to <i>CURL_TIMECOND_IFMODSINCE</i> or <i>CURL_TIMECOND_IFUNMODSINCE</i>.</p>
<p>The last modification time of a file is not always known and in such instances this feature has no effect even if the given time condition would not have been met. <i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> with the <i>CURLINFO_CONDITION_UNMET</i> option can be used after a transfer to learn if a zero-byte successful &quot;transfer&quot; was due to this condition not matching.</p> <h2>DEFAULT</h2>
<p>CURL_TIMECOND_NONE (0)</p> <h2>PROTOCOLS</h2>
<p>This functionality affects file, ftp and http</p> <h2>EXAMPLE</h2>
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
<p><b>CURLINFO_FILETIME</b>(3), <b><a href="/docs/linux/man/3-curlopt_timevalue/">CURLOPT_TIMEVALUE</a></b>(3)</p>
