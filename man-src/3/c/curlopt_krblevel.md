---
title: "curlopt_krblevel(3)"
name: "curlopt_krblevel"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_krblevel/"
description: "curlopt_krblevel – FTP kerberos security level"
---

<p>CURLOPT_KRBLEVEL – FTP kerberos security level</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_KRBLEVEL, char *level);</code></pre><h2>DESCRIPTION</h2>
<p>Deprecated. It serves no purpose anymore.</p>
<p>Pass a char pointer as parameter. Set the kerberos security level for FTP; this also enables kerberos awareness. This is a string that should match one of the following: <i>clear</i>, <i>safe</i>, <i>confidential</i> or <i>private</i>. If the string is set but does not match one of these, <i>private</i> is used. Set the string to NULL to disable kerberos support for FTP.</p>
<p>The application does not have to keep the string around after setting this option.</p>
<p>The application does not have to keep the string around after setting this option.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects ftp only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;ftp://example.com/foo.bin&quot;);
    curl_easy_setopt(curl, CURLOPT_KRBLEVEL, &quot;private&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>HISTORY</h2>
<p>Functionality removed in 8.17.0</p>
<p>This option was known as CURLOPT_KRB4LEVEL up to 7.16.3</p> <h2>DEPRECATED</h2>
<p>Deprecated since 8.17.0</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.16.4</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_use_ssl/">CURLOPT_USE_SSL</a></b>(3)</p>
