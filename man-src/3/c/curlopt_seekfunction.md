---
title: "curlopt_seekfunction(3)"
name: "curlopt_seekfunction"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_seekfunction/"
description: "curlopt_seekfunction – user callback for seeking in input stream"
---

<p>CURLOPT_SEEKFUNCTION – user callback for seeking in input stream</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
/* These are the return codes for the seek callbacks */
#define CURL_SEEKFUNC_OK       0
#define CURL_SEEKFUNC_FAIL     1 /* fail the entire transfer */
#define CURL_SEEKFUNC_CANTSEEK 2 /* tell libcurl seeking cannot be done, so
                                    libcurl might try other means instead */
int seek_callback(void *clientp, curl_off_t offset, int origin);
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_SEEKFUNCTION, seek_callback);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to your callback function, which should match the prototype shown above.</p>
<p>This function gets called by libcurl to seek to a certain position in the input stream and can be used to fast forward a file in a resumed upload (instead of reading all uploaded bytes with the normal read function/callback). It is also called to rewind a stream when data has already been sent to the server and needs to be sent again. This may happen when doing an HTTP PUT or POST with a multi-pass authentication method, or when an existing HTTP connection is reused too late and the server closes the connection. The function shall work like <a href="/docs/linux/man/3-fseek/">fseek</a>(3) or <a href="/docs/linux/man/3-lseek/">lseek</a>(3) and it gets SEEK_SET, SEEK_CUR or SEEK_END as argument for <i>origin</i>, although libcurl currently only passes SEEK_SET.</p>
<p><i>clientp</i> is the pointer you set with <i><a href="/docs/linux/man/3-curlopt_seekdata/">CURLOPT_SEEKDATA</a>(3)</i>.</p>
<p>The callback function must return <i>CURL_SEEKFUNC_OK</i> on success, <i>CURL_SEEKFUNC_FAIL</i> to cause the upload operation to fail or <i>CURL_SEEKFUNC_CANTSEEK</i> to indicate that while the seek failed, libcurl is free to work around the problem if possible. The latter can sometimes be done by instead reading from the input or similar.</p>
<p>If you forward the input arguments directly to <a href="/docs/linux/man/3-fseek/">fseek</a>(3) or <a href="/docs/linux/man/3-lseek/">lseek</a>(3), note that the data type for <i>offset</i> is not the same as defined for curl_off_t on many systems.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects ftp, http and sftp</p> <h2>EXAMPLE</h2>
<pre>#include &lt;unistd.h&gt; /* for lseek */
struct data {
  int our_fd;
};
static int seek_cb(void *clientp, curl_off_t offset, int origin)
{
  struct data *d = (struct data *)clientp;
  lseek(d-&gt;our_fd, offset, origin);
  return CURL_SEEKFUNC_OK;
}
int main(void)
{
  struct data seek_data;
  CURL *curl = curl_easy_init();
  if(curl) {
    curl_easy_setopt(curl, CURLOPT_SEEKFUNCTION, seek_cb);
    curl_easy_setopt(curl, CURLOPT_SEEKDATA, &amp;seek_data);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.18.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_debugfunction/">CURLOPT_DEBUGFUNCTION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_ioctlfunction/">CURLOPT_IOCTLFUNCTION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_seekdata/">CURLOPT_SEEKDATA</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_stderr/">CURLOPT_STDERR</a></b>(3)</p>
