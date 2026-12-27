---
title: "curl_easy_header(3)"
name: "curl_easy_header"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_easy_header/"
description: "curl_easy_header – get an HTTP header"
---

<p>curl_easy_header – get an HTTP header</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLHcode curl_easy_header(CURL *easy,
                           const char *name,
                           size_t nameindex,
                           unsigned int origin,
                           int request,
                           struct curl_header **hout);</code></pre><h2>DESCRIPTION</h2>
<p><i>curl_easy_header(3)</i> returns a pointer to a &quot;curl_header&quot; struct in <b>hout</b> with data for the HTTP response header <i>name</i>. The case insensitive null-terminated header name should be specified without colon.</p>
<p><i>nameindex</i> 0 means asking for the first instance of the header. If the returned header struct has <b>amount</b> set larger than 1, it means there are more instances of the same header name available to get. Asking for a too big index makes <b>CURLHE_BADINDEX</b> get returned.</p>
<p>The <i>origin</i> argument is for specifying which headers to receive, as a single HTTP transfer might provide headers from several different places and they may then have different importance to the user and headers using the same name might be used. The <i>origin</i> is a bitmask for what header sources you want. See the descriptions below.</p>
<p>The <i>request</i> argument tells libcurl from which request you want headers from. A single transfer might consist of a series of HTTP requests and this argument lets you specify which particular individual request you want the headers from. 0 being the first request and then the number increases for further redirects or when multi-state authentication is used. Passing in -1 is a shortcut to &quot;the last&quot; request in the series, independently of the actual amount of requests used.</p>
<p>libcurl stores and provides the actually used &quot;correct&quot; headers. If for example two headers with the same name arrive and the latter overrides the former, then only the latter is provided. If the first header survives the second, then only the first one is provided. An application using this API does not have to bother about multiple headers used wrongly.</p>
<p>The memory for the returned struct is associated with the easy handle and subsequent calls to <i>curl_easy_header(3)</i> clobber the struct used in the previous calls for the same easy handle. The application needs to copy the data if it wants to keep it around. The memory used for the struct gets freed with calling <i><a href="/docs/linux/man/3-curl_easy_cleanup/">curl_easy_cleanup</a>(3)</i> of the easy handle.</p>
<p>The first line in an HTTP response is called the status line. It is not considered a header by this function. Headers are the &quot;name: value&quot; lines following the status.</p>
<p>This function can be used before (all) headers have been received and is fine to call from within libcurl callbacks. It returns the state of the headers at the time it is called.</p> <h2>The header struct</h2>
<pre>struct curl_header {
  char *name;
  char *value;
  size_t amount;
  size_t index;
  unsigned int origin;
  void *anchor;
};</pre>
<p>The data <b>name</b> field points to, is the same as the requested name, but might have a different case.</p>
<p>The data <b>value</b> field points to, comes exactly as delivered over the network but with leading and trailing whitespace and newlines stripped off. The <i>value</i> data is null-terminated. For legacy HTTP/1 &quot;folded headers&quot;, this API provides the full single value in an unfolded manner with a single whitespace between the lines.</p>
<p><b>amount</b> is how many headers using this name that exist, within the origin and request scope asked for.</p>
<p><b>index</b> is the zero based entry number of this particular header, which in case this header was used more than once in the requested scope can be larger than 0 but is always less than <b>amount</b>.</p>
<p>The <b>origin</b> field in the &quot;curl_header&quot; struct has one of the origin bits set, indicating where from the header originates. At the time of this writing, there are 5 bits with defined use. The undocumented 27 remaining bits are reserved for future use and must not be assumed to have any particular value.</p>
<p><b>anchor</b> is a private handle used by libcurl internals. Do not modify.</p> <h2>ORIGINS</h2>
<dl> 
<dt>CURLH_HEADER</dt> 
<dd>The header arrived as a header from the server.</dd> 
<dt>CURLH_TRAILER</dt> 
<dd>The header arrived as a trailer. A header that arrives after the body.</dd> 
<dt>CURLH_CONNECT</dt> 
<dd>The header arrived in a CONNECT response. A CONNECT request is being done to setup a transfer &quot;through&quot; an HTTP(S) proxy.</dd> 
<dt>CURLH_1XX</dt> 
<dd>The header arrived in an HTTP 1xx response. A 1xx response is an &quot;intermediate&quot; response that might happen before the &quot;real&quot; response.</dd> 
<dt>CURLH_PSEUDO</dt> 
<dd>The header is an HTTP/2 or HTTP/3 pseudo header</dd>
</dl> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  struct curl_header *type;
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLHcode h;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    curl_easy_perform(curl);
    h = curl_easy_header(curl, &quot;Content-Type&quot;, 0, CURLH_HEADER, -1, &amp;type);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.83.0</p> <h2>RETURN VALUE</h2>
<p>This function returns a CURLHcode indicating success or error. CURLHE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_CONTENT_TYPE</b>(3), <b><a href="/docs/linux/man/3-curlopt_headerfunction/">CURLOPT_HEADERFUNCTION</a></b>(3), <b>curl_easy_nextheader</b>(3), <b><a href="/docs/linux/man/3-curl_easy_perform/">curl_easy_perform</a></b>(3), <b><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a></b>(3)</p>
