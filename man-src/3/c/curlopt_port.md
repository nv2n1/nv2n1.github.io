---
title: "curlopt_port(3)"
name: "curlopt_port"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_port/"
description: "curlopt_port – remote port number to connect to"
---

<p>CURLOPT_PORT – remote port number to connect to</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_PORT, long number);</code></pre><h2>DESCRIPTION</h2>
<p>We discourage using this option since its scope is not obvious and hard to predict. Set the preferred port number in the URL instead.</p>
<p>This option sets <i>number</i> to be the remote port number to connect to, instead of the one specified in the URL or the default port for the used protocol.</p>
<p>Usually, you let the URL decide which port to use but this allows the application to override that.</p>
<p>While this option accepts a 'long', a port number is an unsigned 16-bit number and therefore using a port number lower than zero or over 65535 causes a <b>CURLE_BAD_FUNCTION_ARGUMENT</b> error.</p> <h2>DEFAULT</h2>
<p>0 which makes it not used. This also makes port number zero impossible to set with this API.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/foo.bin&quot;);
    curl_easy_setopt(curl, CURLOPT_PORT, 8080L);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_PRIMARY_PORT</b>(3), <b><a href="/docs/linux/man/3-curlopt_stderr/">CURLOPT_STDERR</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_url/">CURLOPT_URL</a></b>(3)</p>
