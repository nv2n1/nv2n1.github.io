---
title: "curlopt_cookiefile(3)"
name: "curlopt_cookiefile"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_cookiefile/"
description: "curlopt_cookiefile – filename to read cookies from"
---

<p>CURLOPT_COOKIEFILE – filename to read cookies from</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_COOKIEFILE, char *filename);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a null-terminated string as parameter. It should point to the filename of your file holding cookie data to read. The cookie data can be in either the old Netscape / Mozilla cookie data format or regular HTTP headers (Set-Cookie style) dumped to a file.</p>
<p>It also enables the cookie engine, making libcurl parse and send cookies on subsequent requests with this handle.</p>
<p>By passing the empty string (&quot;&quot;) to this option, you enable the cookie engine without reading any initial cookies. If you tell libcurl the filename is &quot;-&quot; (a single minus sign), libcurl instead reads from stdin.</p>
<p>This option only <b>reads</b> cookies. To make libcurl write cookies to file, see <i><a href="/docs/linux/man/3-curlopt_cookiejar/">CURLOPT_COOKIEJAR</a>(3)</i>.</p>
<p>If you read cookies from a plain HTTP headers file and it does not specify a domain in the Set-Cookie line, then the cookie is not sent since the cookie domain cannot match the target URL's. To address this, set a domain in Set-Cookie line (doing that includes subdomains) or preferably: use the Netscape format.</p>
<p>The application does not have to keep the string around after setting this option.</p>
<p>If you use this option multiple times, you add more files to read cookies from. Setting this option to NULL disables the cookie engine and clears the list of files to read cookies from.</p>
<p>The cookies are loaded from the specified file(s) when the transfer starts, not when this option is set.</p>
<p>libcurl ignores filenames which do not exist or point to a directory.</p> <h2>SECURITY CONCERNS</h2>
<p>This document previously mentioned how specifying a non-existing file can also enable the cookie engine. While true, we strongly advise against using that method as it is too hard to be sure that files that stay that way in the long run.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/foo.bin&quot;);
    /* get cookies from an existing file */
    curl_easy_setopt(curl, CURLOPT_COOKIEFILE, &quot;/tmp/cookies.txt&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>Cookie file format</h2>
<p>The cookie file format and general cookie concepts in curl are described online here: https://curl.se/docs/http-cookies.html</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_cookie/">CURLOPT_COOKIE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_cookiejar/">CURLOPT_COOKIEJAR</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_cookiesession/">CURLOPT_COOKIESESSION</a></b>(3)</p>
