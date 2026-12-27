---
title: "CURLOPT_HSTSWRITEDATA(3)"
name: "curlopt_hstswritedata"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_hstswritedata/"
description: "CURLOPT_HSTSWRITEDATA – pointer passed to the HSTS write callback"
---

<p>CURLOPT_HSTSWRITEDATA – pointer passed to the HSTS write callback</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_HSTSWRITEDATA, void *pointer);</code></pre><h2>DESCRIPTION</h2>
<p>Data <i>pointer</i> to pass to the HSTS write function. If you use the <i>CURLOPT_HSTSWRITEFUNCTION(3)</i> option, this is the pointer you get as input in the fourth argument to the callback.</p>
<p>This option does not enable HSTS, you need to use <i>CURLOPT_HSTS_CTRL(3)</i> to do that.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>struct MyData {
  void *custom;
};
int main(void)
{
  CURL *curl = curl_easy_init();
  struct MyData this;
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;http://example.com&quot;);
    /* pass pointer that gets passed in to the
       CURLOPT_HSTSWRITEFUNCTION callback */
    curl_easy_setopt(curl, CURLOPT_HSTSWRITEDATA, &amp;this);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.74.0</p> <h2>RETURN VALUE</h2>
<p>This returns CURLE_OK.</p> <h2>SEE ALSO</h2>
<p><b>CURLOPT_HSTS</b>(3), <b>CURLOPT_HSTSREADDATA</b>(3), <b>CURLOPT_HSTSREADFUNCTION</b>(3), <b>CURLOPT_HSTSWRITEFUNCTION</b>(3)</p>
