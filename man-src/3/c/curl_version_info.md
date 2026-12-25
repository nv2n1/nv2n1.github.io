---

title: "curl_version_info(3)"
name: "curl_version_info"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_version_info/"
description: "curl_version_info – returns runtime libcurl version info"
---

<p>curl_version_info – returns runtime libcurl version info</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
curl_version_info_data *curl_version_info(CURLversion age);</code></pre><h2>DESCRIPTION</h2>
<p>Returns a pointer to a filled in static struct with information about various features in the running version of libcurl. The input argument <i>age</i> has no use and we recommend you set it to <i>CURLVERSION_NOW</i>.</p>
<p>This function may alter the returned static data as long as <i><a href="/docs/linux/man/3-curl_global_init/">curl_global_init</a>(3)</i> has not been called. It is therefore not thread-safe before libcurl initialization occurs.</p>
<p>The curl_version_info_data struct looks like this</p>

<pre>typedef struct {
  CURLversion age;          /* see description below */
  const char *version;      /* human readable string */
  unsigned int version_num; /* numeric representation */
  const char *host;         /* human readable string */
  int features;             /* bitmask, see below */
  char *ssl_version;        /* human readable string */
  long ssl_version_num;     /* not used, always zero */
  const char *libz_version; /* human readable string */
  const char *const *protocols; /* protocols */
  /* when 'age' is CURLVERSION_SECOND or higher, the members below exist */
  const char *ares;         /* human readable string */
  int ares_num;             /* number */
  /* when 'age' is CURLVERSION_THIRD or higher, the members below exist */
  const char *libidn;       /* human readable string */
  /* when 'age' is CURLVERSION_FOURTH or higher (&gt;= 7.16.1), the members
     below exist */
  int iconv_ver_num;       /* '_libiconv_version' if iconv support enabled */
  const char *libssh_version; /* human readable string */
  /* when 'age' is CURLVERSION_FIFTH or higher (&gt;= 7.57.0), the members
     below exist */
  unsigned int brotli_ver_num; /* Numeric Brotli version
                                  (MAJOR &lt;&lt; 24) | (MINOR &lt;&lt; 12) | PATCH */
  const char *brotli_version; /* human readable string. */
  /* when 'age' is CURLVERSION_SIXTH or higher (&gt;= 7.66.0), the members
     below exist */
  unsigned int nghttp2_ver_num; /* Numeric nghttp2 version
                                   (MAJOR &lt;&lt; 16) | (MINOR &lt;&lt; 8) | PATCH */
  const char *nghttp2_version; /* human readable string. */
  const char *quic_version;    /* human readable quic (+ HTTP/3) library +
                                  version or NULL */
  /* when 'age' is CURLVERSION_SEVENTH or higher (&gt;= 7.70.0), the members
     below exist */
  const char *cainfo;          /* the built-in default CURLOPT_CAINFO, might
                                  be NULL */
  const char *capath;          /* the built-in default CURLOPT_CAPATH, might
                                  be NULL */
  /* when 'age' is CURLVERSION_EIGHTH or higher (&gt;= 7.71.0), the members
     below exist */
  unsigned int zstd_ver_num; /* Numeric Zstd version
                                  (MAJOR &lt;&lt; 24) | (MINOR &lt;&lt; 12) | PATCH */
  const char *zstd_version; /* human readable string. */
  /* when 'age' is CURLVERSION_NINTH or higher (&gt;= 7.75.0), the members
     below exist */
  const char *hyper_version; /* human readable string. */
  /* when 'age' is CURLVERSION_TENTH or higher (&gt;= 7.77.0), the members
     below exist */
  const char *gsasl_version; /* human readable string. */
  /* when 'age' is CURLVERSION_ELEVENTH or higher (&gt;= 7.87.0), the members
     below exist */
  const char *const *feature_names; /* Feature names. */
  /* when 'age' is CURLVERSION_TWELFTH or higher (&gt;= 8.8.0), the members
     below exist */
  const char *const *rtmp_version; /* human readable string */
} curl_version_info_data;</pre>
<p><i>age</i> describes what the age of this struct is. That number is different depending on how recent your libcurl is. The documentation above describes which struct fields that were added at which age. Trying to access a struct field that is newer than the age of your struct may cause undefined behavior and possibly crashes.</p>
<p><i>version</i> is an ASCII string for the libcurl version.</p>
<p><i>version_num</i> is a 24-bit number created like this: &lt;8 bits major number&gt; | &lt;8 bits minor number&gt; | &lt;8 bits patch number&gt;. Version 7.9.8 is therefore returned as 0x070908.</p>
<p><i>host</i> is an ASCII string showing what host information that this libcurl was built for. As discovered by a configure script or set by the build environment.</p>
<p><i>features</i> is a bit mask representing available features. It can have none, one or more bits set. The use of this field is deprecated: use <i>feature_names</i> instead. The feature names description below lists the associated bits.</p>
<p><i>feature_names</i> is a pointer to an array of string pointers, containing the names of the features that libcurl supports. The array is terminated by a NULL entry. See the list of features names below.</p>
<p><i>ssl_version</i> is an ASCII string for the TLS library name + version used. If libcurl has no SSL support, this is NULL. For example &quot;Schannel&quot;, &quot;Secure Transport&quot; or &quot;OpenSSL/1.1.0g&quot;. For MultiSSL builds the string contains all SSL backend names and the inactive backend names are in parentheses. For example &quot;(OpenSSL/3.0.8) Schannel&quot; or &quot;OpenSSL/3.0.8 (Schannel)&quot;.</p>
<p><i>ssl_version_num</i> is always 0.</p>
<p><i>libz_version</i> is an ASCII string (there is no numerical version). If libcurl has no libz support, this is NULL.</p>
<p><i>protocols</i> is a pointer to an array of char * pointers, containing the names protocols that libcurl supports (using lowercase letters). The protocol names are the same as would be used in URLs. The array is terminated by a NULL entry.</p> <h2>FEATURES</h2>
<dl> 
<dt>alt-svc</dt> 
<dd><i>features</i> mask bit: CURL_VERSION_ALTSVC <p>HTTP Alt-Svc parsing and the associated options (Added in 7.64.1)</p> </dd> 
<dt>AppleSecTrust</dt> 
<dd><i>features</i> mask bit: non-existent <p>libcurl was built with support for Apple's SecTrust service to verify server certificates (Added in 8.17.0).</p> </dd> 
<dt>AsynchDNS</dt> 
<dd><i>features</i> mask bit: CURL_VERSION_ASYNCHDNS <p>libcurl was built with support for asynchronous name lookups, which allows more exact timeouts (even on Windows) and less blocking when using the multi interface.</p> </dd> 
<dt>brotli</dt> 
<dd><i>features</i> mask bit: CURL_VERSION_BROTLI <p>supports HTTP Brotli content encoding using libbrotlidec</p> </dd> 
<dt>asyn-rr</dt> 
<dd><i>features</i> mask bit: non-existent <p>libcurl was built to use c-ares for EXPERIMENTAL HTTPS resource record resolves, but uses the threaded resolver for &quot;normal&quot; resolves (Added in 8.12.0)</p> </dd> 
<dt>Debug</dt> 
<dd><i>features</i> mask bit: CURL_VERSION_DEBUG <p>libcurl was built with debug capabilities</p> </dd> 
<dt>ECH</dt> 
<dd><i>features</i> mask bit: non-existent <p>libcurl was built with ECH support (experimental, added in 8.8.0)</p> </dd> 
<dt>gsasl</dt> 
<dd><i>features</i> mask bit: CURL_VERSION_GSASL <p>libcurl was built with libgsasl and thus with some extra SCRAM-SHA authentication methods. (added in 7.76.0)</p> </dd> 
<dt>GSS-API</dt> 
<dd><i>features</i> mask bit: CURL_VERSION_GSSAPI <p>libcurl was built with support for GSS-API. This makes libcurl use provided functions for Kerberos and SPNEGO authentication. It also allows libcurl to use the current user credentials without the app having to pass them on.</p> </dd> 
<dt>HSTS</dt> 
<dd><i>features</i> mask bit: CURL_VERSION_HSTS <p>libcurl was built with support for HSTS (HTTP Strict Transport Security) (Added in 7.74.0)</p> </dd> 
<dt>HTTP2</dt> 
<dd><i>features</i> mask bit: CURL_VERSION_HTTP2 <p>libcurl was built with support for HTTP2.</p> </dd> 
<dt>HTTP3</dt> 
<dd><i>features</i> mask bit: CURL_VERSION_HTTP3 <p>HTTP/3 and QUIC support are built-in (Added in 7.66.0)</p> </dd> 
<dt>HTTPS-proxy</dt> 
<dd><i>features</i> mask bit: CURL_VERSION_HTTPS_PROXY <p>libcurl was built with support for HTTPS-proxy.</p> </dd> 
<dt>HTTPSRR</dt> 
<dd><i>features</i> mask bit: non-existent <p>libcurl was built with EXPERIMENTAL support for HTTPS resource records (Added in 8.12.0)</p> </dd> 
<dt>IDN</dt> 
<dd><i>features</i> mask bit: CURL_VERSION_IDN <p>libcurl was built with support for IDNA, domain names with international letters.</p> </dd> 
<dt>IPv6</dt> 
<dd><i>features</i> mask bit: CURL_VERSION_IPV6 <p>supports IPv6</p> </dd> 
<dt>Kerberos</dt> 
<dd><i>features</i> mask bit: CURL_VERSION_KERBEROS5 <p>supports Kerberos V5 authentication for FTP, IMAP, LDAP, POP3, SMTP and SOCKSv5 proxy.</p> </dd> 
<dt>Largefile</dt> 
<dd><i>features</i> mask bit: CURL_VERSION_LARGEFILE <p>libcurl was built with support for large files.</p> </dd> 
<dt>libz</dt> 
<dd><i>features</i> mask bit: CURL_VERSION_LIBZ <p>supports HTTP deflate using libz</p> </dd> 
<dt>MultiSSL</dt> 
<dd><i>features</i> mask bit: CURL_VERSION_MULTI_SSL <p>libcurl was built with multiple SSL backends. For details, see <i>curl_global_sslset(3)</i>.</p> </dd> 
<dt>NativeCA</dt> 
<dd><i>features</i> mask bit: non-existent <p>libcurl was built to enable native CA store, to verify server certificates (Added in 8.19.0).</p> </dd> 
<dt>NTLM</dt> 
<dd><i>features</i> mask bit: CURL_VERSION_NTLM <p>supports HTTP NTLM</p> </dd> 
<dt>NTLM_WB</dt> 
<dd><i>features</i> mask bit: CURL_VERSION_NTLM_WB <p>libcurl was built with support for NTLM delegation to a winbind helper. This feature was removed from curl in 8.8.0.</p> </dd> 
<dt>PSL</dt> 
<dd><i>features</i> mask bit: CURL_VERSION_PSL <p>libcurl was built with support for Mozilla's Public Suffix List. This makes libcurl ignore cookies with a domain that is on the list.</p> </dd> 
<dt>SPNEGO</dt> 
<dd><i>features</i> mask bit: CURL_VERSION_SPNEGO <p>libcurl was built with support for SPNEGO authentication (Simple and Protected GSS-API Negotiation Mechanism, defined in RFC 2478.)</p> </dd> 
<dt>SSL</dt> 
<dd><i>features</i> mask bit: CURL_VERSION_SSL <p>supports SSL (HTTPS/FTPS)</p> </dd> 
<dt>SSLS-EXPORT</dt> 
<dd><i>features</i> mask bit: non-existent <p>libcurl was built with SSL session import/export support (experimental, added in 8.12.0)</p> </dd> 
<dt>SSPI</dt> 
<dd><i>features</i> mask bit: CURL_VERSION_SSPI <p>libcurl was built with support for SSPI. This is only available on Windows and makes libcurl use Windows-provided functions for Kerberos, NTLM, SPNEGO and Digest authentication. It also allows libcurl to use the current user credentials without the app having to pass them on.</p> </dd> 
<dt>threadsafe</dt> 
<dd><i>features</i> mask bit: CURL_VERSION_THREADSAFE <p>libcurl was built with thread-safety support (Atomic or SRWLOCK) to protect curl initialization. (Added in 7.84.0) See <i>libcurl-thread(3)</i></p> </dd> 
<dt>TLS-SRP</dt> 
<dd><i>features</i> mask bit: CURL_VERSION_TLSAUTH_SRP <p>libcurl was built with support for TLS-SRP (in one or more of the built-in TLS backends).</p> </dd> 
<dt>Unicode</dt> 
<dd><i>features</i> mask bit: CURL_VERSION_UNICODE <p>libcurl was built with Unicode support on Windows. This makes non-ASCII characters work in filenames and options passed to libcurl. (Added in 7.72.0)</p> </dd> 
<dt>UnixSockets</dt> 
<dd><i>features</i> mask bit: CURL_VERSION_UNIX_SOCKETS <p>libcurl was built with support for Unix domain sockets.</p> </dd> 
<dt>upki</dt> 
<dd><i>features</i> mask bit: non-existent <p>libcurl was built with support for upki certificate revocation checking in the OpenSSL backend.</p> </dd> 
<dt>zstd</dt> 
<dd><i>features</i> mask bit: CURL_VERSION_ZSTD <p>supports HTTP zstd content encoding using zstd library (Added in 7.72.0)</p> </dd> 
<dt>no name</dt> 
<dd><i>features</i> mask bit: CURL_VERSION_CONV <p>libcurl was built with support for character conversions provided by callbacks. Always 0 since 7.82.0. Deprecated.</p> </dd> 
<dt>no name</dt> 
<dd><i>features</i> mask bit: CURL_VERSION_CURLDEBUG <p>libcurl was built with memory tracking debug capabilities. This is mainly of interest for libcurl hackers. Always the same as CURL_VERSION_DEBUG since 8.19.0. Deprecated.</p> </dd> 
<dt>no name</dt> 
<dd><i>features</i> mask bit: CURL_VERSION_GSSNEGOTIATE <p>supports HTTP GSS-Negotiate. Deprecated.</p> </dd> 
<dt>no name</dt> 
<dd><i>features</i> mask bit: CURL_VERSION_KERBEROS4 <p>supports Kerberos V4 (when using FTP). Legacy bit. Deprecated since 7.33.0.</p> </dd>
</dl> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  curl_version_info_data *ver = curl_version_info(CURLVERSION_NOW);
  printf(&quot;libcurl version %u.%u.%u\n&quot;,
         (ver-&gt;version_num &gt;&gt; 16) &amp; 0xff,
         (ver-&gt;version_num &gt;&gt; 8) &amp; 0xff,
         ver-&gt;version_num &amp; 0xff);
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.10</p> <h2>RETURN VALUE</h2>
<p>A pointer to a curl_version_info_data struct.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_version/">curl_version</a></b>(3)</p>
