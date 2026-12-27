---
title: "CURLOPT_MIMEPOST(3)"
name: "curlopt_mimepost"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_mimepost/"
description: "CURLOPT_MIMEPOST – send data from mime structure"
---

<p>CURLOPT_MIMEPOST – send data from mime structure</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
curl_mime *mime;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_MIMEPOST, mime);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a mime handle previously obtained from <i>curl_mime_init(3)</i>.</p>
<p>This setting is supported by the HTTP protocol to post forms and by the SMTP and IMAP protocols to provide the email data to send/upload.</p>
<p>This option is the preferred way of posting an HTTP form, replacing and extending the <i><a href="/docs/linux/man/3-curlopt_httppost/">CURLOPT_HTTPPOST</a>(3)</i> option.</p>
<p>When setting <i>CURLOPT_MIMEPOST(3)</i> to NULL, libcurl resets the request type for HTTP to the default to disable the POST. Typically that would mean it is reset to GET. Instead you should set a desired request method explicitly.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http, imap and smtp</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    curl_mime *multipart = curl_mime_init(curl);
    if(multipart) {
      CURLcode result;
      curl_mimepart *part = curl_mime_addpart(multipart);
      curl_mime_name(part, &quot;name&quot;);
      curl_mime_data(part, &quot;daniel&quot;, CURL_ZERO_TERMINATED);
      part = curl_mime_addpart(multipart);
      curl_mime_name(part, &quot;project&quot;);
      curl_mime_data(part, &quot;curl&quot;, CURL_ZERO_TERMINATED);
      part = curl_mime_addpart(multipart);
      curl_mime_name(part, &quot;logotype-image&quot;);
      curl_mime_filedata(part, &quot;curl.png&quot;);
      /* Set the form info */
      curl_easy_setopt(curl, CURLOPT_MIMEPOST, multipart);
      result = curl_easy_perform(curl); /* post away */
      curl_mime_free(multipart); /* free the post data */
    }
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.56.0</p> <h2>RETURN VALUE</h2>
<p>This returns CURLE_OK.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_httppost/">CURLOPT_HTTPPOST</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_postfields/">CURLOPT_POSTFIELDS</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_put/">CURLOPT_PUT</a></b>(3), <b>curl_mime_init</b>(3)</p>
