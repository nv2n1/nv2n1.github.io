---
title: "curlopt_transfertext(3)"
name: "curlopt_transfertext"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_transfertext/"
description: "curlopt_transfertext – request a text based transfer for FTP"
---

<p>CURLOPT_TRANSFERTEXT – request a text based transfer for FTP</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_TRANSFERTEXT, long text);</code></pre><h2>DESCRIPTION</h2>
<p>A parameter set to 1 tells the library to use ASCII mode for FTP transfers, instead of the default binary transfer. For Win32 systems it does not set the stdout to binary mode. This option can be usable when transferring text data between systems with different views on certain characters, such as newlines or similar.</p>
<p>libcurl does not do a complete ASCII conversion when doing ASCII transfers over FTP. This is a known limitation/flaw that nobody has rectified. libcurl only sets the mode to ASCII and performs a standard transfer.</p> <h2>DEFAULT</h2>
<p>0, disabled</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;ftp://example.com/textfile&quot;);
    curl_easy_setopt(curl, CURLOPT_TRANSFERTEXT, 1L);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.1.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_crlf/">CURLOPT_CRLF</a></b>(3)</p>
