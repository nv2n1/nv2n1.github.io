---
title: "curl_mime_name(3)"
name: "curl_mime_name"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_mime_name/"
description: "curl_mime_name – set a mime part's name"
---

<p>curl_mime_name – set a mime part's name</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_mime_name(curl_mimepart *part, const char *name);</code></pre><h2>DESCRIPTION</h2>
<p><i>curl_mime_name(3)</i> sets a mime part's name. This is the way HTTP form fields are named.</p>
<p><i>part</i> is the part's handle to assign a name to.</p>
<p><i>name</i> points to the null-terminated name string.</p>
<p>The name string is copied into the part, thus the associated storage may safely be released or reused after call. Setting a part's name multiple times is valid: only the value set by the last call is retained. It is possible to reset the name of a part by setting <i>name</i> to NULL.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http, imap and smtp</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  curl_mime *mime;
  curl_mimepart *part;
  CURL *curl = curl_easy_init();
  if(curl) {
    /* create a mime handle */
    mime = curl_mime_init(curl);
    /* add a part */
    part = curl_mime_addpart(mime);
    /* give the part a name */
    curl_mime_name(part, &quot;shoe_size&quot;);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.56.0</p> <h2>RETURN VALUE</h2>
<p>This function returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>. If <i><a href="/docs/linux/man/3-curlopt_errorbuffer/">CURLOPT_ERRORBUFFER</a>(3)</i> was set with <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> there can be an error message stored in the error buffer when non-zero is returned.</p> <h2>SEE ALSO</h2>
<p><b>curl_mime_addpart</b>(3), <b>curl_mime_data</b>(3), <b>curl_mime_type</b>(3)</p>
