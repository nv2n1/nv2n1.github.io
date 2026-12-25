---
title: "curlopt_protocols(3)"
name: "curlopt_protocols"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_protocols/"
description: "curlopt_protocols – allowed protocols"
---

<p>CURLOPT_PROTOCOLS – allowed protocols</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_PROTOCOLS, long bitmask);</code></pre><h2>DESCRIPTION</h2>
<p>This option is deprecated. We strongly recommend using <i>CURLOPT_PROTOCOLS_STR(3)</i> instead because this option cannot control all available protocols.</p>
<p>Pass a long that holds a bitmask of protocol bits. If used, this bitmask limits what protocols libcurl may use in the transfer. This allows you to have a libcurl built to support a wide range of protocols but still limit specific transfers to only be allowed to use a subset of them. By default libcurl accepts all protocols it supports. See also <i><a href="/docs/linux/man/3-curlopt_redir_protocols/">CURLOPT_REDIR_PROTOCOLS</a>(3)</i>.</p>
<p>Note that the old define <i>CURLPROTO_ALL</i> no longer enables all protocols a modern curl might support!</p>
<p>These are the available protocol defines:</p>
<pre>CURLPROTO_DICT
CURLPROTO_FILE
CURLPROTO_FTP
CURLPROTO_FTPS
CURLPROTO_GOPHER
CURLPROTO_HTTP
CURLPROTO_HTTPS
CURLPROTO_IMAP
CURLPROTO_IMAPS
CURLPROTO_LDAP
CURLPROTO_LDAPS
CURLPROTO_MQTT
CURLPROTO_POP3
CURLPROTO_POP3S
CURLPROTO_RTMP
CURLPROTO_RTMPE
CURLPROTO_RTMPS
CURLPROTO_RTMPT
CURLPROTO_RTMPTE
CURLPROTO_RTMPTS
CURLPROTO_RTSP
CURLPROTO_SCP
CURLPROTO_SFTP
CURLPROTO_SMB
CURLPROTO_SMBS
CURLPROTO_SMTP
CURLPROTO_SMTPS
CURLPROTO_TELNET
CURLPROTO_TFTP</pre> <h2>DEFAULT</h2>
<p>All protocols built-in.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(int argc, char **argv)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    /* pass in the URL from an external source */
    curl_easy_setopt(curl, CURLOPT_URL, argv[1]);
    /* only allow HTTP, TFTP and SFTP */
    curl_easy_setopt(curl, CURLOPT_PROTOCOLS,
                     CURLPROTO_HTTP | CURLPROTO_TFTP | CURLPROTO_SFTP);
    /* Perform the request */
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>HISTORY</h2>
<p><b>CURLPROTO_</b>* macros became <i>long</i> types in 8.16.0, prior to this version a <i>long</i> cast was necessary when passed to <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i>.</p> <h2>DEPRECATED</h2>
<p>Deprecated since 7.85.0.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.19.4</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLOPT_DEFAULT_PROTOCOL</b>(3), <b><a href="/docs/linux/man/3-curlopt_redir_protocols/">CURLOPT_REDIR_PROTOCOLS</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_url/">CURLOPT_URL</a></b>(3)</p>
