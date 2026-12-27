---
title: "curl_pushheader_byname(3)"
name: "curl_pushheader_byname"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_pushheader_byname/"
description: "curl_pushheader_byname – get a push header by name"
---

<p>curl_pushheader_byname – get a push header by name</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
char *curl_pushheader_byname(struct curl_pushheaders *h, const char *name);</code></pre><h2>DESCRIPTION</h2>
<p>This is a function that is only functional within a <i>CURLMOPT_PUSHFUNCTION(3)</i> callback. It makes no sense to try to use it elsewhere and it has no function then.</p>
<p>It returns the value for the given header field name (or NULL) for the incoming server push request. This is a shortcut so that the application does not have to loop through all headers to find the one it is interested in. The data this function points to is freed when this callback returns and, although not constrained by its type, may not be altered. If more than one header field use the same name, this returns only the first one.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>#include &lt;string.h&gt; /* for strncmp */
static int push_cb(CURL *parent,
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
  curl_multi_setopt(multi, CURLMOPT_PUSHFUNCTION, push_cb);
  curl_multi_setopt(multi, CURLMOPT_PUSHDATA, &amp;counter);
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.44.0</p> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the header field content or NULL.</p> <h2>SEE ALSO</h2>
<p><b>CURLMOPT_PUSHFUNCTION</b>(3), <b>curl_pushheader_bynum</b>(3)</p>
