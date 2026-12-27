---
title: "curl_mime_init(3)"
name: "curl_mime_init"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_mime_init/"
description: "curl_mime_init – create a mime handle"
---

<p>curl_mime_init – create a mime handle</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
curl_mime *curl_mime_init(CURL *easy_handle);</code></pre><h2>DESCRIPTION</h2>
<p><i>curl_mime_init(3)</i> creates a handle to a new empty mime structure. This mime structure can be subsequently filled using the mime API, then attached to some easy handle using option <i>CURLOPT_MIMEPOST(3)</i> within a <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> call or added as a multipart in another mime handle's part using <i>curl_mime_subparts(3)</i>.</p>
<p><i>easy_handle</i> is used for part separator randomization and error reporting. Since 7.87.0, it does not need to be the final target handle.</p>
<p>Using a mime handle is the recommended way to post an HTTP form, format and send a multi-part email with SMTP or upload such an email to an IMAP server.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http, imap and smtp</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *easy = curl_easy_init();
  curl_mime *mime;
  curl_mimepart *part;
  /* Build an HTTP form with a single field named &quot;data&quot;, */
  mime = curl_mime_init(easy);
  part = curl_mime_addpart(mime);
  curl_mime_data(part, &quot;This is the field data&quot;, CURL_ZERO_TERMINATED);
  curl_mime_name(part, &quot;data&quot;);
  /* Post and send it. */
  curl_easy_setopt(easy, CURLOPT_MIMEPOST, mime);
  curl_easy_setopt(easy, CURLOPT_URL, &quot;https://example.com&quot;);
  curl_easy_perform(easy);
  /* Clean-up. */
  curl_easy_cleanup(easy);
  curl_mime_free(mime);
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.56.0</p> <h2>RETURN VALUE</h2>
<p>A mime struct handle, or NULL upon failure.</p> <h2>SEE ALSO</h2>
<p><b>CURLOPT_MIMEPOST</b>(3), <b>curl_mime_addpart</b>(3), <b>curl_mime_free</b>(3), <b>curl_mime_subparts</b>(3)</p>
