---
title: "CURLSHOPT_LOCKFUNC(3)"
name: "curlshopt_lockfunc"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlshopt_lockfunc/"
description: "CURLSHOPT_LOCKFUNC – mutex lock callback"
---

<p>CURLSHOPT_LOCKFUNC – mutex lock callback</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
void lockcb(CURL *handle, curl_lock_data data, curl_lock_access access,
            void *clientp);
CURLSHcode curl_share_setopt(CURLSH *share, CURLSHOPT_LOCKFUNC, lockcb);</code></pre><h2>DESCRIPTION</h2>
<p>Set a mutex lock callback for the share object, to allow it to get used by multiple threads concurrently. There is a corresponding <i>CURLSHOPT_UNLOCKFUNC(3)</i> callback called when the mutex is again released.</p>
<p>The <i>lockcb</i> argument must be a pointer to a function matching the prototype shown above. The arguments to the callback are:</p>
<p><i>handle</i> is the currently active easy handle in use when the share object is intended to get used.</p>
<p>The <i>data</i> argument tells what kind of data libcurl wants to lock. Make sure that the callback uses a different lock for each kind of data.</p>
<p><i>access</i> defines what access type libcurl wants, shared or single.</p>
<p><i>clientp</i> is the private pointer you set with <i>CURLSHOPT_USERDATA(3)</i>. This pointer is not used by libcurl itself.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>extern void mutex_lock(CURL *handle, curl_lock_data data,
                       curl_lock_access access, void *clientp);
int main(void)
{
  CURLSHcode sh;
  CURLSH *share = curl_share_init();
  sh = curl_share_setopt(share, CURLSHOPT_LOCKFUNC, mutex_lock);
  if(sh)
    printf(&quot;Error: %s\n&quot;, curl_share_strerror(sh));
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.10.3</p> <h2>RETURN VALUE</h2>
<p>CURLSHE_OK (zero) means that the option was set properly, non-zero means an error occurred. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i> for the full list with descriptions.</p> <h2>SEE ALSO</h2>
<p><b>CURLSHOPT_UNLOCKFUNC</b>(3), <b><a href="/docs/linux/man/3-curl_share_cleanup/">curl_share_cleanup</a></b>(3), <b><a href="/docs/linux/man/3-curl_share_init/">curl_share_init</a></b>(3), <b><a href="/docs/linux/man/3-curl_share_setopt/">curl_share_setopt</a></b>(3)</p>
