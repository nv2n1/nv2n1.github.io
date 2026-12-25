---
title: "curlopt_ioctldata(3)"
name: "curlopt_ioctldata"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_ioctldata/"
description: "curlopt_ioctldata – pointer passed to I/O callback"
---

<p>CURLOPT_IOCTLDATA – pointer passed to I/O callback</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_IOCTLDATA, void *pointer);</code></pre><h2>DESCRIPTION</h2>
<p>Pass the <i>pointer</i> that is untouched by libcurl and passed as the 3rd argument in the ioctl callback set with <i><a href="/docs/linux/man/3-curlopt_ioctlfunction/">CURLOPT_IOCTLFUNCTION</a>(3)</i>.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>#include &lt;unistd.h&gt; /* for lseek */
struct data {
  int fd; /* our file descriptor */
};
static curlioerr ioctl_callback(CURL *handle, int cmd, void *clientp)
{
  struct data *io = (struct data *)clientp;
  if(cmd == CURLIOCMD_RESTARTREAD) {
    lseek(io-&gt;fd, 0, SEEK_SET);
    return CURLIOE_OK;
  }
  return CURLIOE_UNKNOWNCMD;
}
int main(void)
{
  struct data ioctl_data;
  CURL *curl = curl_easy_init();
  if(curl) {
    curl_easy_setopt(curl, CURLOPT_IOCTLFUNCTION, ioctl_callback);
    curl_easy_setopt(curl, CURLOPT_IOCTLDATA, &amp;ioctl_data);
  }
}</pre> <h2>DEPRECATED</h2>
<p>Deprecated since 7.18.0.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.12.3</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_ioctlfunction/">CURLOPT_IOCTLFUNCTION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_seekfunction/">CURLOPT_SEEKFUNCTION</a></b>(3)</p>
