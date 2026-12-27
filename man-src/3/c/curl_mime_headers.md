---
title: "curl_mime_headers(3)"
name: "curl_mime_headers"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_mime_headers/"
description: "curl_mime_headers – set a mime part's custom headers"
---

<p>curl_mime_headers – set a mime part's custom headers</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_mime_headers(curl_mimepart *part,
                           struct curl_slist *headers, int take_ownership);</code></pre><h2>DESCRIPTION</h2>
<p><i>curl_mime_headers(3)</i> sets a mime part's custom headers.</p>
<p><i>part</i> is the part's handle to assign the custom headers list to.</p>
<p><i>headers</i> is the head of a list of custom headers; it may be set to NULL to remove a previously attached custom header list.</p>
<p><i>take_ownership</i>: when non-zero, causes the list to be freed upon replacement or mime structure deletion; in this case the list must not be freed explicitly.</p>
<p>Setting a part's custom headers list multiple times is valid: only the value set by the last call is retained.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http, imap and smtp</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  struct curl_slist *headers = NULL;
  CURL *easy = curl_easy_init();
  curl_mime *mime;
  curl_mimepart *part;
  headers = curl_slist_append(headers, &quot;Custom-Header: mooo&quot;);
  mime = curl_mime_init(easy);
  part = curl_mime_addpart(mime);
  /* use these headers in the part, takes ownership */
  curl_mime_headers(part, headers, 1);
  /* pass on this data */
  curl_mime_data(part, &quot;12345679&quot;, CURL_ZERO_TERMINATED);
  /* set name */
  curl_mime_name(part, &quot;numbers&quot;);
  /* Post and send it. */
  curl_easy_setopt(easy, CURLOPT_MIMEPOST, mime);
  curl_easy_setopt(easy, CURLOPT_URL, &quot;https://example.com&quot;);
  curl_easy_perform(easy);
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.56.0</p> <h2>RETURN VALUE</h2>
<p>This function returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>. If <i><a href="/docs/linux/man/3-curlopt_errorbuffer/">CURLOPT_ERRORBUFFER</a>(3)</i> was set with <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> there can be an error message stored in the error buffer when non-zero is returned.</p> <h2>SEE ALSO</h2>
<p><b>curl_mime_addpart</b>(3), <b>curl_mime_name</b>(3)</p>
