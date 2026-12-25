---

title: "curl_formget(3)"
name: "curl_formget"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_formget/"
description: "curl_formget – serialize a multipart form POST chain"
---

<p>curl_formget – serialize a multipart form POST chain</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
int curl_formget(struct curl_httppost * form, void *userp,
                 curl_formget_callback append);</code></pre><h2>DESCRIPTION</h2>
<p>The form API (including this function) is deprecated since libcurl 7.56.0.</p>
<p>curl_formget() serializes data previously built with <i><a href="/docs/linux/man/3-curl_formadd/">curl_formadd</a>(3)</i>. It accepts a void pointer as second argument named <i>userp</i> which is passed as the first argument to the curl_formget_callback function.</p>

<pre>typedef size_t (*curl_formget_callback)(void *userp, const char *buf,
                                        size_t len);</pre>
<p>The <i>curl_formget_callback</i> is invoked for each part of the HTTP POST chain. The character buffer passed to the callback must not be freed. The callback should return the buffer length passed to it on success.</p>
<p>If the <b>CURLFORM_STREAM</b> option is used in the formpost, it prevents <i><a href="/docs/linux/man/3-curl_formget/">curl_formget</a>(3)</i> from working until you have performed the actual HTTP request. This, because first then does libcurl known which actual read callback to use.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>size_t print_httppost_callback(void *arg, const char *buf, size_t len)
{
  fwrite(buf, len, 1, stdout);
  *((size_t *)arg) += len;
  return len;
}
size_t print_httppost(struct curl_httppost *post)
{
  size_t total_size = 0;
  if(curl_formget(post, &amp;total_size, print_httppost_callback)) {
    return (size_t)-1;
  }
  return total_size;
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.15.5</p> <h2>RETURN VALUE</h2>
<p>0 means everything was OK, non-zero means an error occurred</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_formadd/">curl_formadd</a></b>(3), <b>curl_mime_init</b>(3)</p>
