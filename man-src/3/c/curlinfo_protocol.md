---
title: "CURLINFO_PROTOCOL(3)"
name: "curlinfo_protocol"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlinfo_protocol/"
description: "CURLINFO_PROTOCOL – URL scheme used in transfer"
---

<p>CURLINFO_PROTOCOL – URL scheme used in transfer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_getinfo(CURL *handle, CURLINFO_PROTOCOL, long *p);</code></pre><h2>DESCRIPTION</h2>
<p>This option is deprecated. We strongly recommend using <i>CURLINFO_SCHEME(3)</i> instead, because this option cannot return all possible schemes. The scheme might also sometimes be referred to as the protocol.</p>
<p>Pass a pointer to a long to receive the scheme used in the last transfer. The returned value is set to one of these values:</p>

<pre>CURLPROTO_DICT, CURLPROTO_FILE, CURLPROTO_FTP, CURLPROTO_FTPS,
CURLPROTO_GOPHER, CURLPROTO_HTTP, CURLPROTO_HTTPS, CURLPROTO_IMAP,
CURLPROTO_IMAPS, CURLPROTO_LDAP, CURLPROTO_LDAPS, CURLPROTO_POP3,
CURLPROTO_POP3S, CURLPROTO_RTMP, CURLPROTO_RTMPE, CURLPROTO_RTMPS,
CURLPROTO_RTMPT, CURLPROTO_RTMPTE, CURLPROTO_RTMPTS, CURLPROTO_RTSP,
CURLPROTO_SCP, CURLPROTO_SFTP, CURLPROTO_SMB, CURLPROTO_SMBS, CURLPROTO_SMTP,
CURLPROTO_SMTPS, CURLPROTO_TELNET, CURLPROTO_TFTP, CURLPROTO_MQTT</pre> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    result = curl_easy_perform(curl);
    if(result == CURLE_OK) {
      long scheme;
      curl_easy_getinfo(curl, CURLINFO_PROTOCOL, &amp;scheme);
    }
    curl_easy_cleanup(curl);
  }
}</pre> <h2>DEPRECATED</h2>
<p>Deprecated since 7.85.0.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.52.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_RESPONSE_CODE</b>(3), <b><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3)</p>
