---
title: "curl_pushheader_bynum(3)"
name: "curl_pushheader_bynum"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_pushheader_bynum/"
description: "curl_pushheader_bynum – get a push header by index"
---

<p>curl_pushheader_bynum – get a push header by index</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
char *curl_pushheader_bynum(struct curl_pushheaders *h, size_t num);</code></pre><h2>DESCRIPTION</h2>
<p>This is a function that is only functional within a <i>CURLMOPT_PUSHFUNCTION(3)</i> callback. It makes no sense to try to use it elsewhere and it has no function then.</p>
<p>It returns the value for the header field at the given index <b>num</b>, for the incoming server push request or NULL. The data pointed to is freed by libcurl when this callback returns. The returned pointer points to a &quot;name:value&quot; string that gets freed when this callback returns; although not constrained by its type, this string may not be altered.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>/* output all the incoming push request headers */
static int push_cb(CURL *parent,
                   CURL *easy,
                   size_t num_headers,
                   struct curl_pushheaders *headers,
                   void *clientp)
{
  int i = 0;
  char *field;
  do {
    field = curl_pushheader_bynum(headers, i);
    if(field)
      fprintf(stderr, &quot;Push header: %s\n&quot;, field);
    i++;
  } while(field);
  return CURL_PUSH_OK; /* permission granted */
}
int main(void)
{
  CURLM *multi = curl_multi_init();
  curl_multi_setopt(multi, CURLMOPT_PUSHFUNCTION, push_cb);
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.44.0</p> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the header field content or NULL.</p> <h2>SEE ALSO</h2>
<p><b>CURLMOPT_PUSHFUNCTION</b>(3), <b>curl_pushheader_byname</b>(3)</p>
