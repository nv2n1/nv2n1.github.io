---
title: "CURLOPT_HSTSWRITEFUNCTION(3)"
name: "curlopt_hstswritefunction"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_hstswritefunction/"
description: "CURLOPT_HSTSWRITEFUNCTION – write callback for HSTS hosts"
---

<p>CURLOPT_HSTSWRITEFUNCTION – write callback for HSTS hosts</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
struct curl_hstsentry {
  char *name;
  size_t namelen;
  unsigned int includeSubDomains:1;
  char expire[18]; /* YYYYMMDD HH:MM:SS [null-terminated] */
};
struct curl_index {
  size_t index; /* the provided entry's "index" or count */
  size_t total; /* total number of entries to save */
};
CURLSTScode hstswrite(CURL *easy, struct curl_hstsentry *sts,
                      struct curl_index *count, void *clientp);
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_HSTSWRITEFUNCTION, hstswrite);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to your callback function, as the prototype shows above.</p>
<p>This callback function gets called by libcurl repeatedly to allow the application to store the in-memory HSTS cache when libcurl is about to discard it.</p>
<p>Set the <i>clientp</i> argument with the <i>CURLOPT_HSTSWRITEDATA(3)</i> option or it is NULL. When the callback is invoked, the <i>sts</i> pointer points to a populated struct: Read the hostname to 'name' (it is <i>namelen</i> bytes long and null terminated. The <i>includeSubDomains</i> field is non-zero if the entry matches subdomains. The <i>expire</i> string is a date stamp null-terminated string using the syntax YYYYMMDD HH:MM:SS.</p>
<p>The callback should return <i>CURLSTS_OK</i> if it succeeded and is prepared to be called again (for another host) or <i>CURLSTS_DONE</i> if there is nothing more to do. It can also return <i>CURLSTS_FAIL</i> to signal error.</p>
<p>This option does not enable HSTS, you need to use <i>CURLOPT_HSTS_CTRL(3)</i> to do that.</p> <h2>DEFAULT</h2>
<p>NULL - no callback.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>struct priv {
  void *custom;
};
static CURLSTScode hswr_cb(CURL *easy, struct curl_hstsentry *sts,
                           struct curl_index *count, void *clientp)
{
  /* save the passed in HSTS data somewhere */
  return CURLSTS_OK;
}
int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    struct priv my_stuff;
    CURLcode result;
    /* set HSTS read callback */
    curl_easy_setopt(curl, CURLOPT_HSTSWRITEFUNCTION, hswr_cb);
    /* pass in suitable argument to the callback */
    curl_easy_setopt(curl, CURLOPT_HSTSWRITEDATA, &amp;my_stuff);
    result = curl_easy_perform(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.74.0</p> <h2>RETURN VALUE</h2>
<p>This returns CURLE_OK.</p> <h2>SEE ALSO</h2>
<p><b>CURLOPT_HSTS</b>(3), <b>CURLOPT_HSTSWRITEDATA</b>(3), <b>CURLOPT_HSTSWRITEFUNCTION</b>(3), <b>CURLOPT_HSTS_CTRL</b>(3)</p>
