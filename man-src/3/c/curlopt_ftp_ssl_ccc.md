---
title: "curlopt_ftp_ssl_ccc(3)"
name: "curlopt_ftp_ssl_ccc"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_ftp_ssl_ccc/"
description: "curlopt_ftp_ssl_ccc – switch off SSL again with FTP after auth"
---

<p>CURLOPT_FTP_SSL_CCC – switch off SSL again with FTP after auth</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_FTP_SSL_CCC,
                          long how);</code></pre><h2>DESCRIPTION</h2>
<p>If enabled, this option makes libcurl use CCC (Clear Command Channel). It shuts down the SSL/TLS layer after authenticating. The rest of the control channel communication remains unencrypted. This allows NAT routers to follow the FTP transaction. Pass a long using one of the values below</p>
<dl> 
<dt>CURLFTPSSL_CCC_NONE</dt> 
<dd>do not attempt to use CCC.</dd> 
<dt>CURLFTPSSL_CCC_PASSIVE</dt> 
<dd>Do not initiate the shutdown, but wait for the server to do it. Do not send a reply.</dd> 
<dt>CURLFTPSSL_CCC_ACTIVE</dt> 
<dd>Initiate the shutdown and wait for a reply.</dd>
</dl> <h2>DEFAULT</h2>
<p>CURLFTPSSL_CCC_NONE</p> <h2>PROTOCOLS</h2>
<p>This functionality affects ftp only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;ftp://example.com/file.txt&quot;);
    curl_easy_setopt(curl, CURLOPT_USE_SSL, CURLUSESSL_CONTROL);
    /* go back to clear-text FTP after authenticating */
    curl_easy_setopt(curl, CURLOPT_FTP_SSL_CCC, CURLFTPSSL_CCC_ACTIVE);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>HISTORY</h2>
<p><b>CURLFTPSSL_</b>* enums became <i>long</i> types in 8.16.0, prior to this version a <i>long</i> cast was necessary when passed to <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i>.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.16.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_ftpsslauth/">CURLOPT_FTPSSLAUTH</a></b>(3), <b>CURLOPT_PROTOCOLS_STR</b>(3), <b><a href="/docs/linux/man/3-curlopt_use_ssl/">CURLOPT_USE_SSL</a></b>(3)</p>
