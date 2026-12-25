---
title: "curlopt_interleavedata(3)"
name: "curlopt_interleavedata"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_interleavedata/"
description: "curlopt_interleavedata – pointer passed to RTSP interleave callback"
---

<p>CURLOPT_INTERLEAVEDATA – pointer passed to RTSP interleave callback</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_INTERLEAVEDATA, void *pointer);</code></pre><h2>DESCRIPTION</h2>
<p>This is the userdata <i>pointer</i> that is passed to <i><a href="/docs/linux/man/3-curlopt_interleavefunction/">CURLOPT_INTERLEAVEFUNCTION</a>(3)</i> when interleaved RTP data is received. If the interleave function callback is not set, this pointer is not used anywhere.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects rtsp only</p> <h2>EXAMPLE</h2>
<pre>struct local {
  void *custom;
};
static size_t rtp_write(void *ptr, size_t size, size_t nmemb, void *userp)
{
  struct local *l = userp;
  printf(&quot;my pointer: %p\n&quot;, l-&gt;custom);
  /* take care of the packet in 'ptr', then return... */
  return size * nmemb;
}
int main(void)
{
  struct local rtp_data;
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_INTERLEAVEFUNCTION, rtp_write);
    curl_easy_setopt(curl, CURLOPT_INTERLEAVEDATA, &amp;rtp_data);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.20.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_interleavefunction/">CURLOPT_INTERLEAVEFUNCTION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_rtsp_request/">CURLOPT_RTSP_REQUEST</a></b>(3)</p>
