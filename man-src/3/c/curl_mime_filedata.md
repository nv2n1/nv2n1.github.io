---
title: "curl_mime_filedata(3)"
name: "curl_mime_filedata"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_mime_filedata/"
description: "curl_mime_filedata – set a mime part's body data from a file contents"
---

<p>curl_mime_filedata – set a mime part's body data from a file contents</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_mime_filedata(curl_mimepart *part,
                            const char *filename);</code></pre><h2>DESCRIPTION</h2>
<p><i>curl_mime_filedata(3)</i> sets a mime part's body content from the named file's contents. This is an alternative to <i>curl_mime_data(3)</i> for setting data to a mime part.</p>
<p><i>part</i> is the part's to assign contents to.</p>
<p><i>filename</i> points to the null-terminated file's path name. The pointer can be NULL to detach the previous part contents settings. Filename storage can be safely be reused after this call.</p>
<p>As a side effect, the part's remote filename is set to the base name of the given <i>filename</i> if it is a valid named file. This can be undone or overridden by a subsequent call to <i>curl_mime_filename(3)</i>.</p>
<p>The contents of the file is read during the file transfer in a streaming manner to allow huge files to get transferred without using much memory. It therefore requires that the file is kept intact during the entire request.</p>
<p>If the file size cannot be determined before actually reading it (such as for a character device or named pipe), the whole mime structure containing the part is transferred using chunks by HTTP but is rejected by IMAP.</p>
<p>Setting a part's contents multiple times is valid: only the value set by the last call is retained.</p> <h2>PROTOCOLS</h2>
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
    /* send data from this file */
    curl_mime_filedata(part, &quot;image.png&quot;);
    /* set name */
    curl_mime_name(part, &quot;data&quot;);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.56.0</p> <h2>RETURN VALUE</h2>
<p>This function returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>. If <i><a href="/docs/linux/man/3-curlopt_errorbuffer/">CURLOPT_ERRORBUFFER</a>(3)</i> was set with <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> there can be an error message stored in the error buffer when non-zero is returned.</p>
<p>CURLE_READ_ERROR is only an indication that the file is not yet readable: it can be safely ignored at this time, but the file must be made readable before the pertaining easy handle is performed.</p> <h2>SEE ALSO</h2>
<p><b>curl_mime_addpart</b>(3), <b>curl_mime_data</b>(3), <b>curl_mime_filename</b>(3), <b>curl_mime_name</b>(3)</p>
