---
title: "CURLOPT_HSTSREADFUNCTION(3)"
name: "curlopt_hstsreadfunction"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_hstsreadfunction/"
description: "CURLOPT_HSTSREADFUNCTION – read callback for HSTS hosts"
---

<p>CURLOPT_HSTSREADFUNCTION – read callback for HSTS hosts</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
struct curl_hstsentry {
  char *name;
  size_t namelen;
  unsigned int includeSubDomains:1;
  char expire[18]; /* YYYYMMDD HH:MM:SS [null-terminated] */
};
CURLSTScode hstsread(CURL *easy, struct curl_hstsentry *sts, void *clientp);
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_HSTSREADFUNCTION, hstsread);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to your callback function, as the prototype shows above.</p>
<p>This callback function gets called by libcurl repeatedly when it populates the in-memory HSTS cache.</p>
<p>Set the <i>clientp</i> argument with the <i>CURLOPT_HSTSREADDATA(3)</i> option or it is NULL.</p>
<p>When this callback is invoked, the <i>sts</i> pointer points to a populated struct: Copy the hostname to <i>name</i> (no longer than <i>namelen</i> bytes). Make it null-terminated. Set <i>includeSubDomains</i> to TRUE or FALSE. Set <i>expire</i> to a date stamp or a zero length string for <i>forever</i> (wrong date stamp format might cause the name to not get accepted)</p>
<p>The callback should return <i>CURLSTS_OK</i> if it returns a name and is prepared to be called again (for another host) or <i>CURLSTS_DONE</i> if it has no entry to return. It can also return <i>CURLSTS_FAIL</i> to signal error. Returning <i>CURLSTS_FAIL</i> stops the transfer from being performed and make <i>CURLE_ABORTED_BY_CALLBACK</i> get returned.</p>
<p>This option does not enable HSTS, you need to use <i>CURLOPT_HSTS_CTRL(3)</i> to do that.</p>
<p>The hostname provided to libcurl <i>should not</i> have a trailing dot nor leading dot.</p> <h2>DEFAULT</h2>
<p>NULL - no callback.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>struct priv {
  void *custom;
};
static CURLSTScode hsts_cb(CURL *easy, struct curl_hstsentry *sts,
                           void *clientp)
{
  /* populate the struct as documented */
  return CURLSTS_OK;
}
int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    struct priv my_stuff;
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    /* set HSTS read callback */
    curl_easy_setopt(curl, CURLOPT_HSTSREADFUNCTION, hsts_cb);
    /* pass in suitable argument to the callback */
    curl_easy_setopt(curl, CURLOPT_HSTSREADDATA, &amp;my_stuff);
    result = curl_easy_perform(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.74.0</p> <h2>RETURN VALUE</h2>
<p>This returns CURLE_OK.</p> <h2>SEE ALSO</h2>
<p><b>CURLOPT_HSTS</b>(3), <b>CURLOPT_HSTSREADDATA</b>(3), <b>CURLOPT_HSTSWRITEFUNCTION</b>(3), <b>CURLOPT_HSTS_CTRL</b>(3)</p>
