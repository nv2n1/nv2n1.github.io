---
title: "curlopt_interleavefunction(3)"
name: "curlopt_interleavefunction"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_interleavefunction/"
description: "curlopt_interleavefunction – callback for RTSP interleaved data"
---

<p>CURLOPT_INTERLEAVEFUNCTION – callback for RTSP interleaved data</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
size_t interleave_callback(void *ptr, size_t size, size_t nmemb,
                           void *userdata);
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_INTERLEAVEFUNCTION,
                          interleave_callback);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to your callback function, which should match the prototype shown above.</p>
<p>This callback function gets called by libcurl as soon as it has received interleaved RTP data. This function gets called for each $ block and therefore contains exactly one upper-layer protocol unit (e.g. one RTP packet). curl writes the interleaved header as well as the included data for each call. The first byte is always an ASCII dollar sign. The dollar sign is followed by a one byte channel identifier and then a 2 byte integer length in network byte order. See RFC 2326 Section 10.12 for more information on how RTP interleaving behaves. If unset or set to NULL, curl uses the default write function.</p>
<p>Interleaved RTP poses some challenges for the client application. Since the stream data is sharing the RTSP control connection, it is critical to service the RTP in a timely fashion. If the RTP data is not handled quickly, subsequent response processing may become unreasonably delayed and the connection may close. The application may use <i>CURL_RTSPREQ_RECEIVE</i> to service RTP data when no requests are desired. If the application makes a request, (e.g. <i>CURL_RTSPREQ_PAUSE</i>) then the response handler processes any pending RTP data before marking the request as finished.</p>
<p>The <i><a href="/docs/linux/man/3-curlopt_interleavedata/">CURLOPT_INTERLEAVEDATA</a>(3)</i> is passed in the <i>userdata</i> argument in the callback.</p>
<p>Your callback should return the number of bytes actually taken care of. If that amount differs from the amount passed to your callback function, it signals an error condition to the library. This causes the transfer to abort and the libcurl function used returns <i>CURLE_WRITE_ERROR</i>.</p>
<p>You can also abort the transfer by returning CURL_WRITEFUNC_ERROR. (7.87.0)</p> <h2>DEFAULT</h2>
<p>NULL, the interleave data is then passed to the regular write function: <i><a href="/docs/linux/man/3-curlopt_writefunction/">CURLOPT_WRITEFUNCTION</a>(3)</i>.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects rtsp only</p> <h2>EXAMPLE</h2>
<pre>struct local {
  void *custom;
};
static size_t rtp_write(void *ptr, size_t size, size_t nmemb, void *userp)
{
  struct local *l = userp;
  printf(&quot;our ptr: %p\n&quot;, l-&gt;custom);
  /* take care of the packet in 'ptr', then return... */
  return size * nmemb;
}
int main(void)
{
  struct local rtp_data;
  CURL *curl = curl_easy_init();
  if(curl) {
    curl_easy_setopt(curl, CURLOPT_INTERLEAVEFUNCTION, rtp_write);
    curl_easy_setopt(curl, CURLOPT_INTERLEAVEDATA, &amp;rtp_data);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.20.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_interleavedata/">CURLOPT_INTERLEAVEDATA</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_rtsp_request/">CURLOPT_RTSP_REQUEST</a></b>(3)</p>
