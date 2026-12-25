---
title: "curlopt_netrc_file(3)"
name: "curlopt_netrc_file"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_netrc_file/"
description: "curlopt_netrc_file – filename to read .netrc info from"
---

<p>CURLOPT_NETRC_FILE – filename to read .netrc info from</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_NETRC_FILE, char *file);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a char pointer as parameter, pointing to a null-terminated string containing the full path name to the <i>file</i> you want libcurl to use as .netrc file. If this option is omitted, and <i><a href="/docs/linux/man/3-curlopt_netrc/">CURLOPT_NETRC</a>(3)</i> is set, libcurl checks for a .netrc file in the current user's home directory.</p>
<p>The application does not have to keep the string around after setting this option.</p>
<p>Using this option multiple times makes the last set string override the previous ones. Set it to NULL to disable its use again.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;ftp://example.com/&quot;);
    curl_easy_setopt(curl, CURLOPT_NETRC, CURL_NETRC_OPTIONAL);
    curl_easy_setopt(curl, CURLOPT_NETRC_FILE, &quot;/tmp/magic-netrc&quot;);
    result = curl_easy_perform(curl);
  }
}</pre> <h2>HISTORY</h2>
<p><b>CURL_NETRC_</b>* enums became <i>long</i> types in 8.13.0, prior to this version a <i>long</i> cast was necessary when passed to <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i>.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.11.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_netrc/">CURLOPT_NETRC</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_password/">CURLOPT_PASSWORD</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_username/">CURLOPT_USERNAME</a></b>(3)</p>
