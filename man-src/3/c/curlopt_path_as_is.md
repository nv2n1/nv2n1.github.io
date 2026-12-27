---
title: "CURLOPT_PATH_AS_IS(3)"
name: "curlopt_path_as_is"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_path_as_is/"
description: "CURLOPT_PATH_AS_IS – do not handle dot-dot sequences"
---

<p>CURLOPT_PATH_AS_IS – do not handle dot-dot sequences</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_PATH_AS_IS, long leaveit);</code></pre><h2>DESCRIPTION</h2>
<p>Set the long <i>leaveit</i> to 1, to explicitly tell libcurl to not alter the given path before passing it on to the server.</p>
<p>This instructs libcurl to NOT squash sequences of &quot;/../&quot; or &quot;/./&quot; that may exist in the URL's path part and that is supposed to be removed according to RFC 3986 section 5.2.4.</p>
<p>Some server implementations are known to (erroneously) require the dot-dot sequences to remain in the path and some clients want to pass these on in order to try out server implementations.</p>
<p>By default libcurl normalizes such sequences before using the path.</p>
<p>This is a request for the <i>first</i> request libcurl issues. When following redirects, it may no longer apply.</p>
<p>The corresponding flag for the <i>curl_url_set(3)</i> function is called <b>CURLU_PATH_AS_IS</b>.</p> <h2>DEFAULT</h2>
<p>0</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL,
                     &quot;https://example.com/../../etc/password&quot;);
    curl_easy_setopt(curl, CURLOPT_PATH_AS_IS, 1L);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.42.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_debugfunction/">CURLOPT_DEBUGFUNCTION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_stderr/">CURLOPT_STDERR</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_url/">CURLOPT_URL</a></b>(3), <b>curl_url_set</b>(3)</p>
