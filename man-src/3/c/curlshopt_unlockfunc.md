---
title: "CURLSHOPT_UNLOCKFUNC(3)"
name: "curlshopt_unlockfunc"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlshopt_unlockfunc/"
description: "CURLSHOPT_UNLOCKFUNC – mutex unlock callback"
---

<p>CURLSHOPT_UNLOCKFUNC – mutex unlock callback</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
void unlockcb(CURL *handle, curl_lock_data data, void *clientp);
CURLSHcode curl_share_setopt(CURLSH *share, CURLSHOPT_UNLOCKFUNC, unlockcb);</code></pre><h2>DESCRIPTION</h2>
<p>Set a mutex unlock callback for the share object. There is a corresponding <i>CURLSHOPT_LOCKFUNC(3)</i> callback called when the mutex is first locked.</p>
<p>The <i>unlockcb</i> argument must be a pointer to a function matching the prototype shown above. The arguments to the callback are:</p>
<p><i>handle</i> is the currently active easy handle in use when the share object is released.</p>
<p>The <i>data</i> argument tells what kind of data libcurl wants to unlock. Make sure that the callback uses a different lock for each kind of data.</p>
<p><i>clientp</i> is the private pointer you set with <i>CURLSHOPT_USERDATA(3)</i>. This pointer is not used by libcurl itself.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>extern void mutex_unlock(CURL *, curl_lock_data, void *);
int main(void)
{
  CURLSHcode sh;
  CURLSH *share = curl_share_init();
  sh = curl_share_setopt(share, CURLSHOPT_UNLOCKFUNC, mutex_unlock);
  if(sh)
    printf(&quot;Error: %s\n&quot;, curl_share_strerror(sh));
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.10.3</p> <h2>RETURN VALUE</h2>
<p>CURLSHE_OK (zero) means that the option was set properly, non-zero means an error occurred. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i> for the full list with descriptions.</p> <h2>SEE ALSO</h2>
<p><b>CURLSHOPT_LOCKFUNC</b>(3), <b><a href="/docs/linux/man/3-curl_share_cleanup/">curl_share_cleanup</a></b>(3), <b><a href="/docs/linux/man/3-curl_share_init/">curl_share_init</a></b>(3), <b><a href="/docs/linux/man/3-curl_share_setopt/">curl_share_setopt</a></b>(3)</p>
