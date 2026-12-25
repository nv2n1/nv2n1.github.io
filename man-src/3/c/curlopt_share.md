---
title: "curlopt_share(3)"
name: "curlopt_share"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_share/"
description: "curlopt_share – share handle to use"
---

<p>CURLOPT_SHARE – share handle to use</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_SHARE, CURLSH *share);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a <i>share</i> handle as a parameter. The share handle must have been created by a previous call to <i><a href="/docs/linux/man/3-curl_share_init/">curl_share_init</a>(3)</i>. Setting this option, makes this curl handle use the data from the shared handle instead of keeping the data to itself. This enables several curl handles to share data. If the curl handles are used simultaneously in multiple threads, you <b>must</b> use the locking methods in the share handle. See <i><a href="/docs/linux/man/3-curl_share_setopt/">curl_share_setopt</a>(3)</i> for details.</p>
<p>If you add a share that is set to share cookies, your easy handle uses that cookie cache and get the cookie engine enabled. If you stop sharing an object that was using cookies (or change to another object that does not share cookies), the easy handle gets its cookie engine disabled.</p>
<p>Data that the share object is not set to share is dealt with the usual way, as if no share was used.</p>
<p>Set this option to NULL again to stop using that share object.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  CURL *curl2 = curl_easy_init(); /* a second handle */
  if(curl) {
    CURLcode result;
    CURLSH *shobject = curl_share_init();
    curl_share_setopt(shobject, CURLSHOPT_SHARE, CURL_LOCK_DATA_COOKIE);
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    curl_easy_setopt(curl, CURLOPT_COOKIEFILE, &quot;&quot;);
    curl_easy_setopt(curl, CURLOPT_SHARE, shobject);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
    /* the second handle shares cookies from the first */
    curl_easy_setopt(curl2, CURLOPT_URL, &quot;https://example.com/second&quot;);
    curl_easy_setopt(curl2, CURLOPT_COOKIEFILE, &quot;&quot;);
    curl_easy_setopt(curl2, CURLOPT_SHARE, shobject);
    result = curl_easy_perform(curl2);
    curl_easy_cleanup(curl2);
    curl_share_cleanup(shobject);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.10</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_cookie/">CURLOPT_COOKIE</a></b>(3), <b>CURLSHOPT_SHARE</b>(3)</p>
