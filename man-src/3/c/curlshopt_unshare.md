---
title: "CURLSHOPT_UNSHARE(3)"
name: "curlshopt_unshare"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlshopt_unshare/"
description: "CURLSHOPT_UNSHARE – remove data to share"
---

<p>CURLSHOPT_UNSHARE – remove data to share</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLSHcode curl_share_setopt(CURLSH *share, CURLSHOPT_UNSHARE, int type);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>type</i> parameter specifies what specific data that should no longer be shared and kept in the share object that was created with <i><a href="/docs/linux/man/3-curl_share_init/">curl_share_init</a>(3)</i>. In other words, stop sharing that data in this shared object. The given <i>type</i> must be one of the values described below. You can set <i>CURLSHOPT_UNSHARE(3)</i> multiple times with different data arguments to remove multiple types from the shared object. Add data to share again with <i>CURLSHOPT_SHARE(3)</i>.</p>
<dl> 
<dt>CURL_LOCK_DATA_COOKIE</dt> 
<dd>Cookie data is no longer shared across the easy handles using this shared object.</dd> 
<dt>CURL_LOCK_DATA_DNS</dt> 
<dd>Cached DNS hosts are no longer shared across the easy handles using this shared object.</dd> 
<dt>CURL_LOCK_DATA_SSL_SESSION</dt> 
<dd>SSL session IDs are no longer shared across the easy handles using this shared object.</dd> 
<dt>CURL_LOCK_DATA_CONNECT</dt> 
<dd>The connection cache is no longer shared.</dd> 
<dt>CURL_LOCK_DATA_PSL</dt> 
<dd>The Public Suffix List is no longer shared.</dd>
</dl> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURLSHcode sh;
  CURLSH *share = curl_share_init();
  sh = curl_share_setopt(share, CURLSHOPT_UNSHARE, CURL_LOCK_DATA_COOKIE);
  if(sh)
    printf(&quot;Error: %s\n&quot;, curl_share_strerror(sh));
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.10.3</p> <h2>RETURN VALUE</h2>
<p>CURLSHE_OK (zero) means that the option was set properly, non-zero means an error occurred. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i> for the full list with descriptions.</p> <h2>SEE ALSO</h2>
<p><b>CURLSHOPT_SHARE</b>(3), <b><a href="/docs/linux/man/3-curl_share_cleanup/">curl_share_cleanup</a></b>(3), <b><a href="/docs/linux/man/3-curl_share_init/">curl_share_init</a></b>(3), <b><a href="/docs/linux/man/3-curl_share_setopt/">curl_share_setopt</a></b>(3)</p>
