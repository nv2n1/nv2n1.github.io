---
title: "CURLOPT_KEEP_SENDING_ON_ERROR(3)"
name: "curlopt_keep_sending_on_error"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_keep_sending_on_error/"
description: "CURLOPT_KEEP_SENDING_ON_ERROR – keep sending on early HTTP response >= 300"
---

<p>CURLOPT_KEEP_SENDING_ON_ERROR – keep sending on early HTTP response &gt;= 300</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_KEEP_SENDING_ON_ERROR,
                          long keep_sending);</code></pre><h2>DESCRIPTION</h2>
<p>A long parameter set to 1 tells the library to keep sending the request body if the HTTP code returned is equal to or larger than 300. The default action would be to stop sending and close the stream or connection.</p>
<p>This option is suitable for manual NTLM authentication, i.e. if an application does not use <i><a href="/docs/linux/man/3-curlopt_httpauth/">CURLOPT_HTTPAUTH</a>(3)</i>, but instead sets &quot;Authorization: NTLM ...&quot; headers manually using <i><a href="/docs/linux/man/3-curlopt_httpheader/">CURLOPT_HTTPHEADER</a>(3)</i>.</p>
<p>Most applications do not need this option.</p> <h2>DEFAULT</h2>
<p>0, stop sending on error</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    curl_easy_setopt(curl, CURLOPT_POSTFIELDS, &quot;sending data&quot;);
    curl_easy_setopt(curl, CURLOPT_KEEP_SENDING_ON_ERROR, 1L);
    result = curl_easy_perform(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.51.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_RESPONSE_CODE</b>(3), <b><a href="/docs/linux/man/3-curlopt_failonerror/">CURLOPT_FAILONERROR</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_httpheader/">CURLOPT_HTTPHEADER</a></b>(3)</p>
