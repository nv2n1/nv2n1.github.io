---
title: "CURLOPT_MIME_OPTIONS(3)"
name: "curlopt_mime_options"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_mime_options/"
description: "CURLOPT_MIME_OPTIONS – set MIME option flags"
---

<p>CURLOPT_MIME_OPTIONS – set MIME option flags</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_MIME_OPTIONS, long options);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long that holds a bitmask of options. Each bit is a boolean flag used while encoding a MIME tree or multipart form data.</p>
<p>Available bits are:</p>
<dl> 
<dt>CURLMIMEOPT_FORMESCAPE</dt> 
<dd>Tells libcurl to escape multipart form field and filenames using the backslash-escaping algorithm rather than percent-encoding (HTTP only). <p>Backslash-escaping consists in preceding backslashes and double quotes with a backslash. Percent encoding maps all occurrences of double quote, carriage return and line feed to %22, %0D and %0A respectively.</p> <p>Before version 7.81.0, percent-encoding was never applied.</p> <p>HTTP browsers used to do backslash-escaping in the past but have over time transitioned to use percent-encoding. This option allows one to address server-side applications that have not yet have been converted.</p> <p>As an example, consider field or filename <i>strangename&quot;kind</i>. When the containing multipart form is sent, this is normally transmitted as <i>strangename%22kind</i>. When this option is set, it is sent as <i>strangename&quot;kind</i>.</p> </dd>
</dl> <h2>DEFAULT</h2>
<p>0, meaning disabled.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http, imap and smtp</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  curl_mime *form = NULL;
  if(curl) {
    CURLcode result = CURLE_OK;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    curl_easy_setopt(curl, CURLOPT_MIME_OPTIONS, CURLMIMEOPT_FORMESCAPE);
    form = curl_mime_init(curl);
    if(form) {
      curl_mimepart *part = curl_mime_addpart(form);
      if(part) {
        curl_mime_filedata(part, &quot;strange\\file\\name&quot;);
        curl_mime_name(part, &quot;strange\&quot;field\&quot;name&quot;);
        curl_easy_setopt(curl, CURLOPT_MIMEPOST, form);
        /* Perform the request */
        result = curl_easy_perform(curl);
      }
    }
    curl_easy_cleanup(curl);
    curl_mime_free(form);
  }
}</pre> <h2>HISTORY</h2>
<p><b>CURLMIMEOPT_FORMESCAPE</b> macro became <i>long</i> type in 8.16.0, prior to this version a <i>long</i> cast was necessary when passed to <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i>.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.81.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_httppost/">CURLOPT_HTTPPOST</a></b>(3), <b>CURLOPT_MIMEPOST</b>(3)</p>
