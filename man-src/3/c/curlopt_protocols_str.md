---
title: "CURLOPT_PROTOCOLS_STR(3)"
name: "curlopt_protocols_str"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_protocols_str/"
description: "CURLOPT_PROTOCOLS_STR – allowed protocols"
---

<p>CURLOPT_PROTOCOLS_STR – allowed protocols</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_PROTOCOLS_STR, char *spec);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a string that holds a comma-separated list of case insensitive protocol names (URL schemes) to allow in the transfer. This option allows applications to use libcurl built to support a wide range of protocols but still limit specific transfers to only be allowed to use a subset of them. By default, libcurl accepts all protocols it was built with support for. See also <i>CURLOPT_REDIR_PROTOCOLS_STR(3)</i>.</p>
<p>If trying to set a non-existing protocol or if no matching protocol at all is set, it returns error.</p>
<p>These are the available protocols:</p>
<p>DICT, FILE, FTP, FTPS, GOPHER, GOPHERS, HTTP, HTTPS, IMAP, IMAPS, LDAP, LDAPS, MQTT, MQTTS, POP3, POP3S, RTSP, SCP, SFTP, SMB, SMBS, SMTP, SMTPS, TELNET, TFTP, WS, WSS</p>
<p>You can set &quot;ALL&quot; as a short-cut to enable all protocols. Note that by setting all, you may enable protocols that were not supported the day you write this but are introduced in a future libcurl version.</p>
<p><i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i> can be used to get a list of all supported protocols in the current libcurl. <i>CURLINFO_SCHEME(3)</i> is the recommended way to figure out the protocol used in a previous transfer.</p>
<p>Using this option multiple times makes the last set string override the previous ones. Set it to NULL to restore to the internal default.</p> <h2>DEFAULT</h2>
<p>All protocols built-in</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(int argc, char **argv)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    /* pass in the URL from an external source */
    curl_easy_setopt(curl, CURLOPT_URL, argv[1]);
    /* only allow HTTP, TFTP and SFTP */
    curl_easy_setopt(curl, CURLOPT_PROTOCOLS_STR, &quot;http,tftp,sftp&quot;);
    /* Perform the request */
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>HISTORY</h2>
<p>RTMP and its related protocol schemes are not supported since curl 8.20.0</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.85.0</p> <h2>RETURN VALUE</h2>
<p>Returns CURLE_UNKNOWN_OPTION if the option is not implemented, CURLE_UNSUPPORTED_PROTOCOL if a listed protocol is not supported or disabled, CURLE_BAD_FUNCTION_ARGUMENT if no protocol is listed else CURLE_OK.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_SCHEME</b>(3), <b>CURLOPT_DEFAULT_PROTOCOL</b>(3), <b>CURLOPT_REDIR_PROTOCOLS_STR</b>(3), <b><a href="/docs/linux/man/3-curlopt_url/">CURLOPT_URL</a></b>(3), <b><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a></b>(3)</p>
