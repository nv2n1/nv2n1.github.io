---
title: "curlopt_username(3)"
name: "curlopt_username"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_username/"
description: "curlopt_username – username to use in authentication"
---

<p>CURLOPT_USERNAME – username to use in authentication</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_USERNAME,
                          char *username);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a char pointer as parameter, which should be pointing to the null-terminated username to use for the transfer.</p>
<p><i><a href="/docs/linux/man/3-curlopt_username/">CURLOPT_USERNAME</a>(3)</i> sets the username to be used in protocol authentication. You should not use this option together with the (older) <i><a href="/docs/linux/man/3-curlopt_userpwd/">CURLOPT_USERPWD</a>(3)</i> option.</p>
<p>When using Kerberos V5 authentication with a Windows based server, you should include the domain name in order for the server to successfully obtain a Kerberos Ticket. If you do not then the initial part of the authentication handshake may fail.</p>
<p>When using NTLM, the username can be specified without the domain name should the server be part of a single domain and forest.</p>
<p>To include the domain name use either Down-Level Logon Name or UPN (User Principal Name) formats. For example, <b>EXAMPLEser</b> and <b>user@example.com</b> respectively.</p>
<p>Some HTTP servers (on Windows) support inclusion of the domain for Basic authentication as well.</p>
<p>To specify the password and login options, along with the username, use the <i><a href="/docs/linux/man/3-curlopt_password/">CURLOPT_PASSWORD</a>(3)</i> and <i><a href="/docs/linux/man/3-curlopt_login_options/">CURLOPT_LOGIN_OPTIONS</a>(3)</i> options.</p>
<p>The application does not have to keep the string around after setting this option.</p> <h2>DEFAULT</h2>
<p>blank</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/foo.bin&quot;);
    curl_easy_setopt(curl, CURLOPT_USERNAME, &quot;clark&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.19.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_httpauth/">CURLOPT_HTTPAUTH</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_password/">CURLOPT_PASSWORD</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_proxyauth/">CURLOPT_PROXYAUTH</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_userpwd/">CURLOPT_USERPWD</a></b>(3)</p>
