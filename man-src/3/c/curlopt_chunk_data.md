---
title: "curlopt_chunk_data(3)"
name: "curlopt_chunk_data"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_chunk_data/"
description: "curlopt_chunk_data – pointer passed to the FTP chunk callbacks"
---

<p>CURLOPT_CHUNK_DATA – pointer passed to the FTP chunk callbacks</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_CHUNK_DATA, void *pointer);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a <i>pointer</i> that is untouched by libcurl and passed as the ptr argument to the <i><a href="/docs/linux/man/3-curlopt_chunk_bgn_function/">CURLOPT_CHUNK_BGN_FUNCTION</a>(3)</i> and <i><a href="/docs/linux/man/3-curlopt_chunk_end_function/">CURLOPT_CHUNK_END_FUNCTION</a>(3)</i>.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects ftp only</p> <h2>EXAMPLE</h2>
<pre>#include &lt;stdio.h&gt;
struct callback_data {
  FILE *output;
};
static long file_is_coming(struct curl_fileinfo *finfo,
                           void *ptr,
                           int remains)
{
  struct callback_data *data = ptr;
  printf(&quot;%3d %40s %10luB &quot;, remains, finfo-&gt;filename,
         (unsigned long)finfo-&gt;size);
  switch(finfo-&gt;filetype) {
  case CURLFILETYPE_DIRECTORY:
    printf(&quot; DIR\n&quot;);
    break;
  case CURLFILETYPE_FILE:
    printf(&quot;FILE &quot;);
    break;
  default:
    printf(&quot;OTHER\n&quot;);
    break;
  }
  if(finfo-&gt;filetype == CURLFILETYPE_FILE) {
    /* do not transfer files &gt;= 50B */
    if(finfo-&gt;size &gt; 50) {
      printf(&quot;SKIPPED\n&quot;);
      return CURL_CHUNK_BGN_FUNC_SKIP;
    }
    data-&gt;output = fopen(finfo-&gt;filename, &quot;wb&quot;);
    if(!data-&gt;output) {
      return CURL_CHUNK_BGN_FUNC_FAIL;
    }
  }
  return CURL_CHUNK_BGN_FUNC_OK;
}
int main()
{
  /* data for callback */
  struct callback_data callback_info;
  CURL *curl = curl_easy_init();
  /* callback is called before download of concrete file started */
  curl_easy_setopt(curl, CURLOPT_CHUNK_BGN_FUNCTION, file_is_coming);
  curl_easy_setopt(curl, CURLOPT_CHUNK_DATA, &amp;callback_info);
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.21.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_chunk_bgn_function/">CURLOPT_CHUNK_BGN_FUNCTION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_wildcardmatch/">CURLOPT_WILDCARDMATCH</a></b>(3)</p>
