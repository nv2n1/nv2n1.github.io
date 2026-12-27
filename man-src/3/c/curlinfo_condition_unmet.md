---
title: "CURLINFO_CONDITION_UNMET(3)"
name: "curlinfo_condition_unmet"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlinfo_condition_unmet/"
description: "CURLINFO_CONDITION_UNMET – unmet time conditional or 304 HTTP response"
---

<p>CURLINFO_CONDITION_UNMET – unmet time conditional or 304 HTTP response</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_getinfo(CURL *handle, CURLINFO_CONDITION_UNMET,
                           long *unmet);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a long to receive the number 1 if the condition provided in the previous request did not match (see <i><a href="/docs/linux/man/3-curlopt_timecondition/">CURLOPT_TIMECONDITION</a>(3)</i>). Alas, if this returns a 1 you know that the reason you did not get data in return is because it did not fulfill the condition. The long this argument points to gets a zero stored if the condition instead was met. This can also return 1 if the server responded with a 304 HTTP status code, for example after sending a custom &quot;If-Match-*&quot; header.</p> <h2>PROTOCOLS</h2>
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
    if(result == CURLE_OK) {
      /* check the time condition */
      long unmet;
      result = curl_easy_getinfo(curl, CURLINFO_CONDITION_UNMET, &amp;unmet);
      if(result == CURLE_OK) {
        printf(&quot;The time condition was %sfulfilled\n&quot;, unmet ? &quot;NOT&quot; : &quot;&quot;);
      }
    }
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.19.4</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_timecondition/">CURLOPT_TIMECONDITION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_timevalue/">CURLOPT_TIMEVALUE</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3)</p>
