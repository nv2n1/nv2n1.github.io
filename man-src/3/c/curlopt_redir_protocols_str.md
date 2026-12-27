---
title: "CURLOPT_REDIR_PROTOCOLS_STR(3)"
name: "curlopt_redir_protocols_str"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_redir_protocols_str/"
description: "CURLOPT_REDIR_PROTOCOLS_STR – protocols allowed to redirect to"
---

<p>CURLOPT_REDIR_PROTOCOLS_STR – protocols allowed to redirect to</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_REDIR_PROTOCOLS_STR,
                          char *spec);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a string that holds a comma-separated list of case insensitive protocol names (URL schemes). That list limits what protocols libcurl may use in a transfer that it follows to in a redirect when <i><a href="/docs/linux/man/3-curlopt_followlocation/">CURLOPT_FOLLOWLOCATION</a>(3)</i> is enabled. This option allows applications to limit specific transfers to only be allowed to use a subset of protocols in redirections.</p>
<p>Protocols denied by <i>CURLOPT_PROTOCOLS_STR(3)</i> are not overridden by this option.</p>
<p>By default libcurl allows HTTP, HTTPS, FTP and FTPS on redirects (since 7.65.2).</p>
<p>These are the available protocols:</p>
<p>DICT, FILE, FTP, FTPS, GOPHER, GOPHERS, HTTP, HTTPS, IMAP, IMAPS, LDAP, LDAPS, MQTT, MQTTS, POP3, POP3S, RTSP, SCP, SFTP, SMB, SMBS, SMTP, SMTPS, TELNET, TFTP, WS, WSS</p>
<p>You can set &quot;ALL&quot; as a short-cut to enable all protocols. Note that by setting all, you may enable protocols that were not supported the day you write this but are introduced in a future libcurl version.</p>
<p>If trying to set a non-existing protocol or if no matching protocol at all is set, it returns error.</p>
<p>Using this option multiple times makes the last set string override the previous ones. Set it to NULL to restore to internal default.</p>
<p>The application does not have to keep the string around after setting this option.</p> <h2>DEFAULT</h2>
<p>HTTP, HTTPS, FTP and FTPS</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>int main(int argc, char **argv)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    /* pass in the URL from an external source */
    curl_easy_setopt(curl, CURLOPT_URL, argv[1]);
    /* only allow redirects to HTTP and HTTPS URLs */
    curl_easy_setopt(curl, CURLOPT_REDIR_PROTOCOLS_STR, &quot;http,https&quot;);
    /* Perform the request */
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.85.0</p> <h2>RETURN VALUE</h2>
<p>Returns CURLE_UNKNOWN_OPTION if the option is not implemented, CURLE_UNSUPPORTED_PROTOCOL if a listed protocol is not supported or disabled, CURLE_BAD_FUNCTION_ARGUMENT if no protocol is listed else CURLE_OK.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_SCHEME</b>(3), <b>CURLOPT_DEFAULT_PROTOCOL</b>(3), <b><a href="/docs/linux/man/3-curlopt_protocols/">CURLOPT_PROTOCOLS</a></b>(3), <b>CURLOPT_PROTOCOLS_STR</b>(3), <b><a href="/docs/linux/man/3-curlopt_redir_protocols/">CURLOPT_REDIR_PROTOCOLS</a></b>(3)</p>
