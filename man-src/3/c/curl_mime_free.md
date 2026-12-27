---
title: "curl_mime_free(3)"
name: "curl_mime_free"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_mime_free/"
description: "curl_mime_free – free a previously built mime structure"
---

<p>curl_mime_free – free a previously built mime structure</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
void curl_mime_free(curl_mime *mime);</code></pre><h2>DESCRIPTION</h2>
<p><i>curl_mime_free(3)</i> is used to clean up data previously built/appended with <i>curl_mime_addpart(3)</i> and other mime-handling functions. This must be called when the data has been used, which typically means after <i><a href="/docs/linux/man/3-curl_easy_perform/">curl_easy_perform</a>(3)</i> has been called.</p>
<p>The handle to free is the one you passed to the <i>CURLOPT_MIMEPOST(3)</i> option: attached sub part mime structures must not be explicitly freed as they are by the top structure freeing.</p>
<p><b>mime</b> is the handle as returned from a previous call to <i>curl_mime_init(3)</i> and may be NULL.</p>
<p>Passing in a NULL pointer in <i>mime</i> makes this function return immediately with no action.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http, imap and smtp</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    /* Build the mime message. */
    curl_mime *mime = curl_mime_init(curl);
    /* send off the transfer */
    /* Free multipart message. */
    curl_mime_free(mime);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.56.0</p> <h2>RETURN VALUE</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_free/">curl_free</a></b>(3), <b>curl_mime_init</b>(3)</p>
