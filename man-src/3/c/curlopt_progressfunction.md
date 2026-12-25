---
title: "curlopt_progressfunction(3)"
name: "curlopt_progressfunction"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_progressfunction/"
description: "curlopt_progressfunction – progress meter callback"
---

<p>CURLOPT_PROGRESSFUNCTION – progress meter callback</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
int progress_callback(void *clientp,
                      double dltotal,
                      double dlnow,
                      double ultotal,
                      double ulnow);
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_PROGRESSFUNCTION,
                          progress_callback);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to your callback function, which should match the prototype shown above.</p>
<p>This option is deprecated and we encourage users to use the newer <i><a href="/docs/linux/man/3-curlopt_xferinfofunction/">CURLOPT_XFERINFOFUNCTION</a>(3)</i> instead, if you can.</p>
<p>This function gets called by libcurl instead of its internal equivalent with a frequent interval. While data is being transferred it is invoked frequently, and during slow periods like when nothing is being transferred it can slow down to about one call per second.</p>
<p><i>clientp</i> is the pointer set with <i><a href="/docs/linux/man/3-curlopt_progressdata/">CURLOPT_PROGRESSDATA</a>(3)</i>, it is not used by libcurl but is only passed along from the application to the callback.</p>
<p>The callback gets told how much data libcurl is about to transfer and has transferred, in number of bytes. <i>dltotal</i> is the total number of bytes libcurl expects to download in this transfer. <i>dlnow</i> is the number of bytes downloaded so far. <i>ultotal</i> is the total number of bytes libcurl expects to upload in this transfer. <i>ulnow</i> is the number of bytes uploaded so far.</p>
<p>Unknown/unused argument values passed to the callback are be set to zero (like if you only download data, the upload size remains 0). Many times the callback is called one or more times first, before it knows the data sizes so a program must be made to handle that.</p>
<p>Return zero from the callback if everything is fine.</p>
<p>If your callback function returns CURL_PROGRESSFUNC_CONTINUE it causes libcurl to continue executing the default progress function.</p>
<p>Return 1 from this callback to make libcurl abort the transfer and return <i>CURLE_ABORTED_BY_CALLBACK</i>.</p>
<p>If you transfer data with the multi interface, this function is not called during periods of idleness unless you call the appropriate libcurl function that performs transfers.</p>
<p><i><a href="/docs/linux/man/3-curlopt_noprogress/">CURLOPT_NOPROGRESS</a>(3)</i> must be set to 0 to make this function actually get called.</p> <h2>DEFAULT</h2>
<p>NULL. libcurl has an internal progress meter. That is rarely wanted by users.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>struct progress {
  char *private;
  size_t size;
};
static int progress_callback(void *clientp,
                             double dltotal,
                             double dlnow,
                             double ultotal,
                             double ulnow)
{
  struct progress *memory = clientp;
  printf(&quot;private: %p\n&quot;, memory-&gt;private);
  /* use the values */
  return 0; /* all is good */
}
int main(void)
{
  struct progress data;
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    /* pass struct to callback */
    curl_easy_setopt(curl, CURLOPT_PROGRESSDATA, &amp;data);
    curl_easy_setopt(curl, CURLOPT_PROGRESSFUNCTION, progress_callback);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>DEPRECATED</h2>
<p>Deprecated since 7.32.0.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_noprogress/">CURLOPT_NOPROGRESS</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_verbose/">CURLOPT_VERBOSE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_xferinfofunction/">CURLOPT_XFERINFOFUNCTION</a></b>(3)</p>
