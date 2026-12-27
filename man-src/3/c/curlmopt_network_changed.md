---
title: "CURLMOPT_NETWORK_CHANGED(3)"
name: "curlmopt_network_changed"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlmopt_network_changed/"
description: "CURLMOPT_NETWORK_CHANGED – signal network changed"
---

<p>CURLMOPT_NETWORK_CHANGED – signal network changed</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLMcode curl_multi_setopt(CURLM *handle, CURLMOPT_NETWORK_CHANGED,
                            long value);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long with a bitmask to tell libcurl how the multi handle should react. The following values in the mask are defined. All bits not mentioned are reserved for future extensions.</p>
<p>This option can be set at any time and repeatedly. Each call only affects the <i>currently</i> cached connections and DNS information. Any connection created or DNS information added afterwards is cached the usual way again. Phrasing it another way: the option is not persisted but setting it serves as a &quot;trigger&quot; to clear the caches.</p>
<p>The call affects only the connection and DNS cache of the multi handle itself and not the ones owned by SHARE handles.</p>
<dl> 
<dt>CURLMNWC_CLEAR_ALL</dt> 
<dd>Clear everything. (Added in 8.20.0)</dd> 
<dt>CURLMNWC_CLEAR_CONNS</dt> 
<dd>No longer reuse any existing connection in the multi handle's connection cache. This closes all connections that are not in use. Ongoing transfers continue on the connections they operate on.</dd> 
<dt>CURLMNWC_CLEAR_DNS</dt> 
<dd>Clear the multi handle's DNS cache. Ongoing transfers keep using their already resolved addresses, but future name resolutions are performed again.</dd>
</dl> <h2>DEFAULT</h2>
<p>0, which has no effect.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURLM *m = curl_multi_init();
  /* do transfers on the multi handle */
  /* do not reuse existing connections */
  curl_multi_setopt(m, CURLMOPT_NETWORK_CHANGED, CURLMNWC_CLEAR_CONNS);
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 8.16.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_multi_setopt/">curl_multi_setopt</a>(3)</i> returns a CURLMcode indicating success or error.</p>
<p>CURLM_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_forbid_reuse/">CURLOPT_FORBID_REUSE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_fresh_connect/">CURLOPT_FRESH_CONNECT</a></b>(3)</p>
