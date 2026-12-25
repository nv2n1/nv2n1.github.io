---
title: "curlopt_cookiejar(3)"
name: "curlopt_cookiejar"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_cookiejar/"
description: "curlopt_cookiejar – filename to store cookies to"
---

<p>CURLOPT_COOKIEJAR – filename to store cookies to</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_COOKIEJAR, char *filename);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a <i>filename</i> as a char *, null-terminated. This makes libcurl write all internally known cookies to the specified file when <i><a href="/docs/linux/man/3-curl_easy_cleanup/">curl_easy_cleanup</a>(3)</i> is called. If no cookies are kept in memory at that time, no file is created. Specify &quot;-&quot; as filename to instead have the cookies written to stdout. Using this option also enables cookies for this session, so if you for example follow a redirect it makes matching cookies get sent accordingly.</p>
<p>Note that libcurl does not read any cookies from the cookie jar specified with this option. To read cookies from a file, use <i><a href="/docs/linux/man/3-curlopt_cookiefile/">CURLOPT_COOKIEFILE</a>(3)</i>.</p>
<p>If the cookie jar file cannot be created or written to (when the <i><a href="/docs/linux/man/3-curl_easy_cleanup/">curl_easy_cleanup</a>(3)</i> is called), libcurl does not and cannot report an error for this. Using <i><a href="/docs/linux/man/3-curlopt_verbose/">CURLOPT_VERBOSE</a>(3)</i> or <i><a href="/docs/linux/man/3-curlopt_debugfunction/">CURLOPT_DEBUGFUNCTION</a>(3)</i> displays a warning, but that is the only visible feedback you get about this possibly lethal situation.</p>
<p>Cookies are imported in the Set-Cookie format without a domain name are not exported by this option.</p>
<p>The application does not have to keep the string around after setting this option.</p>
<p>Using this option multiple times makes the last set string override the previous ones. Set it to NULL to disable its use again.</p> <h2>SECURITY CONCERNS</h2>
<p>libcurl cannot fully protect against attacks where an attacker has write access to the same directory where it is directed to save files. This is particularly sensitive if you save files using elevated privileges.</p>
<p>libcurl creates the file to store cookies using default file permissions, meaning that on *nix systems you may need to restrict your umask to prevent other users on the same system to access the file.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/foo.bin&quot;);
    /* export cookies to this file when closing the handle */
    curl_easy_setopt(curl, CURLOPT_COOKIEJAR, &quot;/tmp/cookies.txt&quot;);
    result = curl_easy_perform(curl);
    /* close the handle, write the cookies */
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.9</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_cookie/">CURLOPT_COOKIE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_cookiefile/">CURLOPT_COOKIEFILE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_cookielist/">CURLOPT_COOKIELIST</a></b>(3)</p>
