---
title: "curlopt_append(3)"
name: "curlopt_append"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_append/"
description: "curlopt_append – append to the remote file"
---

<p>CURLOPT_APPEND – append to the remote file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_APPEND, long append);</code></pre><h2>DESCRIPTION</h2>
<p>A long parameter set to 1 tells the library to append to the remote file instead of overwrite it. This is only useful when uploading to an FTP site.</p> <h2>DEFAULT</h2>
<p>0 (disabled)</p> <h2>PROTOCOLS</h2>
<p>This functionality affects ftp and sftp</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;ftp://example.com/dir/to/newfile&quot;);
    curl_easy_setopt(curl, CURLOPT_UPLOAD, 1L);
    curl_easy_setopt(curl, CURLOPT_APPEND, 1L);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>HISTORY</h2>
<p>This option was known as CURLOPT_FTPAPPEND up to 7.16.4</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.17.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_dirlistonly/">CURLOPT_DIRLISTONLY</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_resume_from/">CURLOPT_RESUME_FROM</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_upload/">CURLOPT_UPLOAD</a></b>(3)</p>
