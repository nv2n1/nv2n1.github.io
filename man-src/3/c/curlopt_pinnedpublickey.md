---
title: "curlopt_pinnedpublickey(3)"
name: "curlopt_pinnedpublickey"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_pinnedpublickey/"
description: "curlopt_pinnedpublickey – pinned public key"
---

<p>CURLOPT_PINNEDPUBLICKEY – pinned public key</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_PINNEDPUBLICKEY,
                          char *pinnedpubkey);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a null-terminated string as parameter. The string can be the filename of your pinned public key. The file format expected is &quot;PEM&quot; or &quot;DER&quot;. The string can also be any number of base64 encoded sha256 hashes preceded by &quot;sha256//&quot; and separated by &quot;;&quot;</p>
<p>When negotiating a TLS or SSL connection, the server sends a certificate indicating its identity. A public key is extracted from this certificate and if it does not exactly match the public key provided to this option, curl aborts the connection before sending or receiving any data.</p>
<p>This option is independent of option <i><a href="/docs/linux/man/3-curlopt_ssl_verifypeer/">CURLOPT_SSL_VERIFYPEER</a>(3)</i>. If you turn off that option then the peer is still verified by public key.</p>
<p>On mismatch, <i>CURLE_SSL_PINNEDPUBKEYNOTMATCH</i> is returned.</p>
<p>The application does not have to keep the string around after setting this option.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all TLS based protocols: HTTPS, FTPS, IMAPS, POP3S, SMTPS etc.</p>
<p>This option works only with the following TLS backends: GnuTLS, OpenSSL, Schannel, mbedTLS and wolfSSL</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    curl_easy_setopt(curl, CURLOPT_PINNEDPUBLICKEY, &quot;/etc/publickey.der&quot;);
    /* OR
    curl_easy_setopt(curl, CURLOPT_PINNEDPUBLICKEY,
                     &quot;sha256//YhKJKSzoTt2b5FP18fvpHo7fJYqQCjAa3HWY3&quot;
                     &quot;tvRMwE=;sha256//t62CeU2tQiqkexU74Gxa2eg7fRbEg&quot;
                     &quot;oChTociMee9wno=&quot;);
    */
    /* Perform the request */
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>PUBLIC KEY EXTRACTION</h2>
<p>If you do not have the server's public key file you can extract it from the server's certificate.</p>
<pre># retrieve the server's certificate if you do not already have it
#
# be sure to examine the certificate to see if it is what you expected
#
# Windows-specific:
# - Use NUL instead of /dev/null.
# - OpenSSL may wait for input instead of disconnecting. Hit enter.
# - If you do not have sed, then copy the certificate into a file:
#   Lines from -----BEGIN CERTIFICATE----- to -----END CERTIFICATE-----.
#
openssl s_client -servername www.example.com -connect www.example.com:443 \
  &lt; /dev/null | sed -n &quot;/-----BEGIN/,/-----END/p&quot; &gt; www.example.com.pem
# extract public key in pem format from certificate
openssl x509 -in www.example.com.pem -pubkey -noout &gt; www.example.com.pubkey.pem
# convert public key from pem to der
openssl asn1parse -noout -inform pem -in www.example.com.pubkey.pem \
  -out www.example.com.pubkey.der
# sha256 hash and base64 encode der to string for use
openssl dgst -sha256 -binary www.example.com.pubkey.der | openssl base64</pre>
<p>The public key in PEM format contains a header, base64 data and a footer:</p>
<pre>-----BEGIN PUBLIC KEY-----
[BASE 64 DATA]
-----END PUBLIC KEY-----</pre> <h2>HISTORY</h2>
<dl> 
<dt>PEM/DER support</dt> 
<dd>7.39.0: OpenSSL, GnuTLS <p>7.43.0: wolfSSL</p> <p>7.47.0: mbedTLS</p> <p>7.58.1: Schannel</p> </dd> 
<dt>sha256 support</dt> 
<dd>7.44.0: OpenSSL, GnuTLS and wolfSSL <p>7.47.0: mbedTLS</p> <p>7.58.1: Schannel</p> <p>Other SSL backends not supported.</p> </dd>
</dl> <h2>AVAILABILITY</h2>
<p>Added in curl 7.39.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_cainfo/">CURLOPT_CAINFO</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_capath/">CURLOPT_CAPATH</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_ssl_verifyhost/">CURLOPT_SSL_VERIFYHOST</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_ssl_verifypeer/">CURLOPT_SSL_VERIFYPEER</a></b>(3)</p>
