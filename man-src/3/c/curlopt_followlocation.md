---
title: "curlopt_followlocation(3)"
name: "curlopt_followlocation"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_followlocation/"
description: "curlopt_followlocation – follow HTTP 3xx redirects"
---

<p>CURLOPT_FOLLOWLOCATION – follow HTTP 3xx redirects</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_FOLLOWLOCATION, long mode);</code></pre><h2>DESCRIPTION</h2>
<p>This option tells the library to follow <i>Location:</i> header redirects that an HTTP server sends in a 30x response. The <i>Location:</i> header can specify a relative or an absolute URL to follow. The long parameter <i>mode</i> instructs how libcurl should act on subsequent requests.</p>
<p><i>mode</i> only had a single value (1L) for a long time that enables redirect following. Since 8.13.0, two additional modes are also supported. See below.</p>
<p>When following redirects, libcurl issues another request for the new URL and follows subsequent new <i>Location:</i> redirects all the way until no more such headers are returned or the maximum limit is reached. <i><a href="/docs/linux/man/3-curlopt_maxredirs/">CURLOPT_MAXREDIRS</a>(3)</i> is used to limit the number of redirects libcurl follows.</p>
<p>libcurl restricts what protocols it automatically follow redirects to. The accepted target protocols are set with <i>CURLOPT_REDIR_PROTOCOLS_STR(3)</i>. By default libcurl allows HTTP, HTTPS, FTP and FTPS on redirects.</p>
<p>When following a redirect, the specific 30x response code also dictates which request method libcurl uses in the subsequent request: For 301, 302 and 303 responses libcurl switches method from POST to GET unless <i><a href="/docs/linux/man/3-curlopt_postredir/">CURLOPT_POSTREDIR</a>(3)</i> instructs libcurl otherwise. All other redirect response codes make libcurl use the same method again.</p>
<p>When libcurl switches method to GET, it then uses that method without sending any request body. If it does not change the method, it sends the subsequent request the same way as the previous one; including the request body if one was provided.</p>
<p>For users who think the existing location following is too naive, too simple or lacking features, it is easy to instead implement your own redirect follow logic with the use of <i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i>'s <i>CURLINFO_REDIRECT_URL(3)</i> option instead of using <i><a href="/docs/linux/man/3-curlopt_followlocation/">CURLOPT_FOLLOWLOCATION</a>(3)</i>.</p>
<p>By default, libcurl only sends <i>Authorization:</i> or explicitly set <i>Cookie:</i> headers to the initial host given in the original URL, to avoid leaking username + password to other sites. <i><a href="/docs/linux/man/3-curlopt_unrestricted_auth/">CURLOPT_UNRESTRICTED_AUTH</a>(3)</i> is provided to change that behavior.</p>
<p>Due to the way HTTP works, almost any header can be made to contain data a client may not want to pass on to other servers than the initially intended host and for all other headers than the two mentioned above, there is no protection from this happening when libcurl is told to follow redirects.</p>
<p>Pick one of the following modes:</p>
<dl> 
<dt>CURLFOLLOW_ALL (1)</dt> 
<dd>Before 8.13.0 this bit had no name and 1L was the value to enable this option. This makes a set custom method be used in all HTTP requests, even after redirects.</dd> 
<dt>CURLFOLLOW_OBEYCODE (2)</dt> 
<dd>When there is a custom request method set with <i><a href="/docs/linux/man/3-curlopt_customrequest/">CURLOPT_CUSTOMREQUEST</a>(3)</i>, that set method replaces what libcurl would otherwise use. If a 301/302/303 response code is returned to signal a redirect, the method is changed from POST to <i>GET</i>. For 307/308, the custom method remains set and used. <p>Note that only POST (or a custom post) is changed to GET on 301/302, its not change PUT etc - and therefore also not when libcurl issues a custom PUT. A 303 response makes it switch to GET independently of the original method (except for HEAD).</p> <p>To control for which of the 301/302/303 status codes libcurl should <i>not</i> switch back to GET for when doing a custom POST (a POST transfer using a modified method), and instead keep the custom method, use <i><a href="/docs/linux/man/3-curlopt_postredir/">CURLOPT_POSTREDIR</a>(3)</i>.</p> <p>If you prefer a custom POST method to be reset to exactly the method <i>POST</i>, use CURLFOLLOW_FIRSTONLY instead.</p> </dd> 
<dt>CURLFOLLOW_FIRSTONLY (3)</dt> 
<dd>When there is a custom request method set with <i><a href="/docs/linux/man/3-curlopt_customrequest/">CURLOPT_CUSTOMREQUEST</a>(3)</i>, that set method replaces what libcurl would otherwise use in the first outgoing request only. The second request is then done according to the redirect response code. <p>If you prefer your custom method to remain in use after a 307/308 redirect, use CURLFOLLOW_OBEYCODE instead.</p> </dd>
</dl> <h2>NOTE</h2>
<p>Since libcurl changes method or not based on the specific HTTP response code, setting <i><a href="/docs/linux/man/3-curlopt_customrequest/">CURLOPT_CUSTOMREQUEST</a>(3)</i> while following redirects may change what libcurl would otherwise do and if not that carefully may even make it misbehave since <i><a href="/docs/linux/man/3-curlopt_customrequest/">CURLOPT_CUSTOMREQUEST</a>(3)</i> overrides the method libcurl would otherwise select internally.</p>
<p>Setting the CURLFOLLOW_OBEYCODE bit makes libcurl <i>not</i> use the custom set method after redirects for 301, 302 and 303 responses. Unless the <i><a href="/docs/linux/man/3-curlopt_postredir/">CURLOPT_POSTREDIR</a>(3)</i> bits are set for those status codes.</p> <h2>DEFAULT</h2>
<p>0, disabled</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    /* example.com is redirected, so we tell libcurl to follow redirection */
    curl_easy_setopt(curl, CURLOPT_FOLLOWLOCATION, 1L);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_REDIRECT_COUNT</b>(3), <b>CURLINFO_REDIRECT_URL</b>(3), <b><a href="/docs/linux/man/3-curlopt_postredir/">CURLOPT_POSTREDIR</a></b>(3), <b>CURLOPT_PROTOCOLS_STR</b>(3), <b>CURLOPT_REDIR_PROTOCOLS_STR</b>(3), <b><a href="/docs/linux/man/3-curlopt_unrestricted_auth/">CURLOPT_UNRESTRICTED_AUTH</a></b>(3)</p>
