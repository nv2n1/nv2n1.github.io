---
title: "curlopt_login_options(3)"
name: "curlopt_login_options"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_login_options/"
description: "curlopt_login_options – login options"
---

<p>CURLOPT_LOGIN_OPTIONS – login options</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_LOGIN_OPTIONS, char *options);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a char pointer as parameter, which should be pointing to the null-terminated <i>options</i> string to use for the transfer.</p>
<p>For more information about the login options please see RFC 2384, RFC 5092 and the IETF draft <b>draft-earhart-url-smtp-00.txt</b>.</p>
<p><i><a href="/docs/linux/man/3-curlopt_login_options/">CURLOPT_LOGIN_OPTIONS</a>(3)</i> can be used to set protocol specific login options, such as the preferred authentication mechanism via &quot;AUTH=NTLM&quot; or &quot;AUTH=*&quot;, and should be used in conjunction with the <i><a href="/docs/linux/man/3-curlopt_username/">CURLOPT_USERNAME</a>(3)</i> option.</p>
<p>Since 8.2.0, IMAP supports the login option &quot;AUTH=+LOGIN&quot;. With this option, curl uses the plain (not SASL) LOGIN IMAP command even if the server advertises SASL authentication. Care should be taken in using this option, as it sends your password in plain text. This does not work if the IMAP server disables the plain LOGIN (e.g. to prevent password snooping).</p>
<p>The application does not have to keep the string around after setting this option.</p>
<p>Using this option multiple times makes the last set string override the previous ones. Set it to NULL to disable its use again.</p>
<p><i><a href="/docs/linux/man/3-curlopt_login_options/">CURLOPT_LOGIN_OPTIONS</a>(3)</i> is a <i>login property</i>, it does not change the security context. This means that this option changes how the login happens when a connection is created, but it does not affect which connections libcurl can reuse. libcurl may reuse a connection that was set up with a different options string; a different options string does not by itself prevent reuse. Connection reuse still depends on other connection properties matching, such as the protocol, hostname, port number, credentials and other settings that affect the connection.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects imap, ldap, pop3 and smtp</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;smtp://example.com/&quot;);
    curl_easy_setopt(curl, CURLOPT_LOGIN_OPTIONS, &quot;AUTH=*&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>HISTORY</h2>
<p>Support for OpenLDAP added in 7.82.0.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.34.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_password/">CURLOPT_PASSWORD</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_username/">CURLOPT_USERNAME</a></b>(3)</p>
