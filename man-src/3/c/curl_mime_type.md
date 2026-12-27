---
title: "curl_mime_type(3)"
name: "curl_mime_type"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_mime_type/"
description: "curl_mime_type – set a mime part's content type"
---

<p>curl_mime_type – set a mime part's content type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_mime_type(curl_mimepart *part, const char *mimetype);</code></pre><h2>DESCRIPTION</h2>
<p><i>curl_mime_type(3)</i> sets a mime part's content type.</p>
<p><i>part</i> is the part's handle to assign the content type to.</p>
<p><i>mimetype</i> points to the null-terminated file mime type string; it may be set to NULL to remove a previously attached mime type.</p>
<p>The mime type string is copied into the part, thus the associated storage may safely be released or reused after call. Setting a part's type multiple times is valid: only the value set by the last call is retained.</p>
<p>In the absence of a mime type and if needed by the protocol specifications, a default mime type is determined by the context:</p>
<p>- If set as a custom header, use this value.</p>
<p>- application/form-data for an HTTP form post.</p>
<p>- If a remote filename is set, the mime type is taken from the filename extension, or application/octet-stream by default.</p>
<p>- For a multipart part, multipart/mixed.</p>
<p>- text/plain in other cases.</p> <h2>PROTOCOLS</h2>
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
    /* get data from this file */
    curl_mime_filedata(part, &quot;image.png&quot;);
    /* content-type for this part */
    curl_mime_type(part, &quot;image/png&quot;);
    /* set name */
    curl_mime_name(part, &quot;image&quot;);
}
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.56.0</p> <h2>RETURN VALUE</h2>
<p>This function returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>. If <i><a href="/docs/linux/man/3-curlopt_errorbuffer/">CURLOPT_ERRORBUFFER</a>(3)</i> was set with <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> there can be an error message stored in the error buffer when non-zero is returned.</p> <h2>SEE ALSO</h2>
<p><b>curl_mime_addpart</b>(3), <b>curl_mime_data</b>(3), <b>curl_mime_name</b>(3)</p>
