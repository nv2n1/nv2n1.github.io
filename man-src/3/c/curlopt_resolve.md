---
title: "curlopt_resolve(3)"
name: "curlopt_resolve"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_resolve/"
description: "curlopt_resolve – provide custom hostname to IP address resolves"
---

<p>CURLOPT_RESOLVE – provide custom hostname to IP address resolves</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_RESOLVE,
                          struct curl_slist *hosts);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a linked list of strings with hostname resolve information to use for requests with this handle. The linked list should be a fully valid list of <b>struct curl_slist</b> structs properly filled in. Use <i><a href="/docs/linux/man/3-curl_slist_append/">curl_slist_append</a>(3)</i> to create the list and <i><a href="/docs/linux/man/3-curl_slist_free_all/">curl_slist_free_all</a>(3)</i> to clean up an entire list.</p>
<p>libcurl does not copy the list, it needs to be kept around until after the transfer has completed.</p>
<p>Each resolve rule to add should be written using the format</p>

<pre>[+]HOST:PORT:ADDRESS[,ADDRESS]</pre>
<p>HOST is the name libcurl wants to resolve, PORT is the port number of the service where libcurl wants to connect to the HOST and ADDRESS is one or more numerical IP addresses. If you specify multiple IP addresses they need to be separated by comma. If libcurl is built to support IPv6, each of the ADDRESS entries can of course be either IPv4 or IPv6 style addressing.</p>
<p>Specify the host as a single asterisk (<i>*</i>) to match all names. This wildcard is resolved last so any resolve with a specific host and port number is given priority.</p>
<p>This option effectively populates the DNS cache with entries for the host+port pair so redirects and everything that operations against the HOST+PORT instead use your provided ADDRESS.</p>
<p>The optional leading plus (<i>+</i>) specifies that the new entry should timeout. Entries added without the leading plus character never times out whereas entries added with <i>+HOST:...</i> times out like ordinary DNS cache entries.</p>
<p>If the DNS cache already has an entry for the given host+port pair, the new entry overrides the former one.</p>
<p>An ADDRESS provided by this option is only used if not restricted by the setting of <i><a href="/docs/linux/man/3-curlopt_ipresolve/">CURLOPT_IPRESOLVE</a>(3)</i> to a different IP version.</p>
<p>To remove names from the DNS cache again, to stop providing these fake resolves, include a string in the linked list that uses the format</p>

<pre>-HOST:PORT</pre>
<p>The entry to remove must be prefixed with a dash, and the hostname and port number must exactly match what was added previously.</p>
<p>Provide IPv6 addresses within [brackets].</p>
<p>Using this option multiple times makes the last set list override the previous ones. Set it to NULL to disable its use again.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl;
  struct curl_slist *host = NULL;
  host = curl_slist_append(NULL, &quot;example.com:443:127.0.0.1&quot;);
  host = curl_slist_append(host, &quot;example.com:443:[2001:db8::252f:efd6]&quot;);
  curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_RESOLVE, host);
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    result = curl_easy_perform(curl);
    /* always cleanup */
    curl_easy_cleanup(curl);
  }
  curl_slist_free_all(host);
}</pre> <h2>HISTORY</h2>
<p>Added in 7.21.3. Removal support added in 7.42.0.</p>
<p>Support for providing the ADDRESS within [brackets] was added in 7.57.0.</p>
<p>Support for providing multiple IP addresses per entry was added in 7.59.0.</p>
<p>Support for adding non-permanent entries by using the &quot;+&quot; prefix was added in 7.75.0.</p>
<p>Support for specifying the host component as an IPv6 address was added in 8.13.0.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.21.3</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLOPT_CONNECT_TO</b>(3), <b><a href="/docs/linux/man/3-curlopt_dns_cache_timeout/">CURLOPT_DNS_CACHE_TIMEOUT</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_ipresolve/">CURLOPT_IPRESOLVE</a></b>(3)</p>
