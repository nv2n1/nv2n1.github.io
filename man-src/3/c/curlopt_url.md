---
title: "curlopt_url(3)"
name: "curlopt_url"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_url/"
description: "curlopt_url – URL for this transfer"
---

<p>CURLOPT_URL – URL for this transfer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_URL, char *URL);</code></pre><h2>DESCRIPTION</h2>
<p>Pass in a pointer to the <i>URL</i> to work with. The parameter should be a char * to a null-terminated string which must be URL-encoded in the following format:</p>
<p>scheme://host:port/path</p>
<p>For a greater explanation of the format please see RFC 3986.</p>
<p>libcurl does not validate the syntax or use the URL until the transfer is started. Even if you set a crazy value here, <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> might still return <i>CURLE_OK</i>.</p>
<p>If the given URL is missing a scheme name (such as &quot;http://&quot; or &quot;ftp://&quot; etc) then libcurl guesses based on the host. If the outermost subdomain name matches DICT, FTP, IMAP, LDAP, POP3 or SMTP then that protocol gets used, otherwise HTTP is used. Scheme guessing can be disabled by setting a default protocol, see <i>CURLOPT_DEFAULT_PROTOCOL(3)</i> for details.</p>
<p>Should the protocol, either as specified by the URL scheme or deduced by libcurl from the hostname, not be supported by libcurl then <i>CURLE_UNSUPPORTED_PROTOCOL</i> is returned from either the <i><a href="/docs/linux/man/3-curl_easy_perform/">curl_easy_perform</a>(3)</i> or <i><a href="/docs/linux/man/3-curl_multi_perform/">curl_multi_perform</a>(3)</i> functions when you call them. Use <i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i> for detailed information of which protocols are supported by the build of libcurl you are using.</p>
<p><i>CURLOPT_PROTOCOLS_STR(3)</i> can be used to limit what protocols libcurl may use for this transfer, independent of what libcurl has been compiled to support. That may be useful if you accept the URL from an external source and want to limit the accessibility.</p>
<p>The <i><a href="/docs/linux/man/3-curlopt_url/">CURLOPT_URL</a>(3)</i> string is ignored if <i>CURLOPT_CURLU(3)</i> is set.</p>
<p>Either <i><a href="/docs/linux/man/3-curlopt_url/">CURLOPT_URL</a>(3)</i> or <i>CURLOPT_CURLU(3)</i> must be set before a transfer is started.</p>
<p>The application does not have to keep the string around after setting this option.</p>
<p>Using this option multiple times makes the last set string override the previous ones. Set it to NULL to disable its use again. Note however that libcurl needs a URL set to be able to performed a transfer.</p>
<p>The parser used for handling the URL set with <i><a href="/docs/linux/man/3-curlopt_url/">CURLOPT_URL</a>(3)</i> is the same that <i>curl_url_set(3)</i> uses.</p> <h2>ENCODING</h2>
<p>The string pointed to in the <i><a href="/docs/linux/man/3-curlopt_url/">CURLOPT_URL</a>(3)</i> argument is generally expected to be a sequence of characters using an ASCII compatible encoding.</p>
<p>If libcurl is built with IDN support, the server name part of the URL can use an &quot;international name&quot; by using the current encoding (according to locale) or UTF-8 (when WinIDN is used; or a Windows Unicode build using libidn2).</p>
<p>If libcurl is built without IDN support, the server name is used exactly as specified when passed to the name resolver functions.</p> <h2>DEFAULT</h2>
<p>NULL. If this option is not set, no transfer can be performed.</p> <h2>SECURITY CONCERNS</h2>
<p>Applications may at times find it convenient to allow users to specify URLs for various purposes and that string would then end up fed to this option.</p>
<p>Getting a URL from an external untrusted party brings several security concerns:</p>
<p>If you have an application that runs as or in a server application, getting an unfiltered URL can easily trick your application to access a local resource instead of a remote. Protecting yourself against localhost accesses is hard when accepting user provided URLs.</p>
<p>Such custom URLs can also access other ports than you planned as port numbers are part of the regular URL format. The combination of a local host and a custom port number can allow external users to play tricks with your local services.</p>
<p>Accepting external URLs may also use other protocols than http:// or other common ones. Restrict what accept with <i>CURLOPT_PROTOCOLS_STR(3)</i>.</p>
<p>User provided URLs can also be made to point to sites that redirect further on (possibly to other protocols too). Consider your <i><a href="/docs/linux/man/3-curlopt_followlocation/">CURLOPT_FOLLOWLOCATION</a>(3)</i> and <i>CURLOPT_REDIR_PROTOCOLS_STR(3)</i> settings.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p>
<p>Note that <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> does not parse the given string so given a bad URL, it is not detected until <i><a href="/docs/linux/man/3-curl_easy_perform/">curl_easy_perform</a>(3)</i> or similar is called.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_REDIRECT_URL</b>(3), <b>CURLOPT_CURLU</b>(3), <b><a href="/docs/linux/man/3-curlopt_forbid_reuse/">CURLOPT_FORBID_REUSE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_fresh_connect/">CURLOPT_FRESH_CONNECT</a></b>(3), <b>CURLOPT_PATH_AS_IS</b>(3), <b>CURLOPT_PROTOCOLS_STR</b>(3), <b><a href="/docs/linux/man/3-curl_easy_perform/">curl_easy_perform</a></b>(3), <b>curl_url_get</b>(3), <b>curl_url_set</b>(3)</p>
