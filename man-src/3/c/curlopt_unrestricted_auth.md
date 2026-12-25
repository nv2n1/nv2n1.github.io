---
title: "curlopt_unrestricted_auth(3)"
name: "curlopt_unrestricted_auth"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_unrestricted_auth/"
description: "curlopt_unrestricted_auth – send credentials to other hosts too"
---

<p>CURLOPT_UNRESTRICTED_AUTH – send credentials to other hosts too</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_UNRESTRICTED_AUTH,
                          long goahead);</code></pre><h2>DESCRIPTION</h2>
<p>Set the long <i>gohead</i> parameter to 1L to make libcurl continue to send authentication (user+password) credentials or explicitly set cookie headers when following locations, even when the host changes. This option is meaningful only when setting <i><a href="/docs/linux/man/3-curlopt_followlocation/">CURLOPT_FOLLOWLOCATION</a>(3)</i>.</p>
<p>Further, when this option is not used or set to <b>0L</b>, libcurl does not send custom nor internally generated <i>Authentication:</i> or <i>Cookie:</i> headers on requests done to other hosts than the one used for the initial URL. Another host means that one or more of hostname, protocol scheme or port number changed.</p>
<p>By default, libcurl only sends <i>Authentication:</i> or explicitly set <i>Cookie:</i> headers to the initial host as given in the original URL, to avoid leaking username + password to other sites.</p>
<p>This option should be used with caution: when curl follows redirects it blindly fetches the next URL as instructed by the server. Setting <i><a href="/docs/linux/man/3-curlopt_unrestricted_auth/">CURLOPT_UNRESTRICTED_AUTH</a>(3)</i> to 1L makes curl trust the server and sends possibly sensitive credentials to any host the server points to, possibly again and again as the following hosts can keep redirecting to new hosts.</p>
<p>Due to the way HTTP works, almost any header can be made to contain data a client may not want to pass on to other servers than the initially intended host and for all other headers than the two mentioned above, there is no protection from this happening when libcurl is told to follow redirects.</p> <h2>DEFAULT</h2>
<p>0</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    curl_easy_setopt(curl, CURLOPT_FOLLOWLOCATION, 1L);
    curl_easy_setopt(curl, CURLOPT_UNRESTRICTED_AUTH, 1L);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.10.4</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_REDIRECT_COUNT</b>(3), <b><a href="/docs/linux/man/3-curlopt_followlocation/">CURLOPT_FOLLOWLOCATION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_maxredirs/">CURLOPT_MAXREDIRS</a></b>(3), <b>CURLOPT_REDIR_PROTOCOLS_STR</b>(3), <b><a href="/docs/linux/man/3-curlopt_userpwd/">CURLOPT_USERPWD</a></b>(3)</p>
