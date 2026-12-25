---
title: "curlopt_infilesize(3)"
name: "curlopt_infilesize"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_infilesize/"
description: "curlopt_infilesize – size of the input file to send off"
---

<p>CURLOPT_INFILESIZE – size of the input file to send off</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_INFILESIZE, long filesize);</code></pre><h2>DESCRIPTION</h2>
<p>When uploading a file to a remote site, <i>filesize</i> should be used to tell libcurl what the expected size of the input file is. This value must be passed as a long. See also <i><a href="/docs/linux/man/3-curlopt_infilesize_large/">CURLOPT_INFILESIZE_LARGE</a>(3)</i> for sending files larger than 2GB.</p>
<p>For uploading using SCP, this option or <i><a href="/docs/linux/man/3-curlopt_infilesize_large/">CURLOPT_INFILESIZE_LARGE</a>(3)</i> is mandatory.</p>
<p>To unset this value again, set it to -1.</p>
<p>Using <i><a href="/docs/linux/man/3-curlopt_upload/">CURLOPT_UPLOAD</a>(3)</i> to an HTTP/1.1 server and this value set to -1, makes libcurl do a chunked transfer-encoded upload.</p>
<p>When sending emails using SMTP, this command can be used to specify the optional SIZE parameter for the MAIL FROM command.</p>
<p>This option does not limit how much data libcurl actually sends, as that is controlled entirely by what the read callback returns, but telling one value and sending a different amount may lead to errors.</p> <h2>DEFAULT</h2>
<p>Unset</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>#define FILE_SIZE 12345L
int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    long uploadsize = FILE_SIZE;
    curl_easy_setopt(curl, CURLOPT_URL,
                     &quot;ftp://example.com/destination.tar.gz&quot;);
    curl_easy_setopt(curl, CURLOPT_UPLOAD, 1L);
    curl_easy_setopt(curl, CURLOPT_INFILESIZE, uploadsize);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>HISTORY</h2>
<p>SMTP support added in 7.23.0</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_CONTENT_LENGTH_UPLOAD_T</b>(3), <b><a href="/docs/linux/man/3-curlopt_infilesize_large/">CURLOPT_INFILESIZE_LARGE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_upload/">CURLOPT_UPLOAD</a></b>(3)</p>
