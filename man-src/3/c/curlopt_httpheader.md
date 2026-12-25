---
title: "curlopt_httpheader(3)"
name: "curlopt_httpheader"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_httpheader/"
description: "curlopt_httpheader – set of HTTP headers"
---

<p>CURLOPT_HTTPHEADER – set of HTTP headers</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_HTTPHEADER,
                          struct curl_slist *headers);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a linked list of HTTP headers to pass to the server and/or proxy in your HTTP request. The same list can be used for both host and proxy requests.</p>
<p>When used within an IMAP or SMTP request to upload a MIME mail, the given header list establishes the document-level MIME headers to prepend to the uploaded document described by <i>CURLOPT_MIMEPOST(3)</i>. This does not affect raw mail uploads.</p>
<p>When used with HTTP, this option can add new headers, replace internal headers and remove internal headers.</p>
<p>The linked list should be a valid list of <b>struct curl_slist</b> entries properly filled in. Use <i><a href="/docs/linux/man/3-curl_slist_append/">curl_slist_append</a>(3)</i> to create the list and <i><a href="/docs/linux/man/3-curl_slist_free_all/">curl_slist_free_all</a>(3)</i> to free it again after use.</p>
<p>If you provide a header that is otherwise generated and used by libcurl internally, your header alternative is used instead. If you provide a header without content (no data on the right side of the colon) as in <i>Accept:</i>, the internally used header is removed. To forcibly add a header without content (nothing after the colon), use the form <i>name;</i> (using a trailing semicolon).</p>
<p>There are exceptions when suppressing headers. The <i>Connection:</i> header in HTTP/1.1 cannot be overridden. You can provide values for it, but should a request require specific ones, they are always added to your own.</p>
<p>The headers included in the linked list <b>must not</b> be CRLF-terminated, since libcurl adds CRLF after each header item itself. Failure to comply with this might result in strange behavior. libcurl passes on the verbatim strings you give it, without any filter or other safe guards. That includes white space and control characters.</p>
<p>The first line in an HTTP request (containing the method, usually a GET or POST) is not a header and cannot be replaced using this option. Only the lines following the request-line are headers. Adding this method line in this list of headers only causes your request to send an invalid header. Use <i><a href="/docs/linux/man/3-curlopt_customrequest/">CURLOPT_CUSTOMREQUEST</a>(3)</i> to change the method.</p>
<p>When this option is passed to <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i>, libcurl does not copy the entire list so you <b>must</b> keep it around until you no longer use this <i>handle</i> for a transfer before you call <i><a href="/docs/linux/man/3-curl_slist_free_all/">curl_slist_free_all</a>(3)</i> on the list.</p>
<p>Using this option multiple times makes the last set list override the previous ones. Set it to NULL to disable its use again.</p>
<p>The most commonly replaced HTTP headers have &quot;shortcuts&quot; in the options <i><a href="/docs/linux/man/3-curlopt_cookie/">CURLOPT_COOKIE</a>(3)</i>, <i><a href="/docs/linux/man/3-curlopt_useragent/">CURLOPT_USERAGENT</a>(3)</i> and <i><a href="/docs/linux/man/3-curlopt_referer/">CURLOPT_REFERER</a>(3)</i>. We recommend using those.</p>
<p>There is an alternative option that sets or replaces headers only for requests that are sent with CONNECT to a proxy: <i><a href="/docs/linux/man/3-curlopt_proxyheader/">CURLOPT_PROXYHEADER</a>(3)</i>. Use <i><a href="/docs/linux/man/3-curlopt_headeropt/">CURLOPT_HEADEROPT</a>(3)</i> to control the behavior.</p> <h2>SPECIFIC HTTP HEADERS</h2>
<p>Setting some specific headers causes libcurl to act differently.</p>
<dl> 
<dt>Host:</dt> 
<dd>The specified hostname is used for cookie matching if the cookie engine is also enabled for this transfer. If the request is done over HTTP/2 or HTTP/3, the custom hostname is instead used in the &quot;:authority&quot; header field and Host: is not sent at all over the wire.</dd> 
<dt>Transfer-Encoding: chunked</dt> 
<dd>Tells libcurl the upload is to be done using this chunked encoding instead of providing the Content-Length: field in the request.</dd>
</dl> <h2>SPECIFIC MIME HEADERS</h2>
<p>When used to build a MIME email for IMAP or SMTP, the following document-level headers can be set to override libcurl-generated values:</p>
<dl> 
<dt>Mime-Version:</dt> 
<dd>Tells the parser at the receiving site how to interpret the MIME framing. It defaults to &quot;1.0&quot; and should normally not be altered.</dd> 
<dt>Content-Type:</dt> 
<dd>Indicates the document's global structure type. By default, libcurl sets it to &quot;multipart/mixed&quot;, describing a document made of independent parts. When a MIME mail is only composed of alternative representations of the same data (i.e.: HTML and plain text), this header must be set to &quot;multipart/alternative&quot;. In all cases the value must be of the form &quot;multipart/*&quot; to respect the document structure and may not include the &quot;boundary=&quot; parameter.</dd>
</dl>
<p>Other specific headers that do not have a libcurl default value but are strongly desired by mail delivery and user agents should also be included. These are <i>From:</i>, <i>To:</i>, <i>Date:</i> and <i>Subject:</i> among others and their presence and value is generally checked by anti-spam utilities.</p> <h2>SECURITY CONCERNS</h2>
<p>By default, this option makes libcurl send the given headers in all HTTP requests done by this handle. You should therefore use this option with caution if you for example connect to the remote site using a proxy and a CONNECT request, you should to consider if that proxy is supposed to also get the headers. They may be private or otherwise sensitive to leak.</p>
<p>Use <i><a href="/docs/linux/man/3-curlopt_headeropt/">CURLOPT_HEADEROPT</a>(3)</i> to make the headers only get sent to where you intend them to get sent.</p>
<p>Custom headers are sent in all requests done by the easy handle, which implies that if you tell libcurl to follow redirects (<i><a href="/docs/linux/man/3-curlopt_followlocation/">CURLOPT_FOLLOWLOCATION</a>(3)</i>), the same set of custom headers is sent in the subsequent request. Redirects can of course go to other hosts and thus those servers get all the contents of your custom headers too.</p>
<p>Starting in 7.58.0, libcurl specifically prevents &quot;Authorization:&quot; headers from being sent to other hosts than the first used one, unless specifically permitted with the <i><a href="/docs/linux/man/3-curlopt_unrestricted_auth/">CURLOPT_UNRESTRICTED_AUTH</a>(3)</i> option.</p>
<p>Starting in 7.64.0, libcurl specifically prevents &quot;Cookie:&quot; headers from being sent to other hosts than the first used one, unless specifically permitted with the <i><a href="/docs/linux/man/3-curlopt_unrestricted_auth/">CURLOPT_UNRESTRICTED_AUTH</a>(3)</i> option.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http, imap and smtp</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  struct curl_slist *list = NULL;
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    /* add this header */
    list = curl_slist_append(list, &quot;Shoesize: 10&quot;);
    /* remove this header */
    list = curl_slist_append(list, &quot;Accept:&quot;);
    /* change this header */
    list = curl_slist_append(list, &quot;Host: example.net&quot;);
    curl_easy_setopt(curl, CURLOPT_HTTPHEADER, list);
    result = curl_easy_perform(curl);
    curl_slist_free_all(list); /* free the list */
    curl_easy_cleanup(curl);
  }
}</pre> <h2>HISTORY</h2>
<p>Use for MIME mail added in 7.56.0.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_customrequest/">CURLOPT_CUSTOMREQUEST</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_header/">CURLOPT_HEADER</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_headeropt/">CURLOPT_HEADEROPT</a></b>(3), <b>CURLOPT_MIMEPOST</b>(3), <b><a href="/docs/linux/man/3-curlopt_proxyheader/">CURLOPT_PROXYHEADER</a></b>(3), <b>curl_mime_init</b>(3)</p>
