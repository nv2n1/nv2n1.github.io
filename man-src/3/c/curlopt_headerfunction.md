---
title: "curlopt_headerfunction(3)"
name: "curlopt_headerfunction"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_headerfunction/"
description: "curlopt_headerfunction – callback that receives header data"
---

<p>CURLOPT_HEADERFUNCTION – callback that receives header data</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
size_t header_callback(char *buffer,
                       size_t size,
                       size_t nitems,
                       void *userdata);
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_HEADERFUNCTION,
                          header_callback);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to your callback function, which should match the prototype shown above.</p>
<p>This callback function gets invoked by libcurl as soon as it has received header data. The header callback is called once for each header and only complete header lines are passed on to the callback. Parsing headers is easy to do using this callback. <i>buffer</i> points to the delivered data, and the size of that data is <i>nitems</i>; <i>size</i> is always 1. The provided header line is not null-terminated. Do not modify the passed in buffer.</p>
<p>The pointer named <i>userdata</i> is the one you set with the <i><a href="/docs/linux/man/3-curlopt_headerdata/">CURLOPT_HEADERDATA</a>(3)</i> option.</p>
<p>Your callback should return the number of bytes actually taken care of. If that amount differs from the amount passed to your callback function, it signals an error condition to the library. This causes the transfer to get aborted and the libcurl function used returns <i>CURLE_WRITE_ERROR</i>.</p>
<p>You can also abort the transfer by returning CURL_WRITEFUNC_ERROR. (7.87.0)</p>
<p>A complete HTTP header that is passed to this function can be up to <i>CURL_MAX_HTTP_HEADER</i> (100K) bytes and includes the final line terminator.</p>
<p>If this option is not set, or if it is set to NULL, but <i><a href="/docs/linux/man/3-curlopt_headerdata/">CURLOPT_HEADERDATA</a>(3)</i> is set to anything but NULL, the function used to accept response data is used instead. That is the function specified with <i><a href="/docs/linux/man/3-curlopt_writefunction/">CURLOPT_WRITEFUNCTION</a>(3)</i>, or if it is not specified or NULL - the default, stream-writing function.</p>
<p>It is important to note that the callback is invoked for the headers of all responses received after initiating a request and not the final response. This includes all responses which occur during authentication negotiation. If you need to operate on only the headers from the final response, you need to collect headers in the callback yourself and use HTTP status lines, for example, to delimit response boundaries.</p>
<p>For an HTTP transfer, the status line and the blank line preceding the response body are both included as headers and passed to this function.</p>
<p>When a server sends a chunked encoded transfer, it may contain a trailer. That trailer is identical to an HTTP header and if such a trailer is received it is passed to the application using this callback as well. There are several ways to detect it being a trailer and not an ordinary header: 1) it comes after the response-body. 2) it comes after the final header line (CR LF) 3) a Trailer: header among the regular response-headers mention what header(s) to expect in the trailer.</p>
<p>For non-HTTP protocols like FTP, POP3, IMAP and SMTP this function gets called with the server responses to the commands that libcurl sends.</p>
<p>A more convenient way to get HTTP headers might be to use <i>curl_easy_header(3)</i>.</p> <h2>LIMITATIONS</h2>
<p>libcurl does not unfold HTTP &quot;folded headers&quot; (deprecated since RFC 7230). A folded header is a header that continues on a subsequent line and starts with a whitespace. Such folds are passed to the header callback as separate ones, although strictly they are continuations of the previous lines.</p> <h2>DEFAULT</h2>
<p>Nothing.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects ftp, http, imap, pop3 and smtp</p> <h2>EXAMPLE</h2>
<pre>static size_t header_callback(char *buffer, size_t size,
                              size_t nitems, void *userdata)
{
  /* received header is 'nitems' bytes in 'buffer' NOT NULL-TERMINATED */
  /* 'userdata' is set with CURLOPT_HEADERDATA */
  return nitems;
}
int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    curl_easy_setopt(curl, CURLOPT_HEADERFUNCTION, header_callback);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.7.2</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_headerdata/">CURLOPT_HEADERDATA</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_writefunction/">CURLOPT_WRITEFUNCTION</a></b>(3), <b>curl_easy_header</b>(3)</p>
