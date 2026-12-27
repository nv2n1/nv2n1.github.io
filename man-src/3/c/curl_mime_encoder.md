---
title: "curl_mime_encoder(3)"
name: "curl_mime_encoder"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_mime_encoder/"
description: "curl_mime_encoder – set a mime part's encoder and content transfer encoding"
---

<p>curl_mime_encoder – set a mime part's encoder and content transfer encoding</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_mime_encoder(curl_mimepart *part, const char *encoding);</code></pre><h2>DESCRIPTION</h2>
<p>curl_mime_encoder() requests a mime part's content to be encoded before being transmitted.</p>
<p><i>part</i> is the part's handle to assign an encoder. <i>encoding</i> is a pointer to a null-terminated encoding scheme. It may be set to NULL to disable an encoder previously attached to the part. The encoding scheme storage may safely be reused after this function returns.</p>
<p>Setting a part's encoder multiple times is valid: only the value set by the last call is retained.</p>
<p>Upon multipart rendering, the part's content is encoded according to the pertaining scheme and a corresponding <i>&quot;Content-Transfer-Encoding&quot;</i> header is added to the part.</p>
<p>Supported encoding schemes are:</p>
<p>&quot;<i>binary</i>&quot;: the data is left unchanged, the header is added.</p>
<p>&quot;<i>8bit</i>&quot;: header added, no data change.</p>
<p>&quot;<i>7bit</i>&quot;: the data is unchanged, but is each byte is checked to be a 7-bit value; if not, a read error occurs.</p>
<p>&quot;<i>base64</i>&quot;: Data is converted to base64 encoding, then split in CRLF-terminated lines of at most 76 characters.</p>
<p>&quot;<i>quoted-printable</i>&quot;: data is encoded in quoted printable lines of at most 76 characters. Since the resulting size of the final data cannot be determined prior to reading the original data, it is left as unknown, causing chunked transfer in HTTP. For the same reason, this encoder may not be used with IMAP. This encoder targets text data that is mostly ASCII and should not be used with other types of data.</p>
<p>If the original data is already encoded in such a scheme, a custom <i>Content-Transfer-Encoding</i> header should be added with <i>curl_mime_headers(3)</i> instead of setting a part encoder.</p>
<p>Encoding should not be applied to multiparts, thus the use of this function on a part with content set with <i>curl_mime_subparts(3)</i> is strongly discouraged.</p> <h2>PROTOCOLS</h2>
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
    /* send a file */
    curl_mime_filedata(part, &quot;image.png&quot;);
    /* encode file data in base64 for transfer */
    curl_mime_encoder(part, &quot;base64&quot;);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.56.0</p> <h2>RETURN VALUE</h2>
<p>This function returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>. If <i><a href="/docs/linux/man/3-curlopt_errorbuffer/">CURLOPT_ERRORBUFFER</a>(3)</i> was set with <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> there can be an error message stored in the error buffer when non-zero is returned.</p> <h2>SEE ALSO</h2>
<p><b>curl_mime_addpart</b>(3), <b>curl_mime_headers</b>(3), <b>curl_mime_subparts</b>(3)</p>
