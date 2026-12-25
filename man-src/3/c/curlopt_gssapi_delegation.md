---
title: "curlopt_gssapi_delegation(3)"
name: "curlopt_gssapi_delegation"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_gssapi_delegation/"
description: "curlopt_gssapi_delegation – allowed GSS-API delegation"
---

<p>CURLOPT_GSSAPI_DELEGATION – allowed GSS-API delegation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_GSSAPI_DELEGATION, long level);</code></pre><h2>DESCRIPTION</h2>
<p>Set the long parameter <i>level</i> to <b>CURLGSSAPI_DELEGATION_FLAG</b> to allow unconditional GSSAPI credential delegation. The delegation is disabled by default since 7.21.7. Set the parameter to <b>CURLGSSAPI_DELEGATION_POLICY_FLAG</b> to delegate only if the OK-AS-DELEGATE flag is set in the service ticket in case this feature is supported by the GSS-API implementation and the definition of <i>GSS_C_DELEG_POLICY_FLAG</i> was available at compile-time.</p> <h2>DEFAULT</h2>
<p>CURLGSSAPI_DELEGATION_NONE</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    /* delegate if okayed by policy */
    curl_easy_setopt(curl, CURLOPT_GSSAPI_DELEGATION,
                     CURLGSSAPI_DELEGATION_POLICY_FLAG);
    result = curl_easy_perform(curl);
  }
}</pre> <h2>HISTORY</h2>
<p><b>CURLGSSAPI_DELEGATION_</b>* macros became <i>long</i> types in 8.16.0, prior to this version a <i>long</i> cast was necessary when passed to <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i>.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.22.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_httpauth/">CURLOPT_HTTPAUTH</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_proxyauth/">CURLOPT_PROXYAUTH</a></b>(3)</p>
