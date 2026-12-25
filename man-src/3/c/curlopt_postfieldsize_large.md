---
title: "curlopt_postfieldsize_large(3)"
name: "curlopt_postfieldsize_large"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_postfieldsize_large/"
description: "curlopt_postfieldsize_large – size of POST data pointed to"
---

<p>CURLOPT_POSTFIELDSIZE_LARGE – size of POST data pointed to</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_POSTFIELDSIZE_LARGE,
                          curl_off_t size);</code></pre><h2>DESCRIPTION</h2>
<p>If you want to post static data to the server without having libcurl do a strlen() to measure the data size, this option must be used. When this option is used you can post fully binary data, which otherwise is likely to fail. If this size is set to -1, libcurl uses strlen() to get the size or relies on the <i><a href="/docs/linux/man/3-curlopt_readfunction/">CURLOPT_READFUNCTION</a>(3)</i> (if used) to signal the end of data.</p> <h2>DEFAULT</h2>
<p>-1</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http, mqtt and rtsp</p> <h2>EXAMPLE</h2>
<pre>extern char *large_chunk; /* pointer to somewhere */
int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    const char *data = large_chunk;
    curl_off_t length_of_data = 12345; /* set somehow */
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    /* size of the POST data */
    curl_easy_setopt(curl, CURLOPT_POSTFIELDSIZE_LARGE, length_of_data);
    curl_easy_setopt(curl, CURLOPT_POSTFIELDS, data);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.11.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_copypostfields/">CURLOPT_COPYPOSTFIELDS</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_postfields/">CURLOPT_POSTFIELDS</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_postfieldsize/">CURLOPT_POSTFIELDSIZE</a></b>(3)</p>
