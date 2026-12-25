---
title: "curlopt_tftp_blksize(3)"
name: "curlopt_tftp_blksize"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_tftp_blksize/"
description: "curlopt_tftp_blksize – TFTP block size"
---

<p>CURLOPT_TFTP_BLKSIZE – TFTP block size</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_TFTP_BLKSIZE, long blocksize);</code></pre><h2>DESCRIPTION</h2>
<p>Specify <i>blocksize</i> to use for TFTP data transmission. Valid range as per RFC 2348 is 8-65464 bytes. The default of 512 bytes is used if this option is not specified. The specified block size is only used if supported by the remote server. If the server does not return an option acknowledgment or returns an option acknowledgment with no block size, the default of 512 bytes is used.</p> <h2>DEFAULT</h2>
<p>512</p> <h2>PROTOCOLS</h2>
<p>This functionality affects tftp only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;tftp://example.com/bootimage&quot;);
    /* try using larger blocks */
    curl_easy_setopt(curl, CURLOPT_TFTP_BLKSIZE, 2048L);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.19.4</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_maxfilesize/">CURLOPT_MAXFILESIZE</a></b>(3)</p>
