---
title: "curlopt_use_ssl(3)"
name: "curlopt_use_ssl"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_use_ssl/"
description: "curlopt_use_ssl – request using SSL / TLS for the transfer"
---

<p>CURLOPT_USE_SSL – request using SSL / TLS for the transfer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_USE_SSL, long level);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long using one of the values from below, to make libcurl use your desired <i>level</i> of SSL for the transfer.</p>
<p>These are all protocols that start out plain text and get &quot;upgraded&quot; to SSL using the STARTTLS command.</p>
<p>This is for enabling SSL/TLS when you use FTP, SMTP, POP3, IMAP etc.</p>
<dl> 
<dt>CURLUSESSL_NONE</dt> 
<dd>Do not attempt to use SSL.</dd> 
<dt>CURLUSESSL_TRY</dt> 
<dd>Try using SSL, proceed as normal otherwise. Note that server may close the connection if the negotiation fails. This level is <i>insecure</i> and should be avoided since it allows the connection to remain unprotected.</dd> 
<dt>CURLUSESSL_CONTROL</dt> 
<dd>Require SSL for the control connection or fail with <i>CURLE_USE_SSL_FAILED</i>. This level is partially <i>insecure</i> and should be avoided since it lets the data connection remain unprotected. <p>This level is meant for FTP, since that is the only protocol with separate connections for control and data. If used for IMAP, POP3 or SMTP it equals <i>CURLUSESSL_ALL</i>.</p> </dd> 
<dt>CURLUSESSL_ALL</dt> 
<dd>Require SSL for all communication or fail with <i>CURLE_USE_SSL_FAILED</i>.</dd>
</dl> <h2>DEFAULT</h2>
<p>CURLUSESSL_NONE</p> <h2>PROTOCOLS</h2>
<p>This functionality affects ftp, imap, pop3 and smtp</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;ftp://example.com/dir/file.ext&quot;);
    /* require use of SSL for this, or fail */
    curl_easy_setopt(curl, CURLOPT_USE_SSL, CURLUSESSL_ALL);
    /* Perform the request */
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>HISTORY</h2>
<p>This option was known as CURLOPT_FTP_SSL up to 7.16.4. Supported by LDAP since 7.81.0. Fully supported by the OpenLDAP backend only.</p>
<p><b>CURLUSESSL_</b>* enums became <i>long</i> types in 8.13.0, prior to this version a <i>long</i> cast was necessary when passed to <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i>.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.17.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLOPT_PROXY_SSLVERSION</b>(3), <b><a href="/docs/linux/man/3-curlopt_sslversion/">CURLOPT_SSLVERSION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_ssl_options/">CURLOPT_SSL_OPTIONS</a></b>(3)</p>
