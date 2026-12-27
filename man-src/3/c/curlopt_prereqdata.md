---
title: "CURLOPT_PREREQDATA(3)"
name: "curlopt_prereqdata"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_prereqdata/"
description: "CURLOPT_PREREQDATA – pointer passed to the pre-request callback"
---

<p>CURLOPT_PREREQDATA – pointer passed to the pre-request callback</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_PREREQDATA, void *pointer);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a <i>pointer</i> that is untouched by libcurl and passed as the first argument in the pre-request callback set with <i>CURLOPT_PREREQFUNCTION(3)</i>.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>struct priv {
  void *custom;
};
static int prereq_callback(void *clientp,
                           char *conn_primary_ip,
                           char *conn_local_ip,
                           int conn_primary_port,
                           int conn_local_port)
{
  printf(&quot;Connection made to %s:%d\n&quot;, conn_primary_ip, conn_primary_port);
  return CURL_PREREQFUNC_OK;
}
int main(void)
{
  struct priv prereq_data;
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_PREREQFUNCTION, prereq_callback);
    curl_easy_setopt(curl, CURLOPT_PREREQDATA, &amp;prereq_data);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.80.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_PRIMARY_IP</b>(3), <b>CURLINFO_PRIMARY_PORT</b>(3), <b>CURLOPT_PREREQFUNCTION</b>(3)</p>
