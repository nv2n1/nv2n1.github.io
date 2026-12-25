---
title: "curlmopt_pipelining_server_bl(3)"
name: "curlmopt_pipelining_server_bl"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlmopt_pipelining_server_bl/"
description: "curlmopt_pipelining_server_bl – pipelining server block list"
---

<p>CURLMOPT_PIPELINING_SERVER_BL – pipelining server block list</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLMcode curl_multi_setopt(CURLM *handle, CURLMOPT_PIPELINING_SERVER_BL,
                            char **servers);</code></pre><h2>DESCRIPTION</h2>
<p>No function since pipelining was removed in 7.62.0.</p>
<p>Pass a <b>servers</b> array of char *, ending with a NULL entry. This is a list of server types prefixes (in the Server: HTTP header) that are blocked from pipelining, i.e server types that are known to not support HTTP pipelining. The array is copied by libcurl.</p>
<p>Note that the comparison matches if the Server: header begins with the string in the block list, i.e &quot;Server: Ninja 1.2.3&quot; and &quot;Server: Ninja 1.4.0&quot; can both be blocked by having &quot;Ninja&quot; in the list.</p>
<p>Pass a NULL pointer to clear the block list.</p> <h2>DEFAULT</h2>
<p>NULL, which means that there is no block list.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>static char *server_block_list[] =
{
  &quot;Microsoft-IIS/6.0&quot;,
  &quot;nginx/0.8.54&quot;,
  NULL
};
int main(void)
{
  CURLM *m = curl_multi_init();
  curl_multi_setopt(m, CURLMOPT_PIPELINING_SERVER_BL, server_block_list);
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.30.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_multi_setopt/">curl_multi_setopt</a>(3)</i> returns a CURLMcode indicating success or error.</p>
<p>CURLM_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlmopt_pipelining/">CURLMOPT_PIPELINING</a></b>(3), <b><a href="/docs/linux/man/3-curlmopt_pipelining_site_bl/">CURLMOPT_PIPELINING_SITE_BL</a></b>(3)</p>
