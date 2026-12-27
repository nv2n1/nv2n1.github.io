---
title: "curl_multi_get_offt(3)"
name: "curl_multi_get_offt"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_multi_get_offt/"
description: "curl_multi_get_offt – extract information from a multi handle"
---

<p>curl_multi_get_offt – extract information from a multi handle</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLMcode curl_multi_get_offt(CURLM *multi_handle,
                              CURLMinfo_offt info,
                              curl_off_t *pvalue);</code></pre><h2>DESCRIPTION</h2>
<p>Get the <i>info</i> kept in the <i>multi</i> handle. If the <i>info</i> is not applicable, this function returns CURLM_UNKNOWN_OPTION.</p> <h2>OPTIONS</h2>
<p>The following information can be extracted:</p>
<dl> 
<dt>CURLMINFO_XFERS_CURRENT</dt> 
<dd>See <i>CURLMINFO_XFERS_CURRENT(3)</i>.</dd> 
<dt>CURLMINFO_XFERS_RUNNING</dt> 
<dd>See <i>CURLMINFO_XFERS_RUNNING(3)</i>.</dd> 
<dt>CURLMINFO_XFERS_PENDING</dt> 
<dd>See <i>CURLMINFO_XFERS_PENDING(3)</i>.</dd> 
<dt>CURLMINFO_XFERS_DONE</dt> 
<dd>See <i>CURLMINFO_XFERS_DONE(3)</i>.</dd> 
<dt>CURLMINFO_XFERS_ADDED</dt> 
<dd>See <i>CURLMINFO_XFERS_ADDED(3)</i>.</dd>
</dl> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  /* init a multi stack */
  CURLM *multi = curl_multi_init();
  CURL *curl = curl_easy_init();
  curl_off_t n;
  if(curl) {
    /* add the transfer */
    curl_multi_add_handle(multi, curl);
    curl_multi_get_offt(multi, CURLMINFO_XFERS_ADDED, &amp;n);
    /* on successful add, n is 1 */
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 8.16.0</p> <h2>RETURN VALUE</h2>
<p>This function returns a CURLMcode indicating success or error.</p>
<p>CURLM_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_multi_add_handle/">curl_multi_add_handle</a></b>(3), <b><a href="/docs/linux/man/3-curl_multi_remove_handle/">curl_multi_remove_handle</a></b>(3)</p>
