---
title: "curlopt_httpauth(3)"
name: "curlopt_httpauth"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_httpauth/"
description: "curlopt_httpauth – HTTP server authentication methods to try"
---

<p>CURLOPT_HTTPAUTH – HTTP server authentication methods to try</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_HTTPAUTH, long bitmask);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long as parameter, which is set to a bitmask, to tell libcurl which authentication method(s) you want it to use speaking to the remote server.</p>
<p>The available bits are listed below. If more than one bit is set, libcurl first queries the host to see which authentication methods it supports and then picks the best one you allow it to use. For some methods, this induces an extra network round-trip. Set the actual name and password with the <i><a href="/docs/linux/man/3-curlopt_userpwd/">CURLOPT_USERPWD</a>(3)</i> option or with the <i><a href="/docs/linux/man/3-curlopt_username/">CURLOPT_USERNAME</a>(3)</i> and the <i><a href="/docs/linux/man/3-curlopt_password/">CURLOPT_PASSWORD</a>(3)</i> options.</p>
<p>For authentication with a proxy, see <i><a href="/docs/linux/man/3-curlopt_proxyauth/">CURLOPT_PROXYAUTH</a>(3)</i>.</p>
<dl> 
<dt>CURLAUTH_BASIC</dt> 
<dd>HTTP Basic authentication. This is the default choice, and the only method that is in wide-spread use and supported virtually everywhere. This sends the username and password over the network in plain text, easily captured by others.</dd> 
<dt>CURLAUTH_DIGEST</dt> 
<dd>HTTP Digest authentication. Digest authentication is defined in RFC 2617 and is a more secure way to do authentication over public networks than the regular old-fashioned Basic method.</dd> 
<dt>CURLAUTH_DIGEST_IE</dt> 
<dd>HTTP Digest authentication with an IE flavor. Digest authentication is defined in RFC 2617 and is a more secure way to do authentication over public networks than the regular old-fashioned Basic method. The IE flavor means that libcurl uses a special &quot;quirk&quot; that IE is known to have used before version 7 and that some servers require the client to use.</dd> 
<dt>CURLAUTH_BEARER</dt> 
<dd>HTTP Bearer token authentication, used primarily in OAuth 2.0 protocol. <p>You can set the Bearer token to use with <i><a href="/docs/linux/man/3-curlopt_xoauth2_bearer/">CURLOPT_XOAUTH2_BEARER</a>(3)</i>.</p> </dd> 
<dt>CURLAUTH_NEGOTIATE</dt> 
<dd>HTTP Negotiate (SPNEGO) authentication. Negotiate authentication is defined in RFC 4559 and is the most secure way to perform authentication over HTTP. <p>You need to build libcurl with a suitable GSS-API library or SSPI on Windows for this to work.</p> </dd> 
<dt>CURLAUTH_NTLM</dt> 
<dd>HTTP NTLM authentication. A proprietary protocol invented and used by Microsoft. It uses a challenge-response and hash concept similar to Digest, to prevent the password from being eavesdropped. <p>NTLM uses weak cryptographic algorithms and is not considered secure.</p> </dd> 
<dt>CURLAUTH_NTLM_WB</dt> 
<dd>Support for this is removed since libcurl 8.8.0. <p>NTLM delegating to winbind helper. Authentication is performed by a separate binary application that is executed when needed. The name of the application is specified at compile time but is typically <b>/usr/bin/ntlm_auth</b>.</p> <p>Note that libcurl forks when necessary to run the winbind application and kill it when complete, calling <b>waitpid()</b> to await its exit when done. On POSIX operating systems, killing the process causes a SIGCHLD signal to be raised (regardless of whether <i><a href="/docs/linux/man/3-curlopt_nosignal/">CURLOPT_NOSIGNAL</a>(3)</i> is set), which must be handled intelligently by the application. In particular, the application must not unconditionally call wait() in its SIGCHLD signal handler to avoid being subject to a race condition. This behavior is subject to change in future versions of libcurl.</p> </dd> 
<dt>CURLAUTH_ANY</dt> 
<dd>This is a convenience macro that sets all bits and thus makes libcurl pick any it finds suitable. libcurl automatically selects the one it finds most secure.</dd> 
<dt>CURLAUTH_ANYSAFE</dt> 
<dd>This is a convenience macro that sets all bits except Basic and thus makes libcurl pick any it finds suitable. libcurl automatically selects the one it finds most secure.</dd> 
<dt>CURLAUTH_ONLY</dt> 
<dd>This is a meta symbol. OR this value together with a single specific auth value to force libcurl to probe for unrestricted auth and if not, only that single auth algorithm is acceptable.</dd> 
<dt>CURLAUTH_AWS_SIGV4</dt> 
<dd>provides AWS V4 signature authentication on HTTPS header see <i>CURLOPT_AWS_SIGV4(3)</i>.</dd>
</dl> <h2>DEFAULT</h2>
<p>CURLAUTH_BASIC</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    /* allow whatever auth the server speaks */
    curl_easy_setopt(curl, CURLOPT_HTTPAUTH, CURLAUTH_ANY);
    curl_easy_setopt(curl, CURLOPT_USERPWD, &quot;james:bond&quot;);
    result = curl_easy_perform(curl);
  }
}</pre> <h2>HISTORY</h2>
<p>CURLAUTH_DIGEST_IE was added in 7.19.3</p>
<p>CURLAUTH_ONLY was added in 7.21.3</p>
<p>CURLAUTH_NTLM_WB was added in 7.22.0</p>
<p><b>CURLAUTH_</b>* macros became <i>long</i> types in 7.26.0, prior to this version a <i>long</i> cast was necessary when passed to <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i>.</p>
<p>CURLAUTH_BEARER was added in 7.61.0</p>
<p>CURLAUTH_AWS_SIGV4 was added in 7.74.0</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.10.6</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_password/">CURLOPT_PASSWORD</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_proxyauth/">CURLOPT_PROXYAUTH</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_username/">CURLOPT_USERNAME</a></b>(3)</p>
