---
title: "curlopt_ftp_account(3)"
name: "curlopt_ftp_account"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_ftp_account/"
description: "curlopt_ftp_account – account info for FTP"
---

<p>CURLOPT_FTP_ACCOUNT – account info for FTP</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_FTP_ACCOUNT, char *account);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a null-terminated string (or NULL to disable). When an FTP server asks for &quot;account data&quot; after username and password has been provided, this data is sent off using the ACCT command.</p>
<p>The application does not have to keep the string around after setting this option.</p>
<p>Using this option multiple times makes the last set string override the previous ones. Set it to NULL to disable its use again.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects ftp only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;ftp://example.com/foo.bin&quot;);
    curl_easy_setopt(curl, CURLOPT_FTP_ACCOUNT, &quot;human-resources&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.13.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_password/">CURLOPT_PASSWORD</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_username/">CURLOPT_USERNAME</a></b>(3)</p>
