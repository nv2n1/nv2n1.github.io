---
title: "CURLOPT_HSTSREADDATA(3)"
name: "curlopt_hstsreaddata"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_hstsreaddata/"
description: "CURLOPT_HSTSREADDATA – pointer passed to the HSTS read callback"
---

<p>CURLOPT_HSTSREADDATA – pointer passed to the HSTS read callback</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_HSTSREADDATA, void *pointer);</code></pre><h2>DESCRIPTION</h2>
<p>Data <i>pointer</i> to pass to the HSTS read function. If you use the <i>CURLOPT_HSTSREADFUNCTION(3)</i> option, this is the pointer you get as input in the 3rd argument to the callback.</p>
<p>This option does not enable HSTS, you need to use <i>CURLOPT_HSTS_CTRL(3)</i> to do that.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>struct MyData {
  void *custom;
};
static CURLSTScode hsts_cb(CURL *easy, struct curl_hstsentry *sts,
                           void *clientp)
{
  /* populate the struct as documented */
  return CURLSTS_OK;
}
int main(void)
{
  CURL *curl = curl_easy_init();
  struct MyData this;
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;http://example.com&quot;);
    /* pass pointer that gets passed in to the
       CURLOPT_HSTSREADFUNCTION callback */
    curl_easy_setopt(curl, CURLOPT_HSTSREADDATA, &amp;this);
    /* set HSTS read callback */
    curl_easy_setopt(curl, CURLOPT_HSTSREADFUNCTION, hsts_cb);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.74.0</p> <h2>RETURN VALUE</h2>
<p>This returns CURLE_OK.</p> <h2>SEE ALSO</h2>
<p><b>CURLOPT_HSTS</b>(3), <b>CURLOPT_HSTSREADFUNCTION</b>(3), <b>CURLOPT_HSTSWRITEDATA</b>(3), <b>CURLOPT_HSTSWRITEFUNCTION</b>(3)</p>
