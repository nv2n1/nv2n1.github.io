---
title: "curlopt_xferinfodata(3)"
name: "curlopt_xferinfodata"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_xferinfodata/"
description: "curlopt_xferinfodata – pointer passed to the progress callback"
---

<p>CURLOPT_XFERINFODATA – pointer passed to the progress callback</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_XFERINFODATA, void *pointer);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a <i>pointer</i> that is untouched by libcurl and passed as the first argument in the progress callback set with <i><a href="/docs/linux/man/3-curlopt_xferinfofunction/">CURLOPT_XFERINFOFUNCTION</a>(3)</i>.</p>
<p>This is an alias for <i><a href="/docs/linux/man/3-curlopt_progressdata/">CURLOPT_PROGRESSDATA</a>(3)</i>.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>struct progress {
  char *private;
  size_t size;
};
static int progress_cb(void *clientp,
                       curl_off_t dltotal,
                       curl_off_t dlnow,
                       curl_off_t ultotal,
                       curl_off_t ulnow)
{
  struct progress *memory = clientp;
  printf(&quot;private ptr: %p\n&quot;, memory-&gt;private);
  /* use the values */
  return 0; /* all is good */
}
int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    struct progress data;
    /* pass struct to callback */
    curl_easy_setopt(curl, CURLOPT_XFERINFODATA, &amp;data);
    curl_easy_setopt(curl, CURLOPT_XFERINFOFUNCTION, progress_cb);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.32.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_noprogress/">CURLOPT_NOPROGRESS</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_verbose/">CURLOPT_VERBOSE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_xferinfofunction/">CURLOPT_XFERINFOFUNCTION</a></b>(3)</p>
