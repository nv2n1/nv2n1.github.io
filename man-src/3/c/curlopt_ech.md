---
title: "CURLOPT_ECH(3)"
name: "curlopt_ech"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_ech/"
description: "CURLOPT_ECH – configuration for Encrypted Client Hello"
---

<p>CURLOPT_ECH – configuration for Encrypted Client Hello</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_ECH, char *config);</code></pre><h2>DESCRIPTION</h2>
<p>ECH is only compatible with TLSv1.3.</p>
<p>This experimental feature requires a special build of OpenSSL, as ECH is not yet supported in OpenSSL releases. In contrast ECH is supported by the latest BoringSSL, wolfSSL and Rustls-ffi releases.</p>
<p>There is also a known issue with using wolfSSL which does not support ECH when the HelloRetryRequest mechanism is used.</p>
<p>Pass a string that specifies configuration details for ECH. In all cases, if ECH is attempted, it may fail for various reasons. The keywords supported are:</p>
<dl> 
<dt>false</dt> 
<dd>Turns off ECH.</dd> 
<dt>grease</dt> 
<dd>Instructs client to emit a GREASE ECH extension. (The connection fails if ECH is attempted but fails.)</dd> 
<dt>true</dt> 
<dd>Instructs client to attempt ECH, if possible, but to not fail if attempting ECH is not possible.</dd> 
<dt>hard</dt> 
<dd>Instructs client to attempt ECH and fail if attempting ECH is not possible.</dd> 
<dt>ecl:&lt;base64-value&gt;</dt> 
<dd>If the string starts with <i>ecl:</i> then the remainder of the string should be a base64-encoded ECHConfigList that is used for ECH rather than attempting to download such a value from the DNS.</dd> 
<dt>pn:&lt;name&gt;</dt> 
<dd>If the string starts with <i>pn:</i> then the remainder of the string should be a DNS/hostname that is used to over-ride the public_name field of the ECHConfigList that is used for ECH.</dd>
</dl>
<p>The application does not have to keep the string around after setting this option.</p>
<p>Using this option multiple times makes the last set string override the previous ones. Set it to NULL or &quot;false&quot; to disable its use again.</p> <h2>DEFAULT</h2>
<p>NULL, meaning ECH is disabled.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all TLS based protocols: HTTPS, FTPS, IMAPS, POP3S, SMTPS etc.</p>
<p>This option works only with the following TLS backends: OpenSSL, Rustls and wolfSSL</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  const char *config = \
    &quot;ecl:AED+DQA87wAgACB/RuzUCsW3uBbSFI7mzD63TUXpI8sGDTnFTbFCDpa+&quot; \
    &quot;CAAEAAEAAQANY292ZXIuZGVmby5pZQAA&quot;;
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_ECH, config);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 8.8.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLOPT_DOH_URL</b>(3)</p>
