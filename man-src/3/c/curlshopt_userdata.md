---
title: "CURLSHOPT_USERDATA(3)"
name: "curlshopt_userdata"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlshopt_userdata/"
description: "CURLSHOPT_USERDATA – pointer passed to the lock and unlock mutex callbacks"
---

<p>CURLSHOPT_USERDATA – pointer passed to the lock and unlock mutex callbacks</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLSHcode curl_share_setopt(CURLSH *share, CURLSHOPT_USERDATA, void *clientp);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>clientp</i> parameter is held verbatim by libcurl and is passed on as the <i>clientp</i> argument to the callbacks set with <i>CURLSHOPT_LOCKFUNC(3)</i> and <i>CURLSHOPT_UNLOCKFUNC(3)</i>.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>struct secrets {
  void *custom;
};
int main(void)
{
  CURLSHcode sh;
  struct secrets private_stuff;
  CURLSH *share = curl_share_init();
  sh = curl_share_setopt(share, CURLSHOPT_USERDATA, &amp;private_stuff);
  if(sh)
    printf(&quot;Error: %s\n&quot;, curl_share_strerror(sh));
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.10.3</p> <h2>RETURN VALUE</h2>
<p>CURLSHE_OK (zero) means that the option was set properly, non-zero means an error occurred. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i> for the full list with descriptions.</p> <h2>SEE ALSO</h2>
<p><b>CURLSHOPT_LOCKFUNC</b>(3), <b><a href="/docs/linux/man/3-curl_share_cleanup/">curl_share_cleanup</a></b>(3), <b><a href="/docs/linux/man/3-curl_share_init/">curl_share_init</a></b>(3), <b><a href="/docs/linux/man/3-curl_share_setopt/">curl_share_setopt</a></b>(3)</p>
