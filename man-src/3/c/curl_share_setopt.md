---

title: "curl_share_setopt(3)"
name: "curl_share_setopt"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_share_setopt/"
description: "curl_share_setopt – set options for a shared object"
---

<p>curl_share_setopt – set options for a shared object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLSHcode curl_share_setopt(CURLSH *share, CURLSHoption option, parameter);</code></pre><h2>DESCRIPTION</h2>
<p>Set the <i>option</i> to <i>parameter</i> for the given <i>share</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt>CURLSHOPT_LOCKFUNC</dt> 
<dd>See <i>CURLSHOPT_LOCKFUNC(3)</i>.</dd> 
<dt>CURLSHOPT_UNLOCKFUNC</dt> 
<dd>See <i>CURLSHOPT_UNLOCKFUNC(3)</i>.</dd> 
<dt>CURLSHOPT_SHARE</dt> 
<dd>See <i>CURLSHOPT_SHARE(3)</i>.</dd> 
<dt>CURLSHOPT_UNSHARE</dt> 
<dd>See <i>CURLSHOPT_UNSHARE(3)</i>.</dd> 
<dt>CURLSHOPT_USERDATA</dt> 
<dd>See <i>CURLSHOPT_USERDATA(3)</i>.</dd>
</dl> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURLSHcode sh;
  CURLSH *share = curl_share_init();
  sh = curl_share_setopt(share, CURLSHOPT_SHARE, CURL_LOCK_DATA_CONNECT);
  if(sh)
    printf(&quot;Error: %s\n&quot;, curl_share_strerror(sh));
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.10</p> <h2>RETURN VALUE</h2>
<p>CURLSHE_OK (zero) means that the option was set properly, non-zero means an error occurred as <i>&lt;curl/curl.h&gt;</i> defines. See the <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i> man page for the full list with descriptions.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_share_cleanup/">curl_share_cleanup</a></b>(3), <b><a href="/docs/linux/man/3-curl_share_init/">curl_share_init</a></b>(3)</p>
