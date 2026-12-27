---
title: "CURLOPT_DEFAULT_PROTOCOL(3)"
name: "curlopt_default_protocol"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_default_protocol/"
description: "CURLOPT_DEFAULT_PROTOCOL – default protocol to use if the URL is missing a scheme name"
---

<p>CURLOPT_DEFAULT_PROTOCOL – default protocol to use if the URL is missing a scheme name</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_DEFAULT_PROTOCOL,
                          char *protocol);</code></pre><h2>DESCRIPTION</h2>
<p>This option tells libcurl to use <i>protocol</i> if the URL is missing a scheme name.</p>
<p>Use one of these protocol (scheme) names:</p>
<p>dict, file, ftp, ftps, gopher, http, https, imap, imaps, ldap, ldaps, pop3, pop3s, rtsp, scp, sftp, smb, smbs, smtp, smtps, telnet, tftp</p>
<p>An unknown or unsupported protocol causes error <i>CURLE_UNSUPPORTED_PROTOCOL</i> when libcurl parses a URL without a scheme. Parsing happens when <i><a href="/docs/linux/man/3-curl_easy_perform/">curl_easy_perform</a>(3)</i> or <i><a href="/docs/linux/man/3-curl_multi_perform/">curl_multi_perform</a>(3)</i> is called. The protocol set supported by libcurl vary depending on how it was built. Use <i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i> if you need a list of protocol names supported by the build of libcurl that you are using.</p>
<p>This option does not change the default proxy protocol (http).</p>
<p>Without this option libcurl would make a guess based on the host, see <i><a href="/docs/linux/man/3-curlopt_url/">CURLOPT_URL</a>(3)</i> for details.</p>
<p>The application does not have to keep the string around after setting this option.</p>
<p>Using this option multiple times makes the last set string override the previous ones. Set it to NULL to disable its use again.</p> <h2>DEFAULT</h2>
<p>NULL (make a guess based on the host)</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    /* set a URL without a scheme */
    curl_easy_setopt(curl, CURLOPT_URL, &quot;example.com&quot;);
    /* set the default protocol (scheme) for schemeless URLs */
    curl_easy_setopt(curl, CURLOPT_DEFAULT_PROTOCOL, &quot;https&quot;);
    /* Perform the request */
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.45.0</p> <h2>RETURN VALUE</h2>
<p>CURLE_OK if the option is supported.</p>
<p>CURLE_OUT_OF_MEMORY if there was insufficient heap space.</p>
<p>CURLE_UNKNOWN_OPTION if the option is not supported.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_PROTOCOL</b>(3), <b>CURLINFO_SCHEME</b>(3), <b><a href="/docs/linux/man/3-curlopt_url/">CURLOPT_URL</a></b>(3)</p>
