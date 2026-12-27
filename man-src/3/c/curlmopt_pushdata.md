---
title: "CURLMOPT_PUSHDATA(3)"
name: "curlmopt_pushdata"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlmopt_pushdata/"
description: "CURLMOPT_PUSHDATA – pointer to pass to push callback"
---

<p>CURLMOPT_PUSHDATA – pointer to pass to push callback</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLMcode curl_multi_setopt(CURLM *handle, CURLMOPT_PUSHDATA, void *pointer);</code></pre><h2>DESCRIPTION</h2>
<p>Set a <i>pointer</i> to pass as the last argument to the <i>CURLMOPT_PUSHFUNCTION(3)</i> callback. The pointer is not touched or used by libcurl itself, only passed on to the callback function.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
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
<p><b><a href="/docs/linux/man/3-curlmopt_pipelining/">CURLMOPT_PIPELINING</a></b>(3), <b>CURLMOPT_PUSHFUNCTION</b>(3), <b>CURLOPT_PIPEWAIT</b>(3), <b>RFC</b>7540</p>
