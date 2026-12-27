---
title: "CURLMOPT_PUSHFUNCTION(3)"
name: "curlmopt_pushfunction"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlmopt_pushfunction/"
description: "CURLMOPT_PUSHFUNCTION – callback that approves or denies server pushes"
---

<p>CURLMOPT_PUSHFUNCTION – callback that approves or denies server pushes</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
int curl_push_callback(CURL *parent,
                       CURL *easy,
                       size_t num_headers,
                       struct curl_pushheaders *headers,
                       void *clientp);
CURLMcode curl_multi_setopt(CURLM *handle, CURLMOPT_PUSHFUNCTION,
                            curl_push_callback func);</code></pre><h2>DESCRIPTION</h2>
<p>This callback gets called when a new HTTP/2 stream is being pushed by the server (using the PUSH_PROMISE frame). If no push callback is set, all offered pushes are denied automatically.</p> <h2>CALLBACK DESCRIPTION</h2>
<p>The callback gets its arguments like this:</p>
<p><i>parent</i> is the handle of the stream on which this push arrives. The new handle has been duplicated from the parent, meaning that it has gotten all its options inherited. It is then up to the application to alter any options if desired.</p>
<p><i>easy</i> is a newly created handle that represents this upcoming transfer.</p>
<p><i>num_headers</i> is the number of name+value pairs that was received and can be accessed</p>
<p><i>headers</i> is a handle used to access push headers using the accessor functions described below. This only accesses and provides the PUSH_PROMISE headers, the normal response headers are provided in the header callback as usual.</p>
<p><i>clientp</i> is the pointer set with <i>CURLMOPT_PUSHDATA(3)</i></p>
<p>If the callback returns CURL_PUSH_OK, the new easy handle is added to the multi handle, the callback must not do that by itself.</p>
<p>The callback can access PUSH_PROMISE headers with two accessor functions. These functions can only be used from within this callback and they can only access the PUSH_PROMISE headers: <i>curl_pushheader_byname(3)</i> and <i>curl_pushheader_bynum(3)</i>. The normal response headers are passed to the header callback for pushed streams like for normal streams.</p>
<p>The header fields can also be accessed with <i>curl_easy_header(3)</i>, introduced in later libcurl versions.</p> <h2>CALLBACK RETURN VALUE</h2>
<dl> 
<dt>CURL_PUSH_OK (0)</dt> 
<dd>The application has accepted the stream and it can now start receiving data, the ownership of the curl handle has been taken over by the application.</dd> 
<dt>CURL_PUSH_DENY (1)</dt> 
<dd>The callback denies the stream and no data reaches the application, the easy handle is destroyed by libcurl.</dd> 
<dt>CURL_PUSH_ERROROUT (2)</dt> 
<dd>Returning this code rejects the pushed stream and returns an error back on the parent stream making it get closed with an error. (Added in 7.72.0)</dd>
</dl>
<dl> 
<dt>*</dt> 
<dd>All other return codes are reserved for future use.</dd>
</dl> <h2>DEFAULT</h2>
<p>NULL, no callback</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>#include &lt;string.h&gt;
/* only allow pushes for filenames starting with &quot;push-&quot; */
int push_callback(CURL *parent,
                  CURL *easy,
                  size_t num_headers,
                  struct curl_pushheaders *headers,
                  void *clientp)
{
  char *headp;
  int *transfers = (int *)clientp;
  FILE *out;
  headp = curl_pushheader_byname(headers, &quot;:path&quot;);
  if(headp &amp;&amp; !strncmp(headp, &quot;/push-&quot;, 6)) {
    fprintf(stderr, &quot;The PATH is %s\n&quot;, headp);
    /* save the push here */
    out = fopen(&quot;pushed-stream&quot;, &quot;wb&quot;);
    /* write to this file */
    curl_easy_setopt(easy, CURLOPT_WRITEDATA, out);
    (*transfers)++; /* one more */
    return CURL_PUSH_OK;
  }
  return CURL_PUSH_DENY;
}
int main(void)
{
  int counter;
  CURLM *multi = curl_multi_init();
  curl_multi_setopt(multi, CURLMOPT_PUSHFUNCTION, push_callback);
  curl_multi_setopt(multi, CURLMOPT_PUSHDATA, &amp;counter);
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.44.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_multi_setopt/">curl_multi_setopt</a>(3)</i> returns a CURLMcode indicating success or error.</p>
<p>CURLM_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlmopt_pipelining/">CURLMOPT_PIPELINING</a></b>(3), <b>CURLMOPT_PUSHDATA</b>(3), <b>CURLOPT_PIPEWAIT</b>(3), <b>RFC</b>7540</p>
