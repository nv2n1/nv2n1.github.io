---
title: "CURLSHOPT_SHARE(3)"
name: "curlshopt_share"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlshopt_share/"
description: "CURLSHOPT_SHARE – add data to share"
---

<p>CURLSHOPT_SHARE – add data to share</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLSHcode curl_share_setopt(CURLSH *share, CURLSHOPT_SHARE, int type);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>type</i> parameter specifies what specific data that should be shared and kept in the share object that was created with <i><a href="/docs/linux/man/3-curl_share_init/">curl_share_init</a>(3)</i>. The given <i>type</i> must be one of the values described below. You can set <i>CURLSHOPT_SHARE(3)</i> multiple times with different data arguments to have the share object share multiple types of data. Unset a type again by setting <i>CURLSHOPT_UNSHARE(3)</i>.</p>
<p>If any of the data is to be shared in multiple threads then mutex callbacks must be set as well. See <i>CURLSHOPT_LOCKFUNC(3)</i> and <i>CURLSHOPT_UNLOCKFUNC(3)</i>.</p>
<dl> 
<dt>CURL_LOCK_DATA_COOKIE</dt> 
<dd>Cookie data is shared across the easy handles using this shared object. Note that this does not activate an easy handle's cookie handling. You can do that separately by using <i><a href="/docs/linux/man/3-curlopt_cookiefile/">CURLOPT_COOKIEFILE</a>(3)</i> for example. <p>It is not supported to share cookies between multiple concurrent threads.</p> </dd> 
<dt>CURL_LOCK_DATA_DNS</dt> 
<dd>Cached DNS hosts are shared across the easy handles using this shared object. Note that when you use the multi interface, all easy handles added to the same multi handle share the DNS cache by default without using this option.</dd> 
<dt>CURL_LOCK_DATA_SSL_SESSION</dt> 
<dd>SSL sessions are shared across the easy handles using this shared object. This reduces the time spent in the SSL handshake when reconnecting to the same server. <p>Note that when you use the multi interface, all easy handles added to the same multi handle share the SSL session cache by default without using this option.</p> </dd> 
<dt>CURL_LOCK_DATA_CONNECT</dt> 
<dd>Put the connection cache in the share object and make all easy handles using this share object share the connection cache. <p>It is not supported to share connections between multiple concurrent threads.</p> <p>Connections that are used for HTTP/2 or HTTP/3 multiplexing only get additional transfers added to them if the existing connection is held by the same multi or easy handle. libcurl does not support doing multiplexed streams in different threads using a shared connection.</p> <p>Note that when you use the multi interface, all easy handles added to the same multi handle share the connection cache by default without using this option.</p> </dd> 
<dt>CURL_LOCK_DATA_PSL</dt> 
<dd>The Public Suffix List stored in the share object is made available to all easy handle bound to the later. Since the Public Suffix List is periodically refreshed, this avoids updates in too many different contexts. <p>Added in 7.61.0.</p> <p>Note that when you use the multi interface, all easy handles added to the same multi handle share the PSL cache by default without using this option.</p> </dd> 
<dt>CURL_LOCK_DATA_HSTS</dt> 
<dd>The in-memory HSTS cache. <p>It is not supported to share the HSTS between multiple concurrent threads.</p> <p>Added in 7.88.0</p> </dd>
</dl> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURLSHcode sh;
  CURLSH *share = curl_share_init();
  sh = curl_share_setopt(share, CURLSHOPT_SHARE, CURL_LOCK_DATA_COOKIE);
  if(sh)
    printf(&quot;Error: %s\n&quot;, curl_share_strerror(sh));
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.10.3</p> <h2>RETURN VALUE</h2>
<p>CURLSHE_OK (zero) means that the option was set properly, non-zero means an error occurred. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i> for the full list with descriptions.</p> <h2>SEE ALSO</h2>
<p><b>CURLSHOPT_UNSHARE</b>(3), <b><a href="/docs/linux/man/3-curl_share_cleanup/">curl_share_cleanup</a></b>(3), <b><a href="/docs/linux/man/3-curl_share_init/">curl_share_init</a></b>(3), <b><a href="/docs/linux/man/3-curl_share_setopt/">curl_share_setopt</a></b>(3)</p>
