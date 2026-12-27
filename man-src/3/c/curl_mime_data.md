---
title: "curl_mime_data(3)"
name: "curl_mime_data"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_mime_data/"
description: "curl_mime_data – set a mime part's body data from memory"
---

<p>curl_mime_data – set a mime part's body data from memory</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_mime_data(curl_mimepart *part, const char *data,
                        size_t datasize);</code></pre><h2>DESCRIPTION</h2>
<p><i>curl_mime_data(3)</i> sets a mime part's body content from memory data.</p>
<p><i>part</i> is the mime part to assign contents to, created with <i>curl_mime_addpart(3)</i>.</p>
<p><i>data</i> points to the data that gets copied by this function. The storage may safely be reused after the call.</p>
<p><i>datasize</i> is the number of bytes <i>data</i> points to. It can be set to <i>CURL_ZERO_TERMINATED</i> to indicate <i>data</i> is a null-terminated character string.</p>
<p>Setting a part's contents multiple times is valid: only the value set by the last call is retained. It is possible to unassign part's contents by setting <i>data</i> to NULL.</p>
<p>Setting large data is memory consuming: one might consider using <i>curl_mime_data_cb(3)</i> in such a case.</p> <h2>PROTOCOLS</h2>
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
    /* add data to the part */
    curl_mime_data(part, &quot;raw contents to send&quot;, CURL_ZERO_TERMINATED);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.56.0</p> <h2>RETURN VALUE</h2>
<p>This function returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>. If <i><a href="/docs/linux/man/3-curlopt_errorbuffer/">CURLOPT_ERRORBUFFER</a>(3)</i> was set with <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> there can be an error message stored in the error buffer when non-zero is returned.</p> <h2>SEE ALSO</h2>
<p><b>curl_mime_addpart</b>(3), <b>curl_mime_data_cb</b>(3), <b>curl_mime_name</b>(3), <b>curl_mime_type</b>(3)</p>
