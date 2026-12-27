---
title: "curl_mime_addpart(3)"
name: "curl_mime_addpart"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_mime_addpart/"
description: "curl_mime_addpart – append a new empty part to a mime structure"
---

<p>curl_mime_addpart – append a new empty part to a mime structure</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
curl_mimepart *curl_mime_addpart(curl_mime *mime);</code></pre><h2>DESCRIPTION</h2>
<p><i>curl_mime_addpart(3)</i> creates and appends a new empty part to the given mime structure and returns a handle to it. The returned part handle can subsequently be populated using functions from the mime API.</p>
<p><i>mime</i> is the handle of the mime structure in which the new part must be appended.</p> <h2>PROTOCOLS</h2>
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
    /* continue and set name + data to the part */
    curl_mime_data(part, &quot;This is the field data&quot;, CURL_ZERO_TERMINATED);
    curl_mime_name(part, &quot;data&quot;);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.56.0</p> <h2>RETURN VALUE</h2>
<p>A mime part structure handle, or NULL upon failure.</p> <h2>SEE ALSO</h2>
<p><b>curl_mime_data</b>(3), <b>curl_mime_data_cb</b>(3), <b>curl_mime_encoder</b>(3), <b>curl_mime_filedata</b>(3), <b>curl_mime_filename</b>(3), <b>curl_mime_headers</b>(3), <b>curl_mime_init</b>(3), <b>curl_mime_name</b>(3), <b>curl_mime_subparts</b>(3), <b>curl_mime_type</b>(3)</p>
