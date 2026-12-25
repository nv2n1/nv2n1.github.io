---
title: "curlopt_put(3)"
name: "curlopt_put"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_put/"
description: "curlopt_put – make an HTTP PUT request"
---

<p>CURLOPT_PUT – make an HTTP PUT request</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_PUT, long put);</code></pre><h2>DESCRIPTION</h2>
<p>A parameter set to 1 tells the library to use HTTP PUT to transfer data. The data should be set with <i><a href="/docs/linux/man/3-curlopt_readdata/">CURLOPT_READDATA</a>(3)</i> and <i><a href="/docs/linux/man/3-curlopt_infilesize/">CURLOPT_INFILESIZE</a>(3)</i>.</p>
<p>This option is <b>deprecated</b> since version 7.12.1. Use <i><a href="/docs/linux/man/3-curlopt_upload/">CURLOPT_UPLOAD</a>(3)</i>.</p> <h2>DEFAULT</h2>
<p>0, disabled</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>static size_t read_cb(char *ptr, size_t size, size_t nmemb, void *userdata)
{
  FILE *src = userdata;
  /* copy as much data as possible into the 'ptr' buffer, but no more than
     'size' * 'nmemb' bytes */
  size_t retcode = fread(ptr, size, nmemb, src);
  return retcode;
}
int main(void)
{
  CURL *curl;
  FILE *src = fopen(&quot;local-file&quot;, &quot;r&quot;);
  if(!src)
    return 1;
  curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_off_t fsize = 123456; /* set this to the size of the input file */
    /* we want to use our own read function */
    curl_easy_setopt(curl, CURLOPT_READFUNCTION, read_cb);
    /* enable PUT */
    curl_easy_setopt(curl, CURLOPT_PUT, 1L);
    /* specify target */
    curl_easy_setopt(curl, CURLOPT_URL, &quot;ftp://example.com/dir/to/newfile&quot;);
    /* now specify which pointer to pass to our callback */
    curl_easy_setopt(curl, CURLOPT_READDATA, src);
    /* Set the size of the file to upload */
    curl_easy_setopt(curl, CURLOPT_INFILESIZE_LARGE, (curl_off_t)fsize);
    /* Now run off and do what you have been told */
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
  fclose(src);
}</pre> <h2>DEPRECATED</h2>
<p>Deprecated since 7.12.1.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_httpget/">CURLOPT_HTTPGET</a></b>(3), <b>CURLOPT_MIMEPOST</b>(3), <b><a href="/docs/linux/man/3-curlopt_postfields/">CURLOPT_POSTFIELDS</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_upload/">CURLOPT_UPLOAD</a></b>(3)</p>
