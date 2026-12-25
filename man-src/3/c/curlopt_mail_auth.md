---
title: "curlopt_mail_auth(3)"
name: "curlopt_mail_auth"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_mail_auth/"
description: "curlopt_mail_auth – SMTP authentication address"
---

<p>CURLOPT_MAIL_AUTH – SMTP authentication address</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_MAIL_AUTH, char *auth);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a null-terminated string as parameter. This is used to specify the authentication address (identity) of a submitted message that is being relayed to another server.</p>
<p>This optional parameter allows co-operating agents in a trusted environment to communicate the authentication of individual messages and should only be used by the application program, using libcurl, if the application is itself a mail server acting in such an environment. If the application is operating as such and the AUTH address is not known or is invalid, then an empty string should be used for this parameter.</p>
<p>Unlike <i><a href="/docs/linux/man/3-curlopt_mail_from/">CURLOPT_MAIL_FROM</a>(3)</i> and <i><a href="/docs/linux/man/3-curlopt_mail_rcpt/">CURLOPT_MAIL_RCPT</a>(3)</i>, the address should not be specified within a pair of angled brackets (&lt;&gt;). If an empty string is used, a pair of brackets is sent by libcurl as required by RFC 2554.</p>
<p>The application does not have to keep the string around after setting this option.</p>
<p>Using this option multiple times makes the last set string override the previous ones. Set it to NULL to disable its use again.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects smtp only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;smtp://example.com/&quot;);
    curl_easy_setopt(curl, CURLOPT_MAIL_AUTH, &quot;&lt;secret@cave&gt;&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.25.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_mail_from/">CURLOPT_MAIL_FROM</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_mail_rcpt/">CURLOPT_MAIL_RCPT</a></b>(3)</p>
