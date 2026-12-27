---
title: "CURLOPT_SASL_AUTHZID(3)"
name: "curlopt_sasl_authzid"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_sasl_authzid/"
description: "CURLOPT_SASL_AUTHZID – authorization identity (identity to act as)"
---

<p>CURLOPT_SASL_AUTHZID – authorization identity (identity to act as)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_SASL_AUTHZID, char *authzid);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a char pointer as parameter, which should be pointing to the null-terminated authorization identity (<i>authzid</i>) for the transfer. Only applicable to the PLAIN SASL authentication mechanism where it is optional.</p>
<p>When not specified only the authentication identity (<i>authcid</i>) as specified by the username is sent to the server, along with the password. The server derives a <i>authzid</i> from the <i>authcid</i> when not provided, which it then uses internally.</p>
<p>When the <i>authzid</i> is specified, the use of which is server dependent, it can be used to access another user's inbox, that the user has been granted access to, or a shared mailbox for example.</p>
<p>The application does not have to keep the string around after setting this option.</p>
<p>Using this option multiple times makes the last set string override the previous ones. Set it to NULL to disable its use again.</p> <h2>DEFAULT</h2>
<p>blank</p> <h2>PROTOCOLS</h2>
<p>This functionality affects imap only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;imap://example.com/&quot;);
    curl_easy_setopt(curl, CURLOPT_USERNAME, &quot;Kurt&quot;);
    curl_easy_setopt(curl, CURLOPT_PASSWORD, &quot;xipj3plmq&quot;);
    curl_easy_setopt(curl, CURLOPT_SASL_AUTHZID, &quot;Ursel&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.66.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_password/">CURLOPT_PASSWORD</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_username/">CURLOPT_USERNAME</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_userpwd/">CURLOPT_USERPWD</a></b>(3)</p>
