---
title: "curlopt_errorbuffer(3)"
name: "curlopt_errorbuffer"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_errorbuffer/"
description: "curlopt_errorbuffer – error buffer for error messages"
---

<p>CURLOPT_ERRORBUFFER – error buffer for error messages</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_ERRORBUFFER, char *buf);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a char pointer to a buffer that libcurl may use to store human readable error messages on failures or problems. This may be more helpful than the single return code from <i><a href="/docs/linux/man/3-curl_easy_perform/">curl_easy_perform</a>(3)</i> and related functions. The buffer must be at least <b>CURL_ERROR_SIZE</b> bytes big.</p>
<p>You must keep the associated buffer available until libcurl no longer needs it. Failing to do so might cause odd behavior or even crashes. libcurl might need it until you call <i><a href="/docs/linux/man/3-curl_easy_cleanup/">curl_easy_cleanup</a>(3)</i> or you set the same option again to use a different pointer.</p>
<p>libcurl initializes the contents of the error buffer to an empty string before performing a transfer.</p>
<p>Do not attempt to set the contents of the buffer yourself, including in any callbacks you write that may be called by libcurl. The library may overwrite the buffer after your callback returns.</p>
<p>Consider <i><a href="/docs/linux/man/3-curlopt_verbose/">CURLOPT_VERBOSE</a>(3)</i> and <i><a href="/docs/linux/man/3-curlopt_debugfunction/">CURLOPT_DEBUGFUNCTION</a>(3)</i> to better debug and trace why errors happen.</p>
<p>Using this option multiple times makes the last set pointer override the previous ones. Set it to NULL to disable its use again.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>#include &lt;string.h&gt; /* for strlen() */
int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    char errbuf[CURL_ERROR_SIZE];
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    /* provide a buffer to store errors in */
    curl_easy_setopt(curl, CURLOPT_ERRORBUFFER, errbuf);
    /* set the error buffer as empty before performing a request */
    errbuf[0] = 0;
    /* perform the request */
    result = curl_easy_perform(curl);
    /* if the request did not complete correctly, show the error
    information. if no detailed error information was written to errbuf
    show the more generic information from curl_easy_strerror instead.
    */
    if(result != CURLE_OK) {
      size_t len = strlen(errbuf);
      fprintf(stderr, &quot;\nlibcurl: (%d) &quot;, result);
      if(len)
        fprintf(stderr, &quot;%s%s&quot;, errbuf,
                ((errbuf[len - 1] != '\n') ? &quot;\n&quot; : &quot;&quot;));
      else
        fprintf(stderr, &quot;%s\n&quot;, curl_easy_strerror(result));
    }
  }
}</pre> <h2>HISTORY</h2>
<p>Before curl 7.60.0, if an error code was returned but there was no error detail the buffer was untouched: not initialized.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_debugfunction/">CURLOPT_DEBUGFUNCTION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_verbose/">CURLOPT_VERBOSE</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_strerror/">curl_easy_strerror</a></b>(3), <b><a href="/docs/linux/man/3-curl_multi_strerror/">curl_multi_strerror</a></b>(3), <b><a href="/docs/linux/man/3-curl_share_strerror/">curl_share_strerror</a></b>(3), <b>curl_url_strerror</b>(3)</p>
