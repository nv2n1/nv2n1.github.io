---
title: "curl_easy_nextheader(3)"
name: "curl_easy_nextheader"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_easy_nextheader/"
description: "curl_easy_nextheader – get the next HTTP header"
---

<p>curl_easy_nextheader – get the next HTTP header</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
struct curl_header *curl_easy_nextheader(CURL *easy,
                                         unsigned int origin,
                                         int request,
                                         struct curl_header *prev);</code></pre><h2>DESCRIPTION</h2>
<p>This function lets an application iterate over all previously received HTTP headers.</p>
<p>The <i>origin</i> argument is for specifying which headers to receive, as a single HTTP transfer might provide headers from several different places and they may then have different importance to the user and headers using the same name might be used. The <i>origin</i> is a bitmask for what header sources you want. See the <i>curl_easy_header(3)</i> man page for the origin descriptions.</p>
<p>The <i>request</i> argument tells libcurl from which request you want headers from. A single transfer might consist of a series of HTTP requests and this argument lets you specify which particular individual request you want the headers from. 0 being the first request and then the number increases for further redirects or when multi-state authentication is used. Passing in -1 is a shortcut to &quot;the last&quot; request in the series, independently of the actual amount of requests used.</p>
<p>It is suggested that you pass in the same <b>origin</b> and <b>request</b> when iterating over a range of headers as changing the value mid-loop might give you unexpected results.</p>
<p>If <i>prev</i> is NULL, this function returns a pointer to the first header stored within the given scope (origin + request).</p>
<p>If <i>prev</i> is a pointer to a previously returned header struct, <i>curl_easy_nextheader(3)</i> returns a pointer the next header stored within the given scope. This way, an application can iterate over all available headers.</p>
<p>The memory for the struct this points to, is owned and managed by libcurl and is associated with the easy handle. Applications must copy the data if they want it to survive subsequent API calls or the life-time of the easy handle.</p>
<p>The <i>prev</i> pointer is only valid until another transfer is done using the <i>easy</i> handle. Once a new transfer has started, a new <i>prev</i> must be retrieved by calling <i>curl_easy_nextheader(3)</i> again with NULL as the fourth argument.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  struct curl_header *prev = NULL;
  struct curl_header *h;
  CURL *curl = curl_easy_init();
  if(curl) {
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    curl_easy_perform(curl);
    /* extract the normal headers from the first request */
    while((h = curl_easy_nextheader(curl, CURLH_HEADER, 0, prev))) {
      printf(&quot;%s: %s\n&quot;, h-&gt;name, h-&gt;value);
      prev = h;
    }
    /* extract the normal headers + 1xx + trailers from the last request */
    unsigned int origin = CURLH_HEADER | CURLH_1XX | CURLH_TRAILER;
    while((h = curl_easy_nextheader(curl, origin, -1, prev))) {
      printf(&quot;%s: %s\n&quot;, h-&gt;name, h-&gt;value);
      prev = h;
    }
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.83.0</p> <h2>RETURN VALUE</h2>
<p>This function returns the next header, or NULL when there are no more (matching) headers or an error occurred.</p>
<p>If this function returns NULL when <i>prev</i> was set to NULL, then there are no headers available within the scope to return.</p> <h2>SEE ALSO</h2>
<p><b>curl_easy_header</b>(3), <b><a href="/docs/linux/man/3-curl_easy_perform/">curl_easy_perform</a></b>(3)</p>
