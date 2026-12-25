---
title: "curlopt_mail_from(3)"
name: "curlopt_mail_from"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_mail_from/"
description: "curlopt_mail_from – SMTP sender address"
---

<p>CURLOPT_MAIL_FROM – SMTP sender address</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_MAIL_FROM, char *from);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a null-terminated string as parameter. This should be used to specify the sender's email address when sending SMTP mail with libcurl.</p>
<p>An originator email address should be specified with angled brackets (&lt;&gt;) around it, which if not specified are added automatically.</p>
<p>In order to specify DSN parameters (as per RFC 3461), the address has to be written in angled brackets, followed by the parameters.</p>
<p>If this parameter is not specified then an empty address is sent to the SMTP server which might cause the email to be rejected.</p>
<p>The application does not have to keep the string around after setting this option.</p>
<p>Using this option multiple times makes the last set string override the previous ones. Set it to NULL to disable its use again.</p> <h2>DEFAULT</h2>
<p>blank</p> <h2>PROTOCOLS</h2>
<p>This functionality affects smtp only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;smtp://example.com/&quot;);
    curl_easy_setopt(curl, CURLOPT_MAIL_FROM, &quot;president@example.com&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.20.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_mail_auth/">CURLOPT_MAIL_AUTH</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_mail_rcpt/">CURLOPT_MAIL_RCPT</a></b>(3)</p>
