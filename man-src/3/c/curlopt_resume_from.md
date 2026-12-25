---
title: "curlopt_resume_from(3)"
name: "curlopt_resume_from"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_resume_from/"
description: "curlopt_resume_from – offset to resume transfer from"
---

<p>CURLOPT_RESUME_FROM – offset to resume transfer from</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_RESUME_FROM, long from);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long as parameter. It contains the offset in number of bytes that you want the transfer to start from. Set this option to 0 to make the transfer start from the beginning (effectively disabling resume). For FTP, set this option to -1 to make the transfer start from the end of the target file (useful to continue an interrupted upload).</p>
<p>When doing uploads with FTP, the resume position is where in the local/source file libcurl should try to resume the upload from and it then appends the source file to the remote target file.</p>
<p>If you need to resume a transfer beyond the 2GB limit, use <i><a href="/docs/linux/man/3-curlopt_resume_from_large/">CURLOPT_RESUME_FROM_LARGE</a>(3)</i> instead.</p> <h2>DEFAULT</h2>
<p>0, not used</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    long size_of_file = 6789;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;ftp://example.com&quot;);
    /* resume upload at byte index 200 */
    curl_easy_setopt(curl, CURLOPT_RESUME_FROM, 200L);
    /* ask for upload */
    curl_easy_setopt(curl, CURLOPT_UPLOAD, 1L);
    /* set total data amount to expect */
    curl_easy_setopt(curl, CURLOPT_INFILESIZE, size_of_file);
    /* Perform the request */
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_infilesize/">CURLOPT_INFILESIZE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_range/">CURLOPT_RANGE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_resume_from_large/">CURLOPT_RESUME_FROM_LARGE</a></b>(3)</p>
