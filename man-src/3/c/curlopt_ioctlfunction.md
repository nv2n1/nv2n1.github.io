---
title: "curlopt_ioctlfunction(3)"
name: "curlopt_ioctlfunction"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_ioctlfunction/"
description: "curlopt_ioctlfunction – callback for I/O operations"
---

<p>CURLOPT_IOCTLFUNCTION – callback for I/O operations</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
typedef enum {
  CURLIOE_OK,            /* I/O operation successful */
  CURLIOE_UNKNOWNCMD,    /* command was unknown to callback */
  CURLIOE_FAILRESTART,   /* failed to restart the read */
  CURLIOE_LAST           /* never use */
} curlioerr;
typedef enum {
  CURLIOCMD_NOP,         /* no operation */
  CURLIOCMD_RESTARTREAD, /* restart the read stream from start */
  CURLIOCMD_LAST         /* never use */
} curliocmd;
curlioerr ioctl_callback(CURL *handle, int cmd, void *clientp);
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_IOCTLFUNCTION, ioctl_callback);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to your callback function, which should match the prototype shown above.</p>
<p>This callback function gets called by libcurl when something special I/O-related needs to be done that the library cannot do by itself. For now, rewinding the read data stream is the only action it can request. The rewinding of the read data stream may be necessary when doing an HTTP PUT or POST with a multi-pass authentication method.</p>
<p>The callback <b>must</b> return <i>CURLIOE_UNKNOWNCMD</i> if the input <i>cmd</i> is not <i>CURLIOCMD_RESTARTREAD</i>.</p>
<p>The <i>clientp</i> argument to the callback is set with the <i><a href="/docs/linux/man/3-curlopt_ioctldata/">CURLOPT_IOCTLDATA</a>(3)</i> option.</p>
<p><b>This option is deprecated</b>. Do not use it. Use <i><a href="/docs/linux/man/3-curlopt_seekfunction/">CURLOPT_SEEKFUNCTION</a>(3)</i> instead to provide seeking. If <i><a href="/docs/linux/man/3-curlopt_seekfunction/">CURLOPT_SEEKFUNCTION</a>(3)</i> is set, this parameter is ignored when seeking.</p> <h2>DEFAULT</h2>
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
<p><b><a href="/docs/linux/man/3-curlopt_ioctldata/">CURLOPT_IOCTLDATA</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_seekfunction/">CURLOPT_SEEKFUNCTION</a></b>(3)</p>
