---
title: "CURLOPT_AWS_SIGV4(3)"
name: "curlopt_aws_sigv4"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_aws_sigv4/"
description: "CURLOPT_AWS_SIGV4 – V4 signature"
---

<p>CURLOPT_AWS_SIGV4 – V4 signature</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_AWS_SIGV4, char *param);</code></pre><h2>DESCRIPTION</h2>
<p>Provides AWS V4 signature authentication on HTTP(S) header.</p>
<p>Pass a char pointer that is the collection of specific arguments are used for creating outgoing authentication headers. The format of the <i>param</i> option is:</p>
<dl> 
<dt>provider1[:provider2[:region[:service]]]</dt> 
 
<dt>provider1, provider2</dt> 
<dd>The providers arguments are used for generating some authentication parameters such as &quot;Algorithm&quot;, &quot;date&quot;, &quot;request type&quot; and &quot;signed headers&quot;.</dd> 
<dt>region</dt> 
<dd>The argument is a geographic area of a resources collection. It is extracted from the hostname specified in the URL if omitted.</dd> 
<dt>service</dt> 
<dd>The argument is a function provided by a cloud. It is extracted from the hostname specified in the URL if omitted.</dd>
</dl>
<p>NOTE: This call set <i><a href="/docs/linux/man/3-curlopt_httpauth/">CURLOPT_HTTPAUTH</a>(3)</i> to CURLAUTH_AWS_SIGV4. Calling <i><a href="/docs/linux/man/3-curlopt_httpauth/">CURLOPT_HTTPAUTH</a>(3)</i> with CURLAUTH_AWS_SIGV4 is the same as calling this with <b>&quot;aws:amz&quot;</b> in parameter.</p>
<p>Example with &quot;Test:Try&quot;, when curl uses the algorithm, it generates <b>&quot;TEST-HMAC-SHA256&quot;</b> for &quot;Algorithm&quot;, <b>&quot;x-try-date&quot;</b> and <b>&quot;X-Try-Date&quot;</b> for &quot;date&quot;, <b>&quot;test4_request&quot;</b> for &quot;request type&quot;, <b>&quot;SignedHeaders=content-type;host;x-try-date&quot;</b> for &quot;signed headers&quot;</p>
<p>If you use &quot;test&quot;, instead of &quot;test:try&quot;, test is used for every generated string.</p>
<p>Setting <i><a href="/docs/linux/man/3-curlopt_httpauth/">CURLOPT_HTTPAUTH</a>(3)</i> with the CURLAUTH_AWS_SIGV4 bit set is the same as setting this option with a <b>&quot;aws:amz&quot;</b> parameter.</p>
<p>The application does not have to keep the string around after setting this option.</p>
<p>Using this option multiple times makes the last set string override the previous ones. Set it to NULL to disable its use again.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL,
                    &quot;https://service.region.example.com/uri&quot;);
    curl_easy_setopt(curl, CURLOPT_AWS_SIGV4, &quot;provider1:provider2&quot;);
    /* service and region can also be set in CURLOPT_AWS_SIGV4 */
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/uri&quot;);
    curl_easy_setopt(curl, CURLOPT_AWS_SIGV4,
                     &quot;provider1:provider2:region:service&quot;);
    curl_easy_setopt(curl, CURLOPT_USERPWD, &quot;MY_ACCESS_KEY:MY_SECRET_KEY&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>NOTES</h2>
<p>This option overrides the other auth types you might have set in <i><a href="/docs/linux/man/3-curlopt_httpauth/">CURLOPT_HTTPAUTH</a>(3)</i> which should be highlighted as this makes this auth method special. This method cannot be combined with other auth types.</p>
<p>A sha256 checksum of the request payload is used as input to the signature calculation. For POST requests, this is a checksum of the provided <i><a href="/docs/linux/man/3-curlopt_postfields/">CURLOPT_POSTFIELDS</a>(3)</i>. Otherwise, it is the checksum of an empty buffer. For requests like PUT, you can provide your own checksum in an HTTP header named <b>x-provider2-content-sha256</b>.</p>
<p>For <b>aws:s3</b>, a <b>x-amz-content-sha256</b> header is added to every request if not already present. For s3 requests with unknown payload, this header takes the special value &quot;UNSIGNED-PAYLOAD&quot;.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.75.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_headeropt/">CURLOPT_HEADEROPT</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_httpauth/">CURLOPT_HTTPAUTH</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_httpheader/">CURLOPT_HTTPHEADER</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_proxyauth/">CURLOPT_PROXYAUTH</a></b>(3)</p>
