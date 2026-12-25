---
title: "curlopt_ftp_use_epsv(3)"
name: "curlopt_ftp_use_epsv"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_ftp_use_epsv/"
description: "curlopt_ftp_use_epsv – use EPSV for FTP"
---

<p>CURLOPT_FTP_USE_EPSV – use EPSV for FTP</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_FTP_USE_EPSV, long epsv);</code></pre><h2>DESCRIPTION</h2>
<p>Pass <i>epsv</i> as a long. If the value is 1, it tells curl to use the EPSV command when doing passive FTP downloads (which it does by default). Using EPSV means that libcurl first attempts to use the EPSV command before using PASV. If you pass zero to this option, it does not use EPSV, only plain PASV.</p>
<p>The EPSV command is a slightly newer addition to the FTP protocol than PASV and is the preferred command to use since it enables IPv6 to be used. Old FTP servers might not support it, which is why libcurl has a fallback mechanism. Sometimes that fallback is not enough and then this option might come handy.</p>
<p>If the server is an IPv6 host, this option has no effect.</p> <h2>DEFAULT</h2>
<p>1</p> <h2>PROTOCOLS</h2>
<p>This functionality affects ftp only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL,
                     &quot;ftp://example.com/old-server/file.txt&quot;);
    /* let's shut off this modern feature */
    curl_easy_setopt(curl, CURLOPT_FTP_USE_EPSV, 0L);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.9.2</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_ftpport/">CURLOPT_FTPPORT</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_ftp_use_eprt/">CURLOPT_FTP_USE_EPRT</a></b>(3)</p>
