---
title: "curlopt_readdata(3)"
name: "curlopt_readdata"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_readdata/"
description: "curlopt_readdata – pointer passed to the read callback"
---

<p>CURLOPT_READDATA – pointer passed to the read callback</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_READDATA, void *pointer);</code></pre><h2>DESCRIPTION</h2>
<p>Data <i>pointer</i> to pass to the file read function. If you use the <i><a href="/docs/linux/man/3-curlopt_readfunction/">CURLOPT_READFUNCTION</a>(3)</i> option, this is the pointer you get as input in the fourth argument to the callback.</p>
<p>If you do not specify a read callback but instead rely on the default internal read function, this data must be a valid readable FILE * (cast to 'void *').</p>
<p>If you are using libcurl as a DLL on Windows, you must use the <i><a href="/docs/linux/man/3-curlopt_readfunction/">CURLOPT_READFUNCTION</a>(3)</i> callback if you set this option, otherwise you might experience crashes.</p> <h2>DEFAULT</h2>
<p>stdin</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>struct MyData {
  void *custom;
};
int main(void)
{
  CURL *curl = curl_easy_init();
  struct MyData this;
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    /* pass pointer that gets passed in to the
       CURLOPT_READFUNCTION callback */
    curl_easy_setopt(curl, CURLOPT_READDATA, &amp;this);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>HISTORY</h2>
<p>This option was once known by the older name CURLOPT_INFILE, the name <i><a href="/docs/linux/man/3-curlopt_readdata/">CURLOPT_READDATA</a>(3)</i> was introduced in 7.9.7.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.9.7</p> <h2>RETURN VALUE</h2>
<p>This returns CURLE_OK.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_headerdata/">CURLOPT_HEADERDATA</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_readfunction/">CURLOPT_READFUNCTION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_writedata/">CURLOPT_WRITEDATA</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_writefunction/">CURLOPT_WRITEFUNCTION</a></b>(3)</p>
