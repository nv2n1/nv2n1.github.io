---
title: "curlopt_chunk_bgn_function(3)"
name: "curlopt_chunk_bgn_function"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_chunk_bgn_function/"
description: "curlopt_chunk_bgn_function – callback before a transfer with FTP wildcard match"
---

<p>CURLOPT_CHUNK_BGN_FUNCTION – callback before a transfer with FTP wildcard match</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
struct curl_fileinfo {
  char *filename;
  curlfiletype filetype;
  time_t time;   /* always zero */
  unsigned int perm;
  int uid;
  int gid;
  curl_off_t size;
  long int hardlinks;
  struct {
    /* If some of these fields is not NULL, it is a pointer to b_data. */
    char *time;
    char *perm;
    char *user;
    char *group;
    char *target; /* pointer to the target filename of a symlink */
  } strings;
  unsigned int flags;
  /* used internally */
  char *b_data;
  size_t b_size;
  size_t b_used;
};
long chunk_bgn_callback(const void *transfer_info, void *ptr,
                        int remains);
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_CHUNK_BGN_FUNCTION,
                          chunk_bgn_callback);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to your callback function, which should match the prototype shown above.</p>
<p>This callback function gets called by libcurl before a part of the stream is going to be transferred (if the transfer supports chunks).</p>
<p>The <i>transfer_info</i> pointer points to a <b>curl_fileinfo</b> struct with details about the file that is about to get transferred.</p>
<p>This callback makes sense only when using the <i><a href="/docs/linux/man/3-curlopt_wildcardmatch/">CURLOPT_WILDCARDMATCH</a>(3)</i> option for now.</p>
<p>The target of transfer_info parameter is a &quot;feature depended&quot; structure. For the FTP wildcard download, the target is <b>curl_fileinfo</b> structure (see <i>curl/curl.h</i>). The parameter <i>ptr</i> is a pointer given by <i><a href="/docs/linux/man/3-curlopt_chunk_data/">CURLOPT_CHUNK_DATA</a>(3)</i>. The parameter remains contains number of chunks remaining per the transfer. If the feature is not available, the parameter has zero value.</p>
<p>Return <i>CURL_CHUNK_BGN_FUNC_OK</i> if everything is fine, <i>CURL_CHUNK_BGN_FUNC_SKIP</i> if you want to skip the concrete chunk or <i>CURL_CHUNK_BGN_FUNC_FAIL</i> to tell libcurl to stop if some error occurred.</p> <h2>DEFAULT</h2>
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
<p><b><a href="/docs/linux/man/3-curlopt_chunk_end_function/">CURLOPT_CHUNK_END_FUNCTION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_wildcardmatch/">CURLOPT_WILDCARDMATCH</a></b>(3)</p>
