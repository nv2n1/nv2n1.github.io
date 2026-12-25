---
title: "curlopt_xoauth2_bearer(3)"
name: "curlopt_xoauth2_bearer"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_xoauth2_bearer/"
description: "curlopt_xoauth2_bearer – OAuth 2.0 access token"
---

<p>CURLOPT_XOAUTH2_BEARER – OAuth 2.0 access token</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_XOAUTH2_BEARER, char *token);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a char pointer as parameter, which should point to the null-terminated OAuth 2.0 Bearer Access Token for use with HTTP, IMAP, LDAP, POP3 and SMTP servers that support the OAuth 2.0 Authorization Framework.</p>
<p>Note: For IMAP, LDAP, POP3 and SMTP, the username used to generate the Bearer Token should be supplied via the <i><a href="/docs/linux/man/3-curlopt_username/">CURLOPT_USERNAME</a>(3)</i> option.</p>
<p>The application does not have to keep the string around after setting this option.</p>
<p>Using this option multiple times makes the last set string override the previous ones. Set it to NULL to disable its use again.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http, imap, ldap, pop3 and smtp</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;pop3://example.com/&quot;);
    curl_easy_setopt(curl, CURLOPT_XOAUTH2_BEARER, &quot;1ab9cb22bf269a7&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>HISTORY</h2>
<p>Support for OpenLDAP added in 7.82.0.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.33.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_mail_auth/">CURLOPT_MAIL_AUTH</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_username/">CURLOPT_USERNAME</a></b>(3)</p>
