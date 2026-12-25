---
title: "curlopt_customrequest(3)"
name: "curlopt_customrequest"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_customrequest/"
description: "curlopt_customrequest – custom request method"
---

<p>CURLOPT_CUSTOMREQUEST – custom request method</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_CUSTOMREQUEST, char *method);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a null-terminated string as parameter.</p>
<p>When changing the request <i>method</i> by setting <i><a href="/docs/linux/man/3-curlopt_customrequest/">CURLOPT_CUSTOMREQUEST</a>(3)</i>, you do not actually change how libcurl behaves or acts: you only change the actual string sent in the request.</p>
<p>libcurl passes on the verbatim string in its request without any filter or other safe guards. That includes white space and control characters.</p>
<p>The application does not have to keep the string around after setting this option.</p>
<p>Using this option multiple times makes the last set string override the previous ones. Restore to the internal default by setting this to NULL.</p>
<p>This option can be used to specify the request:</p>
<dl> 
<dt>HTTP</dt> 
<dd>Instead of GET or HEAD when performing HTTP based requests. This is particularly useful, for example, for performing an HTTP DELETE request. <p>For example:</p> <p>When you tell libcurl to do a HEAD request, but then specify a GET though a custom request libcurl still acts as if it sent a HEAD. To switch to a proper HEAD use <i><a href="/docs/linux/man/3-curlopt_nobody/">CURLOPT_NOBODY</a>(3)</i>, to switch to a proper POST use <i><a href="/docs/linux/man/3-curlopt_post/">CURLOPT_POST</a>(3)</i> or <i><a href="/docs/linux/man/3-curlopt_postfields/">CURLOPT_POSTFIELDS</a>(3)</i> and to switch to a proper GET use <i><a href="/docs/linux/man/3-curlopt_httpget/">CURLOPT_HTTPGET</a>(3)</i>.</p> <p>Many people have wrongly used this option to replace the entire request with their own, including multiple headers and POST contents. While that might work in many cases, it might cause libcurl to send invalid requests and it could possibly confuse the remote server badly. Use <i><a href="/docs/linux/man/3-curlopt_post/">CURLOPT_POST</a>(3)</i> and <i><a href="/docs/linux/man/3-curlopt_postfields/">CURLOPT_POSTFIELDS</a>(3)</i> to set POST data. Use <i><a href="/docs/linux/man/3-curlopt_httpheader/">CURLOPT_HTTPHEADER</a>(3)</i> to replace or extend the set of headers sent by libcurl. Use <i><a href="/docs/linux/man/3-curlopt_http_version/">CURLOPT_HTTP_VERSION</a>(3)</i> to change the HTTP version.</p> <p>When this option is used together with <i><a href="/docs/linux/man/3-curlopt_followlocation/">CURLOPT_FOLLOWLOCATION</a>(3)</i>, the custom set method overrides the method libcurl could otherwise change to for the subsequent requests. You can fine-tune that decision by using the CURLFOLLOW_OBEYCODE bit to <i><a href="/docs/linux/man/3-curlopt_followlocation/">CURLOPT_FOLLOWLOCATION</a>(3)</i> to make redirects adhere to the redirect response code as the protocol instructs.</p> </dd> 
<dt>FTP</dt> 
<dd>Instead of LIST and NLST when performing FTP directory listings.</dd> 
<dt>IMAP</dt> 
<dd>Instead of LIST when issuing IMAP based requests.</dd> 
<dt>POP3</dt> 
<dd>Instead of LIST and RETR when issuing POP3 based requests. <p>For example:</p> <p>When you tell libcurl to use a custom request it behaves like a LIST or RETR command was sent where it expects data to be returned by the server. As such <i><a href="/docs/linux/man/3-curlopt_nobody/">CURLOPT_NOBODY</a>(3)</i> should be used when specifying commands such as <b>DELE</b> and <b>NOOP</b> for example.</p> </dd> 
<dt>SMTP</dt> 
<dd>Instead of a <b>HELP</b> or <b>VRFY</b> when issuing SMTP based requests. <p>For example:</p> <p>Normally a multi line response is returned which can be used, in conjunction with <i><a href="/docs/linux/man/3-curlopt_mail_rcpt/">CURLOPT_MAIL_RCPT</a>(3)</i>, to specify an EXPN request. If the <i><a href="/docs/linux/man/3-curlopt_nobody/">CURLOPT_NOBODY</a>(3)</i> option is specified then the request can be used to issue <b>NOOP</b> and <b>RSET</b> commands.</p> </dd>
</dl> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects ftp, http, imap, pop3 and smtp</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/foo.bin&quot;);
    /* DELETE the given path */
    curl_easy_setopt(curl, CURLOPT_CUSTOMREQUEST, &quot;DELETE&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_EFFECTIVE_METHOD</b>(3), <b><a href="/docs/linux/man/3-curlopt_httpheader/">CURLOPT_HTTPHEADER</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_nobody/">CURLOPT_NOBODY</a></b>(3), <b>CURLOPT_REQUEST_TARGET</b>(3)</p>
