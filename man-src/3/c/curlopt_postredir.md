---
title: "curlopt_postredir(3)"
name: "curlopt_postredir"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_postredir/"
description: "curlopt_postredir – how to act on an HTTP POST redirect"
---

<p>CURLOPT_POSTREDIR – how to act on an HTTP POST redirect</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_POSTREDIR,
                          long bitmask);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a bitmask to control how libcurl acts on redirects after POSTs that get a 301, 302 or 303 response back. A parameter with bit 0 set (value <b>CURL_REDIR_POST_301</b>) tells the library to not convert POST requests into GET requests when following a 301 redirection. Setting bit 1 (value <b>CURL_REDIR_POST_302</b>) makes libcurl maintain the request method after a 302 redirect whilst setting bit 2 (value <b>CURL_REDIR_POST_303</b>) makes libcurl maintain the request method after a 303 redirect. The value <b>CURL_REDIR_POST_ALL</b> is a convenience define that sets all three bits.</p>
<p>The non-RFC behavior is ubiquitous in web browsers, so the library does the conversion by default to maintain consistency. A server may require a POST to remain a POST after such a redirection. This option is meaningful only when setting <i><a href="/docs/linux/man/3-curlopt_followlocation/">CURLOPT_FOLLOWLOCATION</a>(3)</i>.</p>
<p>This option affects transfers where libcurl has been told to use HTTP POST using for example <i><a href="/docs/linux/man/3-curlopt_post/">CURLOPT_POST</a>(3)</i> or <i>CURLOPT_MIMEPOST(3)</i> and not if the method has merely been modified with <i><a href="/docs/linux/man/3-curlopt_customrequest/">CURLOPT_CUSTOMREQUEST</a>(3)</i>.</p> <h2>DEFAULT</h2>
<p>0</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    /* a silly POST example */
    curl_easy_setopt(curl, CURLOPT_POSTFIELDS, &quot;data=true&quot;);
    /* example.com is redirected, so we tell libcurl to send POST on 301,
       302 and 303 HTTP response codes */
    curl_easy_setopt(curl, CURLOPT_POSTREDIR, CURL_REDIR_POST_ALL);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>HISTORY</h2>
<p>This option was known as CURLOPT_POST301 up to 7.19.0 as it only supported the 301 then. CURL_REDIR_POST_303 was added in 7.26.0.</p>
<p><b>CURL_REDIR_</b>* macros became <i>long</i> types in 8.16.0, prior to this version a <i>long</i> cast was necessary when passed to <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i>.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.19.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_EFFECTIVE_METHOD</b>(3), <b>CURLINFO_REDIRECT_COUNT</b>(3), <b><a href="/docs/linux/man/3-curlopt_followlocation/">CURLOPT_FOLLOWLOCATION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_maxredirs/">CURLOPT_MAXREDIRS</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_postfields/">CURLOPT_POSTFIELDS</a></b>(3)</p>
