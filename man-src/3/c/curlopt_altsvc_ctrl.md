---
title: "CURLOPT_ALTSVC_CTRL(3)"
name: "curlopt_altsvc_ctrl"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_altsvc_ctrl/"
description: "CURLOPT_ALTSVC_CTRL – control alt-svc behavior"
---

<p>CURLOPT_ALTSVC_CTRL – control alt-svc behavior</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
#define CURLALTSVC_READONLYFILE (1L &lt;&lt; 2)
#define CURLALTSVC_H1           (1L &lt;&lt; 3)
#define CURLALTSVC_H2           (1L &lt;&lt; 4)
#define CURLALTSVC_H3           (1L &lt;&lt; 5)
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_ALTSVC_CTRL, long bitmask);</code></pre><h2>DESCRIPTION</h2>
<p>Populate the long <i>bitmask</i> with the correct set of features to instruct libcurl how to handle Alt-Svc for the transfers using this handle.</p>
<p>libcurl only accepts Alt-Svc headers over HTTPS. It also only completes a request to an alternative origin if that origin is properly hosted over HTTPS. These requirements are there to make sure both the source and the destination are legitimate.</p>
<p>Alternative services are only used when setting up new connections. If there exists an existing connection to the host in the connection pool, then that is preferred.</p>
<p>If <i>CURLOPT_ALTSVC(3)</i> is set, <i>CURLOPT_ALTSVC_CTRL(3)</i> gets a default value corresponding to CURLALTSVC_H1 | CURLALTSVC_H2 | CURLALTSVC_H3 - the HTTP/2 and HTTP/3 bits are only set if libcurl was built with support for those versions.</p>
<p>Setting any bit enables the alt-svc engine.</p>
<dl> 
<dt>CURLALTSVC_READONLYFILE</dt> 
<dd>Do not write the alt-svc cache back to the file specified with <i>CURLOPT_ALTSVC(3)</i> even if it gets updated. By default a file specified with that option is read and written to as deemed necessary.</dd> 
<dt>CURLALTSVC_H1</dt> 
<dd>Accept alternative services offered over HTTP/1.1.</dd> 
<dt>CURLALTSVC_H2</dt> 
<dd>Accept alternative services offered over HTTP/2. This is only used if libcurl was also built to actually support HTTP/2, otherwise this bit is ignored.</dd> 
<dt>CURLALTSVC_H3</dt> 
<dd>Accept alternative services offered over HTTP/3. This is only used if libcurl was also built to actually support HTTP/3, otherwise this bit is ignored.</dd>
</dl> <h2>DEFAULT</h2>
<p>0 - Alt-Svc handling is disabled</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_ALTSVC_CTRL, CURLALTSVC_H1);
    curl_easy_setopt(curl, CURLOPT_ALTSVC, &quot;altsvc-cache.txt&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>HISTORY</h2>
<p><b>CURLALTSVC_</b>* macros became <i>long</i> types in 8.16.0, prior to this version a <i>long</i> cast was necessary when passed to <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i>.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.64.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLOPT_ALTSVC</b>(3), <b>CURLOPT_CONNECT_TO</b>(3), <b><a href="/docs/linux/man/3-curlopt_resolve/">CURLOPT_RESOLVE</a></b>(3)</p>
