---

title: "curl_share_init(3)"
name: "curl_share_init"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_share_init/"
description: "curl_share_init – create a share object"
---

<p>curl_share_init – create a share object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLSH *curl_share_init();</code></pre><h2>DESCRIPTION</h2>
<p>This function returns a pointer to a <i>CURLSH</i> handle to be used as input to all the other share-functions, sometimes referred to as a share handle in some places in the documentation. This init call MUST have a corresponding call to <i><a href="/docs/linux/man/3-curl_share_cleanup/">curl_share_cleanup</a>(3)</i> when all operations using the share are complete.</p>
<p>This <i>share handle</i> is what you pass to curl using the <i><a href="/docs/linux/man/3-curlopt_share/">CURLOPT_SHARE</a>(3)</i> option with <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i>, to make that specific curl handle use the data in this share.</p> <h2>PROTOCOLS</h2>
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
<p>If this function returns NULL, something went wrong (out of memory, etc.) and therefore the share object was not created.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_share_cleanup/">curl_share_cleanup</a></b>(3), <b><a href="/docs/linux/man/3-curl_share_setopt/">curl_share_setopt</a></b>(3)</p>
