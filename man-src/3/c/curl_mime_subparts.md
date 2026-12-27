---
title: "curl_mime_subparts(3)"
name: "curl_mime_subparts"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_mime_subparts/"
description: "curl_mime_subparts – set sub-parts of a multipart mime part"
---

<p>curl_mime_subparts – set sub-parts of a multipart mime part</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_mime_subparts(curl_mimepart *part, curl_mime *subparts);</code></pre><h2>DESCRIPTION</h2>
<p><i>curl_mime_subparts(3)</i> sets a multipart mime part's content from a mime structure.</p>
<p><i>part</i> is a handle to the multipart part.</p>
<p><i>subparts</i> is a mime structure handle holding the sub-parts. After <i>curl_mime_subparts(3)</i> succeeds, the mime structure handle belongs to the multipart part and must not be freed explicitly. It may however be updated by subsequent calls to mime API functions.</p>
<p>Setting a part's contents multiple times is valid: only the value set by the last call is retained. It is possible to unassign previous part's contents by setting <i>subparts</i> to NULL.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http, imap and smtp</p> <h2>EXAMPLE</h2>
<pre>static char *inline_html = &quot;&lt;title&gt;example&lt;/title&gt;&quot;;
static char *inline_text = &quot;once upon the time&quot;;
int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    struct curl_slist *slist;
    /* The inline part is an alternative proposing the html and the text
       versions of the email. */
    curl_mime *alt = curl_mime_init(curl);
    curl_mimepart *part;
    /* HTML message. */
    part = curl_mime_addpart(alt);
    curl_mime_data(part, inline_html, CURL_ZERO_TERMINATED);
    curl_mime_type(part, &quot;text/html&quot;);
    /* Text message. */
    part = curl_mime_addpart(alt);
    curl_mime_data(part, inline_text, CURL_ZERO_TERMINATED);
    /* Create the inline part. */
    part = curl_mime_addpart(alt);
    curl_mime_subparts(part, alt);
    curl_mime_type(part, &quot;multipart/alternative&quot;);
    slist = curl_slist_append(NULL, &quot;Content-Disposition: inline&quot;);
    curl_mime_headers(part, slist, 1);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.56.0</p> <h2>RETURN VALUE</h2>
<p>This function returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>. If <i><a href="/docs/linux/man/3-curlopt_errorbuffer/">CURLOPT_ERRORBUFFER</a>(3)</i> was set with <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> there can be an error message stored in the error buffer when non-zero is returned.</p> <h2>SEE ALSO</h2>
<p><b>curl_mime_addpart</b>(3), <b>curl_mime_init</b>(3)</p>
