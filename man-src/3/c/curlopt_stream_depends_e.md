---
title: "CURLOPT_STREAM_DEPENDS_E(3)"
name: "curlopt_stream_depends_e"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_stream_depends_e/"
description: "CURLOPT_STREAM_DEPENDS_E – stream this transfer depends on exclusively"
---

<p>CURLOPT_STREAM_DEPENDS_E – stream this transfer depends on exclusively</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_STREAM_DEPENDS_E,
                          CURL *dephandle);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a <i>CURL</i> pointer in <i>dephandle</i> to identify the stream within the same connection that this stream is depending upon exclusively. That means it depends on it and sets the Exclusive bit.</p>
<p>The spec says &quot;Including a dependency expresses a preference to allocate resources to the identified stream rather than to the dependent stream.&quot;</p>
<p>Setting a dependency with the exclusive flag for a reprioritized stream causes all the dependencies of the new parent stream to become dependent on the reprioritized stream.</p>
<p>This option can be set during transfer.</p>
<p><i>dephandle</i> must not be the same as <i>handle</i>, that makes this function return an error. It must be another easy handle, and it also needs to be a handle of a transfer that is about to be sent over the same HTTP/2 connection for this option to have an actual effect.</p>
<p>Since version 8.21.0 setting this option no longer has an effect. HTTP/2 stream dependencies were introduced in RFC 7540 and then later deprecated in RFC 9113.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  CURL *curl2 = curl_easy_init(); /* a second handle */
  if(curl) {
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/one&quot;);
    /* the second depends on the first */
    curl_easy_setopt(curl2, CURLOPT_URL, &quot;https://example.com/two&quot;);
    curl_easy_setopt(curl2, CURLOPT_STREAM_DEPENDS_E, curl);
    /* then add both to a multi handle and transfer them */
  }
}</pre> <h2>DEPRECATED</h2>
<p>Deprecated since 8.21.0.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.46.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlmopt_pipelining/">CURLMOPT_PIPELINING</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_http_version/">CURLOPT_HTTP_VERSION</a></b>(3), <b>CURLOPT_STREAM_DEPENDS</b>(3), <b>CURLOPT_STREAM_WEIGHT</b>(3)</p>
