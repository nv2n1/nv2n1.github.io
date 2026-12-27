---
title: "CURLOPT_TRAILERFUNCTION(3)"
name: "curlopt_trailerfunction"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_trailerfunction/"
description: "CURLOPT_TRAILERFUNCTION – callback for sending trailing headers"
---

<p>CURLOPT_TRAILERFUNCTION – callback for sending trailing headers</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl.h&gt;
int curl_trailer_callback(struct curl_slist ** list, void *userdata);
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_TRAILERFUNCTION,
                          curl_trailer_callback *func);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a callback function.</p>
<p>This callback function is called once right before sending the final CR LF in an HTTP chunked transfer to fill a list of trailing headers to be sent before finishing the HTTP transfer.</p>
<p>You can set the userdata argument with the <i>CURLOPT_TRAILERDATA(3)</i> option.</p>
<p>The trailing headers included in the linked list must not be CRLF-terminated, because libcurl adds the appropriate line termination characters after each header item.</p>
<p>If you use <i><a href="/docs/linux/man/3-curl_slist_append/">curl_slist_append</a>(3)</i> to add trailing headers to the <i>curl_slist</i> then libcurl duplicates the strings, and frees the <i>curl_slist</i> once the trailers have been sent.</p>
<p>If one of the trailing header fields is not formatted correctly it is ignored and an info message is emitted.</p>
<p>The return value can either be <b>CURL_TRAILERFUNC_OK</b> or <b>CURL_TRAILERFUNC_ABORT</b> which would respectively instruct libcurl to either continue with sending the trailers or to abort the request.</p>
<p>If you set this option to NULL, then the transfer proceeds as usual without any interruptions.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>extern size_t read_cb(char *ptr, size_t size,
                      size_t nmemb, void *userdata);
static int trailer_cb(struct curl_slist **tr, void *data)
{
  /* libcurl frees the list */
  *tr = curl_slist_append(*tr, &quot;My-super-awesome-trailer: trailer-stuff&quot;);
  return CURL_TRAILERFUNC_OK;
}
int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    /* Set the URL of the request */
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    /* Now set it as a put */
    curl_easy_setopt(curl, CURLOPT_UPLOAD, 1L);
    /* Assuming we have a function that returns the data to be pushed
       Let that function be read_cb */
    curl_easy_setopt(curl, CURLOPT_READFUNCTION, read_cb);
    struct curl_slist *headers = NULL;
    headers = curl_slist_append(headers, &quot;Trailer: My-super-awesome-trailer&quot;);
    result = curl_easy_setopt(curl, CURLOPT_HTTPHEADER, headers);
    /* Set the trailers filling callback */
    curl_easy_setopt(curl, CURLOPT_TRAILERFUNCTION, trailer_cb);
    /* Perform the transfer */
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
    curl_slist_free_all(headers);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.64.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLOPT_TRAILERDATA</b>(3), <b><a href="/docs/linux/man/3-curlopt_writefunction/">CURLOPT_WRITEFUNCTION</a></b>(3)</p>
