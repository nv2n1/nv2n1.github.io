---
title: "curlopt_ftp_skip_pasv_ip(3)"
name: "curlopt_ftp_skip_pasv_ip"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_ftp_skip_pasv_ip/"
description: "curlopt_ftp_skip_pasv_ip – ignore the IP address in the PASV response"
---

<p>CURLOPT_FTP_SKIP_PASV_IP – ignore the IP address in the PASV response</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_FTP_SKIP_PASV_IP, long skip);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long. If <i>skip</i> is set to 1, it instructs libcurl to not use the IP address the server suggests in its 227-response to libcurl's PASV command when libcurl connects the data connection. Instead libcurl reuses the same IP address it already uses for the control connection. It still uses the port number from the 227-response.</p>
<p>This option allows libcurl to work around broken server installations or funny network setups that due to NATs, firewalls or incompetence report the wrong IP address. Setting this option also reduces the risk for various sorts of client abuse by malicious servers.</p>
<p>This option has no effect if PORT, EPRT or EPSV is used instead of PASV.</p> <h2>DEFAULT</h2>
<p>1, enabled.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects ftp only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;ftp://example.com/file.txt&quot;);
    /* please ignore the IP in the PASV response */
    curl_easy_setopt(curl, CURLOPT_FTP_SKIP_PASV_IP, 1L);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>HISTORY</h2>
<p>Before curl 7.74.0, this option was disabled by default.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.15.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_ftpport/">CURLOPT_FTPPORT</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_ftp_use_eprt/">CURLOPT_FTP_USE_EPRT</a></b>(3)</p>
