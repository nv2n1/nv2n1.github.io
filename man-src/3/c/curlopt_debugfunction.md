---
title: "curlopt_debugfunction(3)"
name: "curlopt_debugfunction"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_debugfunction/"
description: "curlopt_debugfunction – debug callback"
---

<p>CURLOPT_DEBUGFUNCTION – debug callback</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
typedef enum {
  CURLINFO_TEXT = 0,
  CURLINFO_HEADER_IN,    /* 1 */
  CURLINFO_HEADER_OUT,   /* 2 */
  CURLINFO_DATA_IN,      /* 3 */
  CURLINFO_DATA_OUT,     /* 4 */
  CURLINFO_SSL_DATA_IN,  /* 5 */
  CURLINFO_SSL_DATA_OUT, /* 6 */
  CURLINFO_END
} curl_infotype;
int debug_callback(CURL *handle,
                   curl_infotype type,
                   char *data,
                   size_t size,
                   void *clientp);
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_DEBUGFUNCTION,
                          debug_callback);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to your callback function, which should match the prototype shown above.</p>
<p><i><a href="/docs/linux/man/3-curlopt_debugfunction/">CURLOPT_DEBUGFUNCTION</a>(3)</i> replaces the standard debug function used when <i><a href="/docs/linux/man/3-curlopt_verbose/">CURLOPT_VERBOSE</a>(3)</i> is in effect. This callback receives debug information, as specified in the <i>type</i> argument. This function must return 0. The <i>data</i> pointed to by the char * passed to this function is not null-terminated, but is exactly of the <i>size</i> as told by the <i>size</i> argument.</p>
<p><b>WARNING:</b> this callback may receive sensitive contents from headers and data, including information sent as <b>CURLINFO_TEXT</b>.</p>
<p>The <i>clientp</i> argument is the pointer set with <i><a href="/docs/linux/man/3-curlopt_debugdata/">CURLOPT_DEBUGDATA</a>(3)</i>.</p>
<p>Available <b>curl_infotype</b> values:</p>
<dl> 
<dt>CURLINFO_TEXT</dt> 
<dd>The data is informational text.</dd> 
<dt>CURLINFO_HEADER_IN</dt> 
<dd>The data is header (or header-like) data received from the peer.</dd> 
<dt>CURLINFO_HEADER_OUT</dt> 
<dd>The data is header (or header-like) data sent to the peer.</dd> 
<dt>CURLINFO_DATA_IN</dt> 
<dd>The data is the unprocessed protocol data received from the peer. Even if the data is encoded or compressed, it is not provided decoded nor decompressed to this callback. If you need the data in decoded and decompressed form, use <i><a href="/docs/linux/man/3-curlopt_writefunction/">CURLOPT_WRITEFUNCTION</a>(3)</i>.</dd> 
<dt>CURLINFO_DATA_OUT</dt> 
<dd>The data is protocol data sent to the peer.</dd> 
<dt>CURLINFO_SSL_DATA_OUT</dt> 
<dd>The data is SSL/TLS (binary) data sent to the peer.</dd> 
<dt>CURLINFO_SSL_DATA_IN</dt> 
<dd>The data is SSL/TLS (binary) data received from the peer.</dd>
</dl>
<p><b>WARNING:</b> This callback may be called with the curl <i>handle</i> set to an internal handle. (Added in 8.4.0)</p>
<p>If you need to distinguish your curl <i>handle</i> from internal handles then set <i><a href="/docs/linux/man/3-curlopt_private/">CURLOPT_PRIVATE</a>(3)</i> on your handle.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>static void dump(const char *text,
                 FILE *stream, unsigned char *ptr, size_t size)
{
  size_t i;
  size_t c;
  unsigned int width = 0x10;
  fprintf(stream, &quot;%s, %lu bytes (0x%lx)\n&quot;,
          text, (long)size, (long)size);
  for(i = 0; i &lt; size; i += width) {
    fprintf(stream, &quot;%4.4lx: &quot;, (long)i);
    /* show hex to the left */
    for(c = 0; c &lt; width; c++) {
      if(i + c &lt; size)
        fprintf(stream, &quot;%02x &quot;, ptr[i + c]);
      else
        fputs(&quot;   &quot;, stream);
    }
    /* show data on the right */
    for(c = 0; (c &lt; width) &amp;&amp; (i + c &lt; size); c++) {
      char x = (ptr[i + c] &gt;= 0x20 &amp;&amp; ptr[i + c] &lt; 0x80) ? ptr[i + c] : '.';
      fputc(x, stream);
    }
    fputc('\n', stream); /* newline */
  }
}
static int my_trace(CURL *handle, curl_infotype type,
                    char *data, size_t size,
                    void *clientp)
{
  const char *text;
  (void)handle;
  (void)clientp;
  switch(type) {
  case CURLINFO_TEXT:
    fputs(&quot;== Info: &quot;, stderr);
    fwrite(data, size, 1, stderr);
    return 0;
  default: /* in case a new one is introduced to shock us */
    return 0;
  case CURLINFO_HEADER_OUT:
    text = &quot;=&gt; Send header&quot;;
    break;
  case CURLINFO_DATA_OUT:
    text = &quot;=&gt; Send data&quot;;
    break;
  case CURLINFO_SSL_DATA_OUT:
    text = &quot;=&gt; Send SSL data&quot;;
    break;
  case CURLINFO_HEADER_IN:
    text = &quot;&lt;= Recv header&quot;;
    break;
  case CURLINFO_DATA_IN:
    text = &quot;&lt;= Recv data&quot;;
    break;
  case CURLINFO_SSL_DATA_IN:
    text = &quot;&lt;= Recv SSL data&quot;;
    break;
  }
  dump(text, stderr, (unsigned char *)data, size);
  return 0;
}
int main(void)
{
  CURL *curl;
  CURLcode result;
  curl = curl_easy_init();
  if(curl) {
    curl_easy_setopt(curl, CURLOPT_DEBUGFUNCTION, my_trace);
    /* the DEBUGFUNCTION has no effect until we enable VERBOSE */
    curl_easy_setopt(curl, CURLOPT_VERBOSE, 1L);
    /* example.com is redirected, so we tell libcurl to follow redirection */
    curl_easy_setopt(curl, CURLOPT_FOLLOWLOCATION, 1L);
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    result = curl_easy_perform(curl);
    /* Check for errors */
    if(result != CURLE_OK)
      fprintf(stderr, &quot;curl_easy_perform() failed: %s\n&quot;,
              curl_easy_strerror(result));
    /* always cleanup */
    curl_easy_cleanup(curl);
  }
  return 0;
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.9.6</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_CONN_ID</b>(3), <b>CURLINFO_XFER_ID</b>(3), <b><a href="/docs/linux/man/3-curlopt_debugdata/">CURLOPT_DEBUGDATA</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_verbose/">CURLOPT_VERBOSE</a></b>(3), <b>curl_global_trace</b>(3)</p>
