---
title: "curlopt_seekdata(3)"
name: "curlopt_seekdata"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_seekdata/"
description: "curlopt_seekdata – pointer passed to the seek callback"
---

<p>CURLOPT_SEEKDATA – pointer passed to the seek callback</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_SEEKDATA, void *pointer);</code></pre><h2>DESCRIPTION</h2>
<p>Data <i>pointer</i> to pass to the seek callback function. If you use the <i><a href="/docs/linux/man/3-curlopt_seekfunction/">CURLOPT_SEEKFUNCTION</a>(3)</i> option, this is the pointer you get as input.</p> <h2>DEFAULT</h2>
<p>If you do not set this, NULL is passed to the callback.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects ftp, http and sftp</p> <h2>EXAMPLE</h2>
<pre>#include &lt;unistd.h&gt; /* for lseek() */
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
<p>Added in curl 7.18.0</p>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_debugfunction/">CURLOPT_DEBUGFUNCTION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_ioctlfunction/">CURLOPT_IOCTLFUNCTION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_seekfunction/">CURLOPT_SEEKFUNCTION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_stderr/">CURLOPT_STDERR</a></b>(3)</p>
