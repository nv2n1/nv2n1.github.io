---
title: "curlopt_writefunction(3)"
name: "curlopt_writefunction"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_writefunction/"
description: "curlopt_writefunction – callback for writing received data"
---

<p>CURLOPT_WRITEFUNCTION – callback for writing received data</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
size_t write_callback(char *ptr, size_t size, size_t nmemb, void *userdata);
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_WRITEFUNCTION, write_callback);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to your callback function, which should match the prototype shown above.</p>
<p>This callback function gets called by libcurl as soon as there is data received that needs to be saved. For most transfers, this callback gets called many times and each invoke delivers another chunk of data. <i>ptr</i> points to the delivered data, and the size of that data is <i>nmemb</i>; <i>size</i> is always 1.</p>
<p>The data passed to this function is not null-terminated.</p>
<p>The callback function is passed as much data as possible in all invokes, but you must not make any assumptions. It may be one byte, it may be thousands. The maximum amount of body data that is passed to the write callback is defined in the curl.h header file: <i>CURL_MAX_WRITE_SIZE</i> (the usual default is 16K). If <i><a href="/docs/linux/man/3-curlopt_header/">CURLOPT_HEADER</a>(3)</i> is enabled, which makes header data get passed to the write callback, you can get up to <i>CURL_MAX_HTTP_HEADER</i> bytes of header data passed into it. This usually means 100K.</p>
<p>This function may be called with zero bytes data if the transferred file is empty.</p>
<p>Set the <i>userdata</i> argument with the <i><a href="/docs/linux/man/3-curlopt_writedata/">CURLOPT_WRITEDATA</a>(3)</i> option.</p>
<p>Your callback should return the number of bytes actually taken care of. If that amount differs from the amount passed to your callback function, it signals an error condition to the library. This causes the transfer to get aborted and the libcurl function used returns <i>CURLE_WRITE_ERROR</i>.</p>
<p>You can also abort the transfer by returning CURL_WRITEFUNC_ERROR (added in 7.87.0), which makes <i>CURLE_WRITE_ERROR</i> get returned.</p>
<p>If the callback function returns CURL_WRITEFUNC_PAUSE it pauses this transfer. See <i><a href="/docs/linux/man/3-curl_easy_pause/">curl_easy_pause</a>(3)</i> for further details.</p>
<p>Set this option to NULL to get the internal default function used instead of your callback. The internal default function writes the data to the FILE * given with <i><a href="/docs/linux/man/3-curlopt_writedata/">CURLOPT_WRITEDATA</a>(3)</i>.</p>
<p>This option does not enable HSTS, you need to use <i>CURLOPT_HSTS_CTRL(3)</i> to do that.</p> <h2>DEFAULT</h2>
<p><a href="/docs/linux/man/3-fwrite/">fwrite</a>(3)</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>#include &lt;stdlib.h&gt; /* for realloc */
#include &lt;string.h&gt; /* for memcpy */
struct memory {
  char *response;
  size_t size;
};
static size_t cb(char *data, size_t size, size_t nmemb, void *clientp)
{
  size_t realsize = nmemb;
  struct memory *mem = (struct memory *)clientp;
  char *ptr = realloc(mem-&gt;response, mem-&gt;size + realsize + 1);
  if(!ptr)
    return 0;  /* out of memory */
  mem-&gt;response = ptr;
  memcpy(&amp;(mem-&gt;response[mem-&gt;size]), data, realsize);
  mem-&gt;size += realsize;
  mem-&gt;response[mem-&gt;size] = 0;
  return realsize;
}
int main(void)
{
  struct memory chunk = { 0 };
  CURLcode result;
  CURL *curl = curl_easy_init();
  if(curl) {
    /* send all data to this function */
    curl_easy_setopt(curl, CURLOPT_WRITEFUNCTION, cb);
    /* we pass our 'chunk' struct to the callback function */
    curl_easy_setopt(curl, CURLOPT_WRITEDATA, (void *)&amp;chunk);
    /* send a request */
    result = curl_easy_perform(curl);
    /* remember to free the buffer */
    free(chunk.response);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>HISTORY</h2>
<p>Support for the CURL_WRITEFUNC_PAUSE return code was added in version 7.18.0.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.1</p> <h2>RETURN VALUE</h2>
<p>This returns CURLE_OK.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_headerfunction/">CURLOPT_HEADERFUNCTION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_readfunction/">CURLOPT_READFUNCTION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_writedata/">CURLOPT_WRITEDATA</a></b>(3)</p>
