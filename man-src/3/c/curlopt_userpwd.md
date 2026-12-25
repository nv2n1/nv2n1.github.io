---
title: "curlopt_userpwd(3)"
name: "curlopt_userpwd"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_userpwd/"
description: "curlopt_userpwd – username and password to use in authentication"
---

<p>CURLOPT_USERPWD – username and password to use in authentication</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_USERPWD, char *userpwd);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a char pointer as parameter, pointing to a null-terminated login details string for the connection. The format of which is: [username]:[password].</p>
<p>When using Kerberos V5 authentication with a Windows based server, you should specify the username part with the domain name in order for the server to successfully obtain a Kerberos Ticket. If you do not then the initial part of the authentication handshake may fail.</p>
<p>When using NTLM, the username can be specified without the domain name should the server be part of a single domain and forest.</p>
<p>To specify the domain name use either Down-Level Logon Name or UPN (User Principal Name) formats. For example <b>EXAMPLEser</b> and <b>user@example.com</b> respectively.</p>
<p>Some HTTP servers (on Windows) support inclusion of the domain for Basic authentication as well.</p>
<p>When using HTTP and <i><a href="/docs/linux/man/3-curlopt_followlocation/">CURLOPT_FOLLOWLOCATION</a>(3)</i>, libcurl might perform several requests to possibly different hosts. libcurl only sends this user and password information to hosts using the initial hostname (unless <i><a href="/docs/linux/man/3-curlopt_unrestricted_auth/">CURLOPT_UNRESTRICTED_AUTH</a>(3)</i> is set), so if libcurl follows redirects to other hosts, it does not send the user and password to those. This is enforced to prevent accidental information leakage.</p>
<p>Use <i><a href="/docs/linux/man/3-curlopt_httpauth/">CURLOPT_HTTPAUTH</a>(3)</i> to specify the authentication method for HTTP based connections or <i><a href="/docs/linux/man/3-curlopt_login_options/">CURLOPT_LOGIN_OPTIONS</a>(3)</i> to control IMAP, POP3 and SMTP options.</p>
<p>The user and password strings are not URL decoded, so there is no way to send in a username containing a colon using this option. Use <i><a href="/docs/linux/man/3-curlopt_username/">CURLOPT_USERNAME</a>(3)</i> for that, or include it in the URL.</p>
<p>The application does not have to keep the string around after setting this option.</p>
<p>Using this option multiple times makes the last set string override the previous ones. Set it to NULL to disable its use again.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/foo.bin&quot;);
    curl_easy_setopt(curl, CURLOPT_USERPWD, &quot;clark:kent&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_password/">CURLOPT_PASSWORD</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_proxyuserpwd/">CURLOPT_PROXYUSERPWD</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_username/">CURLOPT_USERNAME</a></b>(3)</p>
