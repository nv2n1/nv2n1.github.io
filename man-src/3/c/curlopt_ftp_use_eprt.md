---
title: "curlopt_ftp_use_eprt(3)"
name: "curlopt_ftp_use_eprt"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_ftp_use_eprt/"
description: "curlopt_ftp_use_eprt – use EPRT for FTP"
---

<p>CURLOPT_FTP_USE_EPRT – use EPRT for FTP</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_FTP_USE_EPRT, long enabled);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long. If the value is 1, it tells curl to use the EPRT command when doing active FTP downloads (which is enabled by <i><a href="/docs/linux/man/3-curlopt_ftpport/">CURLOPT_FTPPORT</a>(3)</i>). Using EPRT means that libcurl first attempts to use EPRT before using PORT, but if you pass zero to this option, it avoids using EPRT, only plain PORT.</p>
<p>The EPRT command is a slightly newer addition to the FTP protocol than PORT and is the preferred command to use since it enables IPv6 to be used. Old FTP servers might not support it, which is why libcurl has a fallback mechanism. Sometimes that fallback is not enough and then this option might come handy.</p>
<p>If the server is an IPv6 host, this option has no effect as EPRT is necessary then.</p>  <h2>PROTOCOLS</h2>
<p>This functionality affects ftp only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;ftp://example.com/file.txt&quot;);
    /* contact us back, aka &quot;active&quot; FTP */
    curl_easy_setopt(curl, CURLOPT_FTPPORT, &quot;-&quot;);
    /* FTP the way the neanderthals did it */
    curl_easy_setopt(curl, CURLOPT_FTP_USE_EPRT, 0L);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.10.5</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_ftpport/">CURLOPT_FTPPORT</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_ftp_use_epsv/">CURLOPT_FTP_USE_EPSV</a></b>(3)</p>
