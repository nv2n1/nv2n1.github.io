---
title: "curlopt_chunk_end_function(3)"
name: "curlopt_chunk_end_function"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_chunk_end_function/"
description: "curlopt_chunk_end_function – callback after a transfer with FTP wildcard match"
---

<p>CURLOPT_CHUNK_END_FUNCTION – callback after a transfer with FTP wildcard match</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
long chunk_end_callback(void *ptr);
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_CHUNK_END_FUNCTION,
                          chunk_end_callback);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to your callback function, which should match the prototype shown above.</p>
<p>This function gets called by libcurl as soon as a part of the stream has been transferred (or skipped).</p>
<p>Return <i>CURL_CHUNK_END_FUNC_OK</i> if everything is fine or <b>CURL_CHUNK_END_FUNC_FAIL</b> to tell the lib to stop if some error occurred.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects ftp only</p> <h2>EXAMPLE</h2>
<pre>#include &lt;stdio.h&gt;
struct callback_data {
  FILE *output;
};
static long file_is_downloaded(void *ptr)
{
  struct callback_data *data = ptr;
  if(data-&gt;output) {
    fclose(data-&gt;output);
    data-&gt;output = 0x0;
  }
  return CURL_CHUNK_END_FUNC_OK;
}
int main()
{
  /* data for callback */
  struct callback_data callback_info;
  CURL *curl = curl_easy_init();
  curl_easy_setopt(curl, CURLOPT_CHUNK_END_FUNCTION, file_is_downloaded);
  curl_easy_setopt(curl, CURLOPT_CHUNK_DATA, &amp;callback_info);
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.21.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_chunk_bgn_function/">CURLOPT_CHUNK_BGN_FUNCTION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_wildcardmatch/">CURLOPT_WILDCARDMATCH</a></b>(3)</p>
