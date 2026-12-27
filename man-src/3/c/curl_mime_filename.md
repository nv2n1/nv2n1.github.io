---
title: "curl_mime_filename(3)"
name: "curl_mime_filename"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_mime_filename/"
description: "curl_mime_filename – set a mime part's remote filename"
---

<p>curl_mime_filename – set a mime part's remote filename</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_mime_filename(curl_mimepart *part,
                            const char *filename);</code></pre><h2>DESCRIPTION</h2>
<p><i>curl_mime_filename(3)</i> sets a mime part's remote filename. When remote filename is set, content data is processed as a file, whatever is the part's content source. A part's remote filename is transmitted to the server in the associated Content-Disposition generated header.</p>
<p><i>part</i> is the part's handle to assign the remote filename to.</p>
<p><i>filename</i> points to the null-terminated filename string; it may be set to NULL to remove a previously attached remote filename.</p>
<p>The remote filename string is copied into the part, thus the associated storage may safely be released or reused after call. Setting a part's file name multiple times is valid: only the value set by the last call is retained.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http, imap and smtp</p> <h2>EXAMPLE</h2>
<pre>static char imagebuf[]=&quot;imagedata&quot;;
int main(void)
{
  curl_mime *mime;
  curl_mimepart *part;
  CURL *curl = curl_easy_init();
  if(curl) {
    /* create a mime handle */
    mime = curl_mime_init(curl);
    /* add a part */
    part = curl_mime_addpart(mime);
    /* send image data from memory */
    curl_mime_data(part, imagebuf, sizeof(imagebuf));
    /* set a filename to make it look like a file upload */
    curl_mime_filename(part, &quot;image.png&quot;);
    /* set name */
    curl_mime_name(part, &quot;data&quot;);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.56.0</p> <h2>RETURN VALUE</h2>
<p>This function returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>. If <i><a href="/docs/linux/man/3-curlopt_errorbuffer/">CURLOPT_ERRORBUFFER</a>(3)</i> was set with <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> there can be an error message stored in the error buffer when non-zero is returned.</p> <h2>SEE ALSO</h2>
<p><b>curl_mime_addpart</b>(3), <b>curl_mime_data</b>(3), <b>curl_mime_filedata</b>(3)</p>
