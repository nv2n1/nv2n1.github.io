---

title: "curl_version(3)"
name: "curl_version"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_version/"
description: "curl_version – returns the libcurl version string"
---

<p>curl_version – returns the libcurl version string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
char *curl_version();</code></pre><h2>DESCRIPTION</h2>
<p>Returns a human readable string with the version number of libcurl and some of its important components (like OpenSSL version).</p>
<p>For MultiSSL builds the string contains all SSL backend names and the inactive backend names are in parentheses. For example &quot;(OpenSSL/3.0.8) Schannel&quot; or &quot;OpenSSL/3.0.8 (Schannel)&quot;.</p>
<p>We recommend using <i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i> instead.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  printf(&quot;libcurl version %s\n&quot;, curl_version());
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.1</p> <h2>RETURN VALUE</h2>
<p>A pointer to a null-terminated string. The string resides in a statically allocated buffer and must not be freed by the caller.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a></b>(3)</p>
