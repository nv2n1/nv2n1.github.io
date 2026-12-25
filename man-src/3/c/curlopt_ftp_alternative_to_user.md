---
title: "curlopt_ftp_alternative_to_user(3)"
name: "curlopt_ftp_alternative_to_user"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_ftp_alternative_to_user/"
description: "curlopt_ftp_alternative_to_user – command to use instead of USER with FTP"
---

<p>CURLOPT_FTP_ALTERNATIVE_TO_USER – command to use instead of USER with FTP</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_FTP_ALTERNATIVE_TO_USER,
                          char *cmd);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a char pointer as parameter, pointing to a string which is used to authenticate if the usual FTP &quot;USER user&quot; and &quot;PASS password&quot; negotiation fails. This is currently only known to be required when connecting to Tumbleweed's Secure Transport FTPS server using client certificates for authentication.</p>
<p>The application does not have to keep the string around after setting this option.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects ftp only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;ftp://example.com/foo.bin&quot;);
    curl_easy_setopt(curl, CURLOPT_FTP_ALTERNATIVE_TO_USER, &quot;two users&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.15.5</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_ftp_account/">CURLOPT_FTP_ACCOUNT</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_ftp_skip_pasv_ip/">CURLOPT_FTP_SKIP_PASV_IP</a></b>(3), <b>CURLOPT_SERVER_RESPONSE_TIMEOUT</b>(3), <b><a href="/docs/linux/man/3-curlopt_username/">CURLOPT_USERNAME</a></b>(3)</p>
