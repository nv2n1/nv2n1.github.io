---
title: "curlopt_ftpsslauth(3)"
name: "curlopt_ftpsslauth"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_ftpsslauth/"
description: "curlopt_ftpsslauth – order in which to attempt TLS vs SSL"
---

<p>CURLOPT_FTPSSLAUTH – order in which to attempt TLS vs SSL</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_FTPSSLAUTH, long order);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long using one of the values from below, to alter how libcurl issues &quot;AUTH TLS&quot; or &quot;AUTH SSL&quot; when FTP over SSL is activated. This is only interesting if <i><a href="/docs/linux/man/3-curlopt_use_ssl/">CURLOPT_USE_SSL</a>(3)</i> is also set.</p>
<p>Possible <i>order</i> values:</p>
<dl> 
<dt>CURLFTPAUTH_DEFAULT</dt> 
<dd>Allow libcurl to decide.</dd> 
<dt>CURLFTPAUTH_SSL</dt> 
<dd>Try &quot;AUTH SSL&quot; first, and only if that fails try &quot;AUTH TLS&quot;.</dd> 
<dt>CURLFTPAUTH_TLS</dt> 
<dd>Try &quot;AUTH TLS&quot; first, and only if that fails try &quot;AUTH SSL&quot;.</dd>
</dl> <h2>DEFAULT</h2>
<p>CURLFTPAUTH_DEFAULT</p> <h2>PROTOCOLS</h2>
<p>This functionality affects ftp only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;ftp://example.com/file.txt&quot;);
    curl_easy_setopt(curl, CURLOPT_USE_SSL, CURLUSESSL_TRY);
    /* funny server, ask for SSL before TLS */
    curl_easy_setopt(curl, CURLOPT_FTPSSLAUTH, CURLFTPAUTH_SSL);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>HISTORY</h2>
<p><b>CURLFTPAUTH_</b>* enums became <i>long</i> types in 8.16.0, prior to this version a <i>long</i> cast was necessary when passed to <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i>.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.12.2</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_ftp_ssl_ccc/">CURLOPT_FTP_SSL_CCC</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_use_ssl/">CURLOPT_USE_SSL</a></b>(3)</p>
