---

title: "curl_easy_setopt(3)"
name: "curl_easy_setopt"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_easy_setopt/"
description: "curl_easy_setopt – set options for a curl easy handle"
---

<p>curl_easy_setopt – set options for a curl easy handle</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLoption option, parameter);</code></pre><h2>DESCRIPTION</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> is used to tell libcurl how to behave. By setting the appropriate options, the application can change libcurl's behavior. All options are set with an <i>option</i> followed by a <i>parameter</i>. That parameter can be a <b>long</b>, a <b>function pointer</b>, an <b>object pointer</b> or a <b>curl_off_t</b>, depending on what the specific option expects. Read this manual carefully as bad input values may cause libcurl to behave badly. You can only set one option in each function call. A typical application uses many <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> calls in the setup phase.</p>
<p>The <i>handle</i> argument is the return code from a <i><a href="/docs/linux/man/3-curl_easy_init/">curl_easy_init</a>(3)</i> or <i><a href="/docs/linux/man/3-curl_easy_duphandle/">curl_easy_duphandle</a>(3)</i> call.</p>
<p>Options set with this function call are sticky. They remain set for all forthcoming transfers performed using this <i>handle</i>. The options are not in any way reset between transfers, so if you want subsequent transfers with different options, you must change them between the transfers. You can optionally reset all options back to internal default with <i><a href="/docs/linux/man/3-curl_easy_reset/">curl_easy_reset</a>(3)</i>.</p>
<p>The order in which the options are set does not matter.</p> <h2>STRINGS</h2>
<p>Strings passed to libcurl as 'char *' arguments, are copied by the library; the string storage associated to the pointer argument may be discarded or reused after <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns. The only exception to this rule is really <i><a href="/docs/linux/man/3-curlopt_postfields/">CURLOPT_POSTFIELDS</a>(3)</i>, but the alternative that copies the string <i><a href="/docs/linux/man/3-curlopt_copypostfields/">CURLOPT_COPYPOSTFIELDS</a>(3)</i> has some usage characteristics you need to read up on.</p>
<p>This function does not accept input strings longer than <b>CURL_MAX_INPUT_LENGTH</b> (8 MB).</p>
<p>libcurl does little to no verification of the contents of provided strings. Passing in &quot;creative octets&quot; like newlines where they are not expected might trigger unexpected results.</p>
<p>Before version 7.17.0, strings were not copied. Instead the user was forced keep them available until libcurl no longer needed them.</p> <h2>OPTIONS</h2>
<dl> 
<dt>CURLOPT_ABSTRACT_UNIX_SOCKET</dt> 
<dd>Path to an abstract Unix domain socket. See <i>CURLOPT_ABSTRACT_UNIX_SOCKET(3)</i></dd> 
<dt>CURLOPT_ACCEPTTIMEOUT_MS</dt> 
<dd>Timeout for waiting for the server's connect back to be accepted. See <i><a href="/docs/linux/man/3-curlopt_accepttimeout_ms/">CURLOPT_ACCEPTTIMEOUT_MS</a>(3)</i></dd> 
<dt>CURLOPT_ACCEPT_ENCODING</dt> 
<dd>Accept-Encoding and automatic decompressing data. See <i><a href="/docs/linux/man/3-curlopt_accept_encoding/">CURLOPT_ACCEPT_ENCODING</a>(3)</i></dd> 
<dt>CURLOPT_ADDRESS_SCOPE</dt> 
<dd>IPv6 scope for local addresses. See <i><a href="/docs/linux/man/3-curlopt_address_scope/">CURLOPT_ADDRESS_SCOPE</a>(3)</i></dd> 
<dt>CURLOPT_ALTSVC</dt> 
<dd>Specify the Alt-Svc: cache filename. See <i>CURLOPT_ALTSVC(3)</i></dd> 
<dt>CURLOPT_ALTSVC_CTRL</dt> 
<dd>Enable and configure Alt-Svc: treatment. See <i>CURLOPT_ALTSVC_CTRL(3)</i></dd> 
<dt>CURLOPT_APPEND</dt> 
<dd>Append to remote file. See <i><a href="/docs/linux/man/3-curlopt_append/">CURLOPT_APPEND</a>(3)</i></dd> 
<dt>CURLOPT_AUTOREFERER</dt> 
<dd>Automatically set Referer: header. See <i><a href="/docs/linux/man/3-curlopt_autoreferer/">CURLOPT_AUTOREFERER</a>(3)</i></dd> 
<dt>CURLOPT_AWS_SIGV4</dt> 
<dd>AWS HTTP V4 Signature. See <i>CURLOPT_AWS_SIGV4(3)</i></dd> 
<dt>CURLOPT_BUFFERSIZE</dt> 
<dd>Ask for alternate buffer size. See <i><a href="/docs/linux/man/3-curlopt_buffersize/">CURLOPT_BUFFERSIZE</a>(3)</i></dd> 
<dt>CURLOPT_CAINFO</dt> 
<dd>CA cert bundle. See <i><a href="/docs/linux/man/3-curlopt_cainfo/">CURLOPT_CAINFO</a>(3)</i></dd> 
<dt>CURLOPT_CAINFO_BLOB</dt> 
<dd>CA cert bundle memory buffer. See <i>CURLOPT_CAINFO_BLOB(3)</i></dd> 
<dt>CURLOPT_CAPATH</dt> 
<dd>Path to CA cert bundle. See <i><a href="/docs/linux/man/3-curlopt_capath/">CURLOPT_CAPATH</a>(3)</i></dd> 
<dt>CURLOPT_CA_CACHE_TIMEOUT</dt> 
<dd>Timeout for CA cache. See <i>CURLOPT_CA_CACHE_TIMEOUT(3)</i></dd> 
<dt>CURLOPT_CERTINFO</dt> 
<dd>Extract certificate info. See <i><a href="/docs/linux/man/3-curlopt_certinfo/">CURLOPT_CERTINFO</a>(3)</i></dd> 
<dt>CURLOPT_CHUNK_BGN_FUNCTION</dt> 
<dd>Callback for wildcard download start of chunk. See <i><a href="/docs/linux/man/3-curlopt_chunk_bgn_function/">CURLOPT_CHUNK_BGN_FUNCTION</a>(3)</i></dd> 
<dt>CURLOPT_CHUNK_DATA</dt> 
<dd>Data pointer to pass to the chunk callbacks. See <i><a href="/docs/linux/man/3-curlopt_chunk_data/">CURLOPT_CHUNK_DATA</a>(3)</i></dd> 
<dt>CURLOPT_CHUNK_END_FUNCTION</dt> 
<dd>Callback for wildcard download end of chunk. See <i><a href="/docs/linux/man/3-curlopt_chunk_end_function/">CURLOPT_CHUNK_END_FUNCTION</a>(3)</i></dd> 
<dt>CURLOPT_CLOSESOCKETDATA</dt> 
<dd>Data pointer to pass to the close socket callback. See <i><a href="/docs/linux/man/3-curlopt_closesocketdata/">CURLOPT_CLOSESOCKETDATA</a>(3)</i></dd> 
<dt>CURLOPT_CLOSESOCKETFUNCTION</dt> 
<dd>Callback for closing socket. See <i><a href="/docs/linux/man/3-curlopt_closesocketfunction/">CURLOPT_CLOSESOCKETFUNCTION</a>(3)</i></dd> 
<dt>CURLOPT_CONNECTTIMEOUT</dt> 
<dd>Timeout for the connection phase. See <i><a href="/docs/linux/man/3-curlopt_connecttimeout/">CURLOPT_CONNECTTIMEOUT</a>(3)</i></dd> 
<dt>CURLOPT_CONNECTTIMEOUT_MS</dt> 
<dd>Millisecond timeout for the connection phase. See <i><a href="/docs/linux/man/3-curlopt_connecttimeout_ms/">CURLOPT_CONNECTTIMEOUT_MS</a>(3)</i></dd> 
<dt>CURLOPT_CONNECT_ONLY</dt> 
<dd>Only connect, nothing else. See <i><a href="/docs/linux/man/3-curlopt_connect_only/">CURLOPT_CONNECT_ONLY</a>(3)</i></dd> 
<dt>CURLOPT_CONNECT_TO</dt> 
<dd>Connect to a specific host and port. See <i>CURLOPT_CONNECT_TO(3)</i></dd> 
<dt>CURLOPT_CONV_FROM_NETWORK_FUNCTION</dt> 
<dd><b>OBSOLETE</b> Callback for code base conversion. See <i><a href="/docs/linux/man/3-curlopt_conv_from_network_function/">CURLOPT_CONV_FROM_NETWORK_FUNCTION</a>(3)</i></dd> 
<dt>CURLOPT_CONV_FROM_UTF8_FUNCTION</dt> 
<dd><b>OBSOLETE</b> Callback for code base conversion. See <i><a href="/docs/linux/man/3-curlopt_conv_from_utf8_function/">CURLOPT_CONV_FROM_UTF8_FUNCTION</a>(3)</i></dd> 
<dt>CURLOPT_CONV_TO_NETWORK_FUNCTION</dt> 
<dd><b>OBSOLETE</b> Callback for code base conversion. See <i><a href="/docs/linux/man/3-curlopt_conv_to_network_function/">CURLOPT_CONV_TO_NETWORK_FUNCTION</a>(3)</i></dd> 
<dt>CURLOPT_COOKIE</dt> 
<dd>Cookie(s) to send. See <i><a href="/docs/linux/man/3-curlopt_cookie/">CURLOPT_COOKIE</a>(3)</i></dd> 
<dt>CURLOPT_COOKIEFILE</dt> 
<dd>File to read cookies from. See <i><a href="/docs/linux/man/3-curlopt_cookiefile/">CURLOPT_COOKIEFILE</a>(3)</i></dd> 
<dt>CURLOPT_COOKIEJAR</dt> 
<dd>File to write cookies to. See <i><a href="/docs/linux/man/3-curlopt_cookiejar/">CURLOPT_COOKIEJAR</a>(3)</i></dd> 
<dt>CURLOPT_COOKIELIST</dt> 
<dd>Add or control cookies. See <i><a href="/docs/linux/man/3-curlopt_cookielist/">CURLOPT_COOKIELIST</a>(3)</i></dd> 
<dt>CURLOPT_COOKIESESSION</dt> 
<dd>Start a new cookie session. See <i><a href="/docs/linux/man/3-curlopt_cookiesession/">CURLOPT_COOKIESESSION</a>(3)</i></dd> 
<dt>CURLOPT_COPYPOSTFIELDS</dt> 
<dd>Send a POST with this data - and copy it. See <i><a href="/docs/linux/man/3-curlopt_copypostfields/">CURLOPT_COPYPOSTFIELDS</a>(3)</i></dd> 
<dt>CURLOPT_CRLF</dt> 
<dd>Convert newlines. See <i><a href="/docs/linux/man/3-curlopt_crlf/">CURLOPT_CRLF</a>(3)</i></dd> 
<dt>CURLOPT_CRLFILE</dt> 
<dd>Certificate Revocation List. See <i><a href="/docs/linux/man/3-curlopt_crlfile/">CURLOPT_CRLFILE</a>(3)</i></dd> 
<dt>CURLOPT_CURLU</dt> 
<dd>Set URL to work on with a URL handle. See <i>CURLOPT_CURLU(3)</i></dd> 
<dt>CURLOPT_CUSTOMREQUEST</dt> 
<dd>Custom request/method. See <i><a href="/docs/linux/man/3-curlopt_customrequest/">CURLOPT_CUSTOMREQUEST</a>(3)</i></dd> 
<dt>CURLOPT_DEBUGDATA</dt> 
<dd>Data pointer to pass to the debug callback. See <i><a href="/docs/linux/man/3-curlopt_debugdata/">CURLOPT_DEBUGDATA</a>(3)</i></dd> 
<dt>CURLOPT_DEBUGFUNCTION</dt> 
<dd>Callback for debug information. See <i><a href="/docs/linux/man/3-curlopt_debugfunction/">CURLOPT_DEBUGFUNCTION</a>(3)</i></dd> 
<dt>CURLOPT_DEFAULT_PROTOCOL</dt> 
<dd>Default protocol. See <i>CURLOPT_DEFAULT_PROTOCOL(3)</i></dd> 
<dt>CURLOPT_DIRLISTONLY</dt> 
<dd>List only. See <i><a href="/docs/linux/man/3-curlopt_dirlistonly/">CURLOPT_DIRLISTONLY</a>(3)</i></dd> 
<dt>CURLOPT_DISALLOW_USERNAME_IN_URL</dt> 
<dd>Do not allow username in URL. See <i>CURLOPT_DISALLOW_USERNAME_IN_URL(3)</i></dd> 
<dt>CURLOPT_DNS_CACHE_TIMEOUT</dt> 
<dd>Timeout for DNS cache. See <i><a href="/docs/linux/man/3-curlopt_dns_cache_timeout/">CURLOPT_DNS_CACHE_TIMEOUT</a>(3)</i></dd> 
<dt>CURLOPT_DNS_INTERFACE</dt> 
<dd>Bind name resolves to this interface. See <i><a href="/docs/linux/man/3-curlopt_dns_interface/">CURLOPT_DNS_INTERFACE</a>(3)</i></dd> 
<dt>CURLOPT_DNS_LOCAL_IP4</dt> 
<dd>Bind name resolves to this IP4 address. See <i><a href="/docs/linux/man/3-curlopt_dns_local_ip4/">CURLOPT_DNS_LOCAL_IP4</a>(3)</i></dd> 
<dt>CURLOPT_DNS_LOCAL_IP6</dt> 
<dd>Bind name resolves to this IP6 address. See <i><a href="/docs/linux/man/3-curlopt_dns_local_ip6/">CURLOPT_DNS_LOCAL_IP6</a>(3)</i></dd> 
<dt>CURLOPT_DNS_SERVERS</dt> 
<dd>Preferred DNS servers. See <i><a href="/docs/linux/man/3-curlopt_dns_servers/">CURLOPT_DNS_SERVERS</a>(3)</i></dd> 
<dt>CURLOPT_DNS_SHUFFLE_ADDRESSES</dt> 
<dd>Shuffle addresses before use. See <i>CURLOPT_DNS_SHUFFLE_ADDRESSES(3)</i></dd> 
<dt>CURLOPT_DNS_USE_GLOBAL_CACHE</dt> 
<dd><b>OBSOLETE</b> Enable global DNS cache. See <i><a href="/docs/linux/man/3-curlopt_dns_use_global_cache/">CURLOPT_DNS_USE_GLOBAL_CACHE</a>(3)</i></dd> 
<dt>CURLOPT_DOH_SSL_VERIFYHOST</dt> 
<dd>Verify the hostname in the DoH (DNS-over-HTTPS) SSL certificate. See <i>CURLOPT_DOH_SSL_VERIFYHOST(3)</i></dd> 
<dt>CURLOPT_DOH_SSL_VERIFYPEER</dt> 
<dd>Verify the DoH (DNS-over-HTTPS) SSL certificate. See <i>CURLOPT_DOH_SSL_VERIFYPEER(3)</i></dd> 
<dt>CURLOPT_DOH_SSL_VERIFYSTATUS</dt> 
<dd>Verify the DoH (DNS-over-HTTPS) SSL certificate's status. See <i>CURLOPT_DOH_SSL_VERIFYSTATUS(3)</i></dd> 
<dt>CURLOPT_DOH_URL</dt> 
<dd>Use this DoH server for name resolves. See <i>CURLOPT_DOH_URL(3)</i></dd> 
<dt>CURLOPT_ECH</dt> 
<dd>Set the configuration for ECH. See <i>CURLOPT_ECH(3)</i></dd> 
<dt>CURLOPT_EGDSOCKET</dt> 
<dd><b>OBSOLETE</b> Identify EGD socket for entropy. See <i><a href="/docs/linux/man/3-curlopt_egdsocket/">CURLOPT_EGDSOCKET</a>(3)</i></dd> 
<dt>CURLOPT_ERRORBUFFER</dt> 
<dd>Error message buffer. See <i><a href="/docs/linux/man/3-curlopt_errorbuffer/">CURLOPT_ERRORBUFFER</a>(3)</i></dd> 
<dt>CURLOPT_EXPECT_100_TIMEOUT_MS</dt> 
<dd>100-continue timeout. See <i><a href="/docs/linux/man/3-curlopt_expect_100_timeout_ms/">CURLOPT_EXPECT_100_TIMEOUT_MS</a>(3)</i></dd> 
<dt>CURLOPT_FAILONERROR</dt> 
<dd>Fail on HTTP 4xx errors. <i><a href="/docs/linux/man/3-curlopt_failonerror/">CURLOPT_FAILONERROR</a>(3)</i></dd> 
<dt>CURLOPT_FILETIME</dt> 
<dd>Request file modification date and time. See <i><a href="/docs/linux/man/3-curlopt_filetime/">CURLOPT_FILETIME</a>(3)</i></dd> 
<dt>CURLOPT_FNMATCH_DATA</dt> 
<dd>Data pointer to pass to the wildcard matching callback. See <i><a href="/docs/linux/man/3-curlopt_fnmatch_data/">CURLOPT_FNMATCH_DATA</a>(3)</i></dd> 
<dt>CURLOPT_FNMATCH_FUNCTION</dt> 
<dd>Callback for wildcard matching. See <i><a href="/docs/linux/man/3-curlopt_fnmatch_function/">CURLOPT_FNMATCH_FUNCTION</a>(3)</i></dd> 
<dt>CURLOPT_FOLLOWLOCATION</dt> 
<dd>Follow HTTP redirects. See <i><a href="/docs/linux/man/3-curlopt_followlocation/">CURLOPT_FOLLOWLOCATION</a>(3)</i></dd> 
<dt>CURLOPT_FORBID_REUSE</dt> 
<dd>Prevent subsequent connections from reusing this. See <i><a href="/docs/linux/man/3-curlopt_forbid_reuse/">CURLOPT_FORBID_REUSE</a>(3)</i></dd> 
<dt>CURLOPT_FRESH_CONNECT</dt> 
<dd>Use a new connection. <i><a href="/docs/linux/man/3-curlopt_fresh_connect/">CURLOPT_FRESH_CONNECT</a>(3)</i></dd> 
<dt>CURLOPT_FTPPORT</dt> 
<dd>Use active FTP. See <i><a href="/docs/linux/man/3-curlopt_ftpport/">CURLOPT_FTPPORT</a>(3)</i></dd> 
<dt>CURLOPT_FTPSSLAUTH</dt> 
<dd>Control how to do TLS. See <i><a href="/docs/linux/man/3-curlopt_ftpsslauth/">CURLOPT_FTPSSLAUTH</a>(3)</i></dd> 
<dt>CURLOPT_FTP_ACCOUNT</dt> 
<dd>Send ACCT command. See <i><a href="/docs/linux/man/3-curlopt_ftp_account/">CURLOPT_FTP_ACCOUNT</a>(3)</i></dd> 
<dt>CURLOPT_FTP_ALTERNATIVE_TO_USER</dt> 
<dd>Alternative to USER. See <i><a href="/docs/linux/man/3-curlopt_ftp_alternative_to_user/">CURLOPT_FTP_ALTERNATIVE_TO_USER</a>(3)</i></dd> 
<dt>CURLOPT_FTP_CREATE_MISSING_DIRS</dt> 
<dd>Create missing directories on the remote server. See <i><a href="/docs/linux/man/3-curlopt_ftp_create_missing_dirs/">CURLOPT_FTP_CREATE_MISSING_DIRS</a>(3)</i></dd> 
<dt>CURLOPT_FTP_FILEMETHOD</dt> 
<dd>Specify how to reach files. See <i><a href="/docs/linux/man/3-curlopt_ftp_filemethod/">CURLOPT_FTP_FILEMETHOD</a>(3)</i></dd> 
<dt>CURLOPT_FTP_SKIP_PASV_IP</dt> 
<dd>Ignore the IP address in the PASV response. See <i><a href="/docs/linux/man/3-curlopt_ftp_skip_pasv_ip/">CURLOPT_FTP_SKIP_PASV_IP</a>(3)</i></dd> 
<dt>CURLOPT_FTP_SSL_CCC</dt> 
<dd>Back to non-TLS again after authentication. See <i><a href="/docs/linux/man/3-curlopt_ftp_ssl_ccc/">CURLOPT_FTP_SSL_CCC</a>(3)</i></dd> 
<dt>CURLOPT_FTP_USE_EPRT</dt> 
<dd>Use EPRT. See <i><a href="/docs/linux/man/3-curlopt_ftp_use_eprt/">CURLOPT_FTP_USE_EPRT</a>(3)</i></dd> 
<dt>CURLOPT_FTP_USE_EPSV</dt> 
<dd>Use EPSV. See <i><a href="/docs/linux/man/3-curlopt_ftp_use_epsv/">CURLOPT_FTP_USE_EPSV</a>(3)</i></dd> 
<dt>CURLOPT_FTP_USE_PRET</dt> 
<dd>Use PRET. See <i><a href="/docs/linux/man/3-curlopt_ftp_use_pret/">CURLOPT_FTP_USE_PRET</a>(3)</i></dd> 
<dt>CURLOPT_GSSAPI_DELEGATION</dt> 
<dd>Disable GSS-API delegation. See <i><a href="/docs/linux/man/3-curlopt_gssapi_delegation/">CURLOPT_GSSAPI_DELEGATION</a>(3)</i></dd> 
<dt>CURLOPT_HAPPY_EYEBALLS_TIMEOUT_MS</dt> 
<dd>Timeout for happy eyeballs. See <i>CURLOPT_HAPPY_EYEBALLS_TIMEOUT_MS(3)</i></dd> 
<dt>CURLOPT_HAPROXYPROTOCOL</dt> 
<dd>Send an HAProxy PROXY protocol v1 header. See <i>CURLOPT_HAPROXYPROTOCOL(3)</i></dd> 
<dt>CURLOPT_HAPROXY_CLIENT_IP</dt> 
<dd>Spoof the client IP in an HAProxy PROXY protocol v1 header. See <i>CURLOPT_HAPROXY_CLIENT_IP(3)</i></dd> 
<dt>CURLOPT_HEADER</dt> 
<dd>Include the header in the body output. See <i><a href="/docs/linux/man/3-curlopt_header/">CURLOPT_HEADER</a>(3)</i></dd> 
<dt>CURLOPT_HEADERDATA</dt> 
<dd>Data pointer to pass to the header callback. See <i><a href="/docs/linux/man/3-curlopt_headerdata/">CURLOPT_HEADERDATA</a>(3)</i></dd> 
<dt>CURLOPT_HEADERFUNCTION</dt> 
<dd>Callback for writing received headers. See <i><a href="/docs/linux/man/3-curlopt_headerfunction/">CURLOPT_HEADERFUNCTION</a>(3)</i></dd> 
<dt>CURLOPT_HEADEROPT</dt> 
<dd>Control custom headers. See <i><a href="/docs/linux/man/3-curlopt_headeropt/">CURLOPT_HEADEROPT</a>(3)</i></dd> 
<dt>CURLOPT_HSTS</dt> 
<dd>Set HSTS cache file. See <i>CURLOPT_HSTS(3)</i></dd> 
<dt>CURLOPT_HSTSREADDATA</dt> 
<dd>Pass pointer to the HSTS read callback. See <i>CURLOPT_HSTSREADDATA(3)</i></dd> 
<dt>CURLOPT_HSTSREADFUNCTION</dt> 
<dd>Set HSTS read callback. See <i>CURLOPT_HSTSREADFUNCTION(3)</i></dd> 
<dt>CURLOPT_HSTSWRITEDATA</dt> 
<dd>Pass pointer to the HSTS write callback. See <i>CURLOPT_HSTSWRITEDATA(3)</i></dd> 
<dt>CURLOPT_HSTSWRITEFUNCTION</dt> 
<dd>Set HSTS write callback. See <i>CURLOPT_HSTSWRITEFUNCTION(3)</i></dd> 
<dt>CURLOPT_HSTS_CTRL</dt> 
<dd>Enable HSTS. See <i>CURLOPT_HSTS_CTRL(3)</i></dd> 
<dt>CURLOPT_HTTP09_ALLOWED</dt> 
<dd>Allow HTTP/0.9 responses. <i>CURLOPT_HTTP09_ALLOWED(3)</i></dd> 
<dt>CURLOPT_HTTP200ALIASES</dt> 
<dd>Alternative versions of 200 OK. See <i><a href="/docs/linux/man/3-curlopt_http200aliases/">CURLOPT_HTTP200ALIASES</a>(3)</i></dd> 
<dt>CURLOPT_HTTPAUTH</dt> 
<dd>HTTP server authentication methods. See <i><a href="/docs/linux/man/3-curlopt_httpauth/">CURLOPT_HTTPAUTH</a>(3)</i></dd> 
<dt>CURLOPT_HTTPGET</dt> 
<dd>Do an HTTP GET request. See <i><a href="/docs/linux/man/3-curlopt_httpget/">CURLOPT_HTTPGET</a>(3)</i></dd> 
<dt>CURLOPT_HTTPHEADER</dt> 
<dd>Custom HTTP headers. See <i><a href="/docs/linux/man/3-curlopt_httpheader/">CURLOPT_HTTPHEADER</a>(3)</i></dd> 
<dt>CURLOPT_HTTPPOST</dt> 
<dd><b>Deprecated option</b> Multipart formpost HTTP POST. See <i><a href="/docs/linux/man/3-curlopt_httppost/">CURLOPT_HTTPPOST</a>(3)</i></dd> 
<dt>CURLOPT_HTTPPROXYTUNNEL</dt> 
<dd>Tunnel through the HTTP proxy. <i><a href="/docs/linux/man/3-curlopt_httpproxytunnel/">CURLOPT_HTTPPROXYTUNNEL</a>(3)</i></dd> 
<dt>CURLOPT_HTTP_CONTENT_DECODING</dt> 
<dd>Disable Content decoding. See <i><a href="/docs/linux/man/3-curlopt_http_content_decoding/">CURLOPT_HTTP_CONTENT_DECODING</a>(3)</i></dd> 
<dt>CURLOPT_HTTP_TRANSFER_DECODING</dt> 
<dd>Disable Transfer decoding. See <i><a href="/docs/linux/man/3-curlopt_http_transfer_decoding/">CURLOPT_HTTP_TRANSFER_DECODING</a>(3)</i></dd> 
<dt>CURLOPT_HTTP_VERSION</dt> 
<dd>HTTP version to use. <i><a href="/docs/linux/man/3-curlopt_http_version/">CURLOPT_HTTP_VERSION</a>(3)</i></dd> 
<dt>CURLOPT_IGNORE_CONTENT_LENGTH</dt> 
<dd>Ignore Content-Length. See <i><a href="/docs/linux/man/3-curlopt_ignore_content_length/">CURLOPT_IGNORE_CONTENT_LENGTH</a>(3)</i></dd> 
<dt>CURLOPT_INFILESIZE</dt> 
<dd>Size of file to send. <i><a href="/docs/linux/man/3-curlopt_infilesize/">CURLOPT_INFILESIZE</a>(3)</i></dd> 
<dt>CURLOPT_INFILESIZE_LARGE</dt> 
<dd>Size of file to send. <i><a href="/docs/linux/man/3-curlopt_infilesize_large/">CURLOPT_INFILESIZE_LARGE</a>(3)</i></dd> 
<dt>CURLOPT_INTERFACE</dt> 
<dd>Bind connection locally to this. See <i><a href="/docs/linux/man/3-curlopt_interface/">CURLOPT_INTERFACE</a>(3)</i></dd> 
<dt>CURLOPT_INTERLEAVEDATA</dt> 
<dd>Data pointer to pass to the RTSP interleave callback. See <i><a href="/docs/linux/man/3-curlopt_interleavedata/">CURLOPT_INTERLEAVEDATA</a>(3)</i></dd> 
<dt>CURLOPT_INTERLEAVEFUNCTION</dt> 
<dd>Callback for RTSP interleaved data. See <i><a href="/docs/linux/man/3-curlopt_interleavefunction/">CURLOPT_INTERLEAVEFUNCTION</a>(3)</i></dd> 
<dt>CURLOPT_IOCTLDATA</dt> 
<dd><b>Deprecated option</b> Data pointer to pass to the I/O callback. See <i><a href="/docs/linux/man/3-curlopt_ioctldata/">CURLOPT_IOCTLDATA</a>(3)</i></dd> 
<dt>CURLOPT_IOCTLFUNCTION</dt> 
<dd><b>Deprecated option</b> Callback for I/O operations. See <i><a href="/docs/linux/man/3-curlopt_ioctlfunction/">CURLOPT_IOCTLFUNCTION</a>(3)</i></dd> 
<dt>CURLOPT_IPRESOLVE</dt> 
<dd>IP version to use. See <i><a href="/docs/linux/man/3-curlopt_ipresolve/">CURLOPT_IPRESOLVE</a>(3)</i></dd> 
<dt>CURLOPT_ISSUERCERT</dt> 
<dd>Issuer certificate. See <i><a href="/docs/linux/man/3-curlopt_issuercert/">CURLOPT_ISSUERCERT</a>(3)</i></dd> 
<dt>CURLOPT_ISSUERCERT_BLOB</dt> 
<dd>Issuer certificate memory buffer. See <i>CURLOPT_ISSUERCERT_BLOB(3)</i></dd> 
<dt>CURLOPT_KEEP_SENDING_ON_ERROR</dt> 
<dd>Keep sending on HTTP &gt;= 300 errors. <i>CURLOPT_KEEP_SENDING_ON_ERROR(3)</i></dd> 
<dt>CURLOPT_KEYPASSWD</dt> 
<dd>Client key password. See <i><a href="/docs/linux/man/3-curlopt_keypasswd/">CURLOPT_KEYPASSWD</a>(3)</i></dd> 
<dt>CURLOPT_KRBLEVEL</dt> 
<dd><b>OBSOLETE</b>. Kerberos security level. See <i><a href="/docs/linux/man/3-curlopt_krblevel/">CURLOPT_KRBLEVEL</a>(3)</i></dd> 
<dt>CURLOPT_LOCALPORT</dt> 
<dd>Bind connection locally to this port. See <i><a href="/docs/linux/man/3-curlopt_localport/">CURLOPT_LOCALPORT</a>(3)</i></dd> 
<dt>CURLOPT_LOCALPORTRANGE</dt> 
<dd>Bind connection locally to port range. See <i><a href="/docs/linux/man/3-curlopt_localportrange/">CURLOPT_LOCALPORTRANGE</a>(3)</i></dd> 
<dt>CURLOPT_LOGIN_OPTIONS</dt> 
<dd>Login options. See <i><a href="/docs/linux/man/3-curlopt_login_options/">CURLOPT_LOGIN_OPTIONS</a>(3)</i></dd> 
<dt>CURLOPT_LOW_SPEED_LIMIT</dt> 
<dd>Low speed limit to abort transfer. See <i><a href="/docs/linux/man/3-curlopt_low_speed_limit/">CURLOPT_LOW_SPEED_LIMIT</a>(3)</i></dd> 
<dt>CURLOPT_LOW_SPEED_TIME</dt> 
<dd>Time to be below the speed to trigger low speed abort. See <i><a href="/docs/linux/man/3-curlopt_low_speed_time/">CURLOPT_LOW_SPEED_TIME</a>(3)</i></dd> 
<dt>CURLOPT_MAIL_AUTH</dt> 
<dd>Authentication address. See <i><a href="/docs/linux/man/3-curlopt_mail_auth/">CURLOPT_MAIL_AUTH</a>(3)</i></dd> 
<dt>CURLOPT_MAIL_FROM</dt> 
<dd>Address of the sender. See <i><a href="/docs/linux/man/3-curlopt_mail_from/">CURLOPT_MAIL_FROM</a>(3)</i></dd> 
<dt>CURLOPT_MAIL_RCPT</dt> 
<dd>Address of the recipients. See <i><a href="/docs/linux/man/3-curlopt_mail_rcpt/">CURLOPT_MAIL_RCPT</a>(3)</i></dd> 
<dt>CURLOPT_MAIL_RCPT_ALLOWFAILS</dt> 
<dd>Allow RCPT TO command to fail for some recipients. See <i>CURLOPT_MAIL_RCPT_ALLOWFAILS(3)</i></dd> 
<dt>CURLOPT_MAXAGE_CONN</dt> 
<dd>Limit the age (idle time) of connections for reuse. See <i>CURLOPT_MAXAGE_CONN(3)</i></dd> 
<dt>CURLOPT_MAXCONNECTS</dt> 
<dd>Maximum number of connections in the connection pool. See <i><a href="/docs/linux/man/3-curlopt_maxconnects/">CURLOPT_MAXCONNECTS</a>(3)</i></dd> 
<dt>CURLOPT_MAXFILESIZE</dt> 
<dd>Maximum file size to get. See <i><a href="/docs/linux/man/3-curlopt_maxfilesize/">CURLOPT_MAXFILESIZE</a>(3)</i></dd> 
<dt>CURLOPT_MAXFILESIZE_LARGE</dt> 
<dd>Maximum file size to get. See <i><a href="/docs/linux/man/3-curlopt_maxfilesize_large/">CURLOPT_MAXFILESIZE_LARGE</a>(3)</i></dd> 
<dt>CURLOPT_MAXLIFETIME_CONN</dt> 
<dd>Limit the age (since creation) of connections for reuse. See <i>CURLOPT_MAXLIFETIME_CONN(3)</i></dd> 
<dt>CURLOPT_MAXREDIRS</dt> 
<dd>Maximum number of redirects to follow. See <i><a href="/docs/linux/man/3-curlopt_maxredirs/">CURLOPT_MAXREDIRS</a>(3)</i></dd> 
<dt>CURLOPT_MAX_RECV_SPEED_LARGE</dt> 
<dd>Cap the download speed to this. See <i><a href="/docs/linux/man/3-curlopt_max_recv_speed_large/">CURLOPT_MAX_RECV_SPEED_LARGE</a>(3)</i></dd> 
<dt>CURLOPT_MAX_SEND_SPEED_LARGE</dt> 
<dd>Cap the upload speed to this. See <i><a href="/docs/linux/man/3-curlopt_max_send_speed_large/">CURLOPT_MAX_SEND_SPEED_LARGE</a>(3)</i></dd> 
<dt>CURLOPT_MIMEPOST</dt> 
<dd>Post/send MIME data. See <i>CURLOPT_MIMEPOST(3)</i></dd> 
<dt>CURLOPT_MIME_OPTIONS</dt> 
<dd>Set MIME option flags. See <i>CURLOPT_MIME_OPTIONS(3)</i></dd> 
<dt>CURLOPT_NETRC</dt> 
<dd>Enable .netrc parsing. See <i><a href="/docs/linux/man/3-curlopt_netrc/">CURLOPT_NETRC</a>(3)</i></dd> 
<dt>CURLOPT_NETRC_FILE</dt> 
<dd>.netrc filename. See <i><a href="/docs/linux/man/3-curlopt_netrc_file/">CURLOPT_NETRC_FILE</a>(3)</i></dd> 
<dt>CURLOPT_NEW_DIRECTORY_PERMS</dt> 
<dd>Mode for creating new remote directories. See <i><a href="/docs/linux/man/3-curlopt_new_directory_perms/">CURLOPT_NEW_DIRECTORY_PERMS</a>(3)</i></dd> 
<dt>CURLOPT_NEW_FILE_PERMS</dt> 
<dd>Mode for creating new remote files. See <i><a href="/docs/linux/man/3-curlopt_new_file_perms/">CURLOPT_NEW_FILE_PERMS</a>(3)</i></dd> 
<dt>CURLOPT_NOBODY</dt> 
<dd>Do not get the body contents. See <i><a href="/docs/linux/man/3-curlopt_nobody/">CURLOPT_NOBODY</a>(3)</i></dd> 
<dt>CURLOPT_NOPROGRESS</dt> 
<dd>Shut off the progress meter. See <i><a href="/docs/linux/man/3-curlopt_noprogress/">CURLOPT_NOPROGRESS</a>(3)</i></dd> 
<dt>CURLOPT_NOPROXY</dt> 
<dd>Filter out hosts from proxy use. <i><a href="/docs/linux/man/3-curlopt_noproxy/">CURLOPT_NOPROXY</a>(3)</i></dd> 
<dt>CURLOPT_NOSIGNAL</dt> 
<dd>Do not install signal handlers. See <i><a href="/docs/linux/man/3-curlopt_nosignal/">CURLOPT_NOSIGNAL</a>(3)</i></dd> 
<dt>CURLOPT_OPENSOCKETDATA</dt> 
<dd>Data pointer to pass to the open socket callback. See <i><a href="/docs/linux/man/3-curlopt_opensocketdata/">CURLOPT_OPENSOCKETDATA</a>(3)</i></dd> 
<dt>CURLOPT_OPENSOCKETFUNCTION</dt> 
<dd>Callback for socket creation. See <i><a href="/docs/linux/man/3-curlopt_opensocketfunction/">CURLOPT_OPENSOCKETFUNCTION</a>(3)</i></dd> 
<dt>CURLOPT_PASSWORD</dt> 
<dd>Password. See <i><a href="/docs/linux/man/3-curlopt_password/">CURLOPT_PASSWORD</a>(3)</i></dd> 
<dt>CURLOPT_PATH_AS_IS</dt> 
<dd>Disable squashing /../ and /./ sequences in the path. See <i>CURLOPT_PATH_AS_IS(3)</i></dd> 
<dt>CURLOPT_PINNEDPUBLICKEY</dt> 
<dd>Set pinned SSL public key . See <i><a href="/docs/linux/man/3-curlopt_pinnedpublickey/">CURLOPT_PINNEDPUBLICKEY</a>(3)</i></dd> 
<dt>CURLOPT_PIPEWAIT</dt> 
<dd>Wait on connection to pipeline on it. See <i>CURLOPT_PIPEWAIT(3)</i></dd> 
<dt>CURLOPT_PORT</dt> 
<dd>Port number to connect to. See <i><a href="/docs/linux/man/3-curlopt_port/">CURLOPT_PORT</a>(3)</i></dd> 
<dt>CURLOPT_POST</dt> 
<dd>Make an HTTP POST. See <i><a href="/docs/linux/man/3-curlopt_post/">CURLOPT_POST</a>(3)</i></dd> 
<dt>CURLOPT_POSTFIELDS</dt> 
<dd>Send a POST with this data - does not copy it. See <i><a href="/docs/linux/man/3-curlopt_postfields/">CURLOPT_POSTFIELDS</a>(3)</i></dd> 
<dt>CURLOPT_POSTFIELDSIZE</dt> 
<dd>The POST data is this big. See <i><a href="/docs/linux/man/3-curlopt_postfieldsize/">CURLOPT_POSTFIELDSIZE</a>(3)</i></dd> 
<dt>CURLOPT_POSTFIELDSIZE_LARGE</dt> 
<dd>The POST data is this big. See <i><a href="/docs/linux/man/3-curlopt_postfieldsize_large/">CURLOPT_POSTFIELDSIZE_LARGE</a>(3)</i></dd> 
<dt>CURLOPT_POSTQUOTE</dt> 
<dd>Commands to run after transfer. See <i><a href="/docs/linux/man/3-curlopt_postquote/">CURLOPT_POSTQUOTE</a>(3)</i></dd> 
<dt>CURLOPT_POSTREDIR</dt> 
<dd>How to act on redirects after POST. See <i><a href="/docs/linux/man/3-curlopt_postredir/">CURLOPT_POSTREDIR</a>(3)</i></dd> 
<dt>CURLOPT_PREQUOTE</dt> 
<dd>Commands to run immediately before transfer. See <i><a href="/docs/linux/man/3-curlopt_prequote/">CURLOPT_PREQUOTE</a>(3)</i></dd> 
<dt>CURLOPT_PREREQDATA</dt> 
<dd>Data pointer to pass to the CURLOPT_PREREQFUNCTION callback. See <i>CURLOPT_PREREQDATA(3)</i></dd> 
<dt>CURLOPT_PREREQFUNCTION</dt> 
<dd>Callback to be called after a connection is established but before a request is made on that connection. See <i>CURLOPT_PREREQFUNCTION(3)</i></dd> 
<dt>CURLOPT_PRE_PROXY</dt> 
<dd>Socks proxy to use. See <i>CURLOPT_PRE_PROXY(3)</i></dd> 
<dt>CURLOPT_PRIVATE</dt> 
<dd>Private pointer to store. See <i><a href="/docs/linux/man/3-curlopt_private/">CURLOPT_PRIVATE</a>(3)</i></dd> 
<dt>CURLOPT_PROGRESSDATA</dt> 
<dd>Data pointer to pass to the progress meter callback. See <i><a href="/docs/linux/man/3-curlopt_progressdata/">CURLOPT_PROGRESSDATA</a>(3)</i></dd> 
<dt>CURLOPT_PROGRESSFUNCTION</dt> 
<dd><b>OBSOLETE</b> callback for progress meter. See <i><a href="/docs/linux/man/3-curlopt_progressfunction/">CURLOPT_PROGRESSFUNCTION</a>(3)</i></dd> 
<dt>CURLOPT_PROTOCOLS</dt> 
<dd><b>Deprecated option</b> Allowed protocols. See <i><a href="/docs/linux/man/3-curlopt_protocols/">CURLOPT_PROTOCOLS</a>(3)</i></dd> 
<dt>CURLOPT_PROTOCOLS_STR</dt> 
<dd>Allowed protocols. See <i>CURLOPT_PROTOCOLS_STR(3)</i></dd> 
<dt>CURLOPT_PROXY</dt> 
<dd>Proxy to use. See <i><a href="/docs/linux/man/3-curlopt_proxy/">CURLOPT_PROXY</a>(3)</i></dd> 
<dt>CURLOPT_PROXYAUTH</dt> 
<dd>HTTP proxy authentication methods. See <i><a href="/docs/linux/man/3-curlopt_proxyauth/">CURLOPT_PROXYAUTH</a>(3)</i></dd> 
<dt>CURLOPT_PROXYHEADER</dt> 
<dd>Custom HTTP headers sent to proxy. See <i><a href="/docs/linux/man/3-curlopt_proxyheader/">CURLOPT_PROXYHEADER</a>(3)</i></dd> 
<dt>CURLOPT_PROXYPASSWORD</dt> 
<dd>Proxy password. See <i><a href="/docs/linux/man/3-curlopt_proxypassword/">CURLOPT_PROXYPASSWORD</a>(3)</i></dd> 
<dt>CURLOPT_PROXYPORT</dt> 
<dd>Proxy port to use. See <i><a href="/docs/linux/man/3-curlopt_proxyport/">CURLOPT_PROXYPORT</a>(3)</i></dd> 
<dt>CURLOPT_PROXYTYPE</dt> 
<dd>Proxy type. See <i><a href="/docs/linux/man/3-curlopt_proxytype/">CURLOPT_PROXYTYPE</a>(3)</i></dd> 
<dt>CURLOPT_PROXYUSERNAME</dt> 
<dd>Proxy username. See <i><a href="/docs/linux/man/3-curlopt_proxyusername/">CURLOPT_PROXYUSERNAME</a>(3)</i></dd> 
<dt>CURLOPT_PROXYUSERPWD</dt> 
<dd>Proxy username and password. See <i><a href="/docs/linux/man/3-curlopt_proxyuserpwd/">CURLOPT_PROXYUSERPWD</a>(3)</i></dd> 
<dt>CURLOPT_PROXY_CAINFO</dt> 
<dd>Proxy CA cert bundle. See <i>CURLOPT_PROXY_CAINFO(3)</i></dd> 
<dt>CURLOPT_PROXY_CAINFO_BLOB</dt> 
<dd>Proxy CA cert bundle memory buffer. See <i>CURLOPT_PROXY_CAINFO_BLOB(3)</i></dd> 
<dt>CURLOPT_PROXY_CAPATH</dt> 
<dd>Path to proxy CA cert bundle. See <i>CURLOPT_PROXY_CAPATH(3)</i></dd> 
<dt>CURLOPT_PROXY_CRLFILE</dt> 
<dd>Proxy Certificate Revocation List. See <i>CURLOPT_PROXY_CRLFILE(3)</i></dd> 
<dt>CURLOPT_PROXY_ISSUERCERT</dt> 
<dd>Proxy issuer certificate. See <i>CURLOPT_PROXY_ISSUERCERT(3)</i></dd> 
<dt>CURLOPT_PROXY_ISSUERCERT_BLOB</dt> 
<dd>Proxy issuer certificate memory buffer. See <i>CURLOPT_PROXY_ISSUERCERT_BLOB(3)</i></dd> 
<dt>CURLOPT_PROXY_KEYPASSWD</dt> 
<dd>Proxy client key password. See <i>CURLOPT_PROXY_KEYPASSWD(3)</i></dd> 
<dt>CURLOPT_PROXY_PINNEDPUBLICKEY</dt> 
<dd>Set the proxy's pinned SSL public key. See <i>CURLOPT_PROXY_PINNEDPUBLICKEY(3)</i></dd> 
<dt>CURLOPT_PROXY_SERVICE_NAME</dt> 
<dd>Proxy authentication service name. <i>CURLOPT_PROXY_SERVICE_NAME(3)</i></dd> 
<dt>CURLOPT_PROXY_SSLCERT</dt> 
<dd>Proxy client cert. See <i>CURLOPT_PROXY_SSLCERT(3)</i></dd> 
<dt>CURLOPT_PROXY_SSLCERTTYPE</dt> 
<dd>Proxy client cert type. See <i>CURLOPT_PROXY_SSLCERTTYPE(3)</i></dd> 
<dt>CURLOPT_PROXY_SSLCERT_BLOB</dt> 
<dd>Proxy client cert memory buffer. See <i>CURLOPT_PROXY_SSLCERT_BLOB(3)</i></dd> 
<dt>CURLOPT_PROXY_SSLKEY</dt> 
<dd>Proxy client key. See <i>CURLOPT_PROXY_SSLKEY(3)</i></dd> 
<dt>CURLOPT_PROXY_SSLKEYTYPE</dt> 
<dd>Proxy client key type. See <i>CURLOPT_PROXY_SSLKEYTYPE(3)</i></dd> 
<dt>CURLOPT_PROXY_SSLKEY_BLOB</dt> 
<dd>Proxy client key. See <i>CURLOPT_PROXY_SSLKEY_BLOB(3)</i></dd> 
<dt>CURLOPT_PROXY_SSLVERSION</dt> 
<dd>Proxy SSL version to use. See <i>CURLOPT_PROXY_SSLVERSION(3)</i></dd> 
<dt>CURLOPT_PROXY_SSL_CIPHER_LIST</dt> 
<dd>Proxy ciphers to use. See <i>CURLOPT_PROXY_SSL_CIPHER_LIST(3)</i></dd> 
<dt>CURLOPT_PROXY_SSL_OPTIONS</dt> 
<dd>Control proxy SSL behavior. See <i>CURLOPT_PROXY_SSL_OPTIONS(3)</i></dd> 
<dt>CURLOPT_PROXY_SSL_VERIFYHOST</dt> 
<dd>Verify the hostname in the proxy SSL certificate. See <i>CURLOPT_PROXY_SSL_VERIFYHOST(3)</i></dd> 
<dt>CURLOPT_PROXY_SSL_VERIFYPEER</dt> 
<dd>Verify the proxy SSL certificate. See <i>CURLOPT_PROXY_SSL_VERIFYPEER(3)</i></dd> 
<dt>CURLOPT_PROXY_TLS13_CIPHERS</dt> 
<dd>Proxy TLS 1.3 cipher suites to use. See <i>CURLOPT_PROXY_TLS13_CIPHERS(3)</i></dd> 
<dt>CURLOPT_PROXY_TLSAUTH_PASSWORD</dt> 
<dd>Proxy TLS authentication password. See <i>CURLOPT_PROXY_TLSAUTH_PASSWORD(3)</i></dd> 
<dt>CURLOPT_PROXY_TLSAUTH_TYPE</dt> 
<dd>Proxy TLS authentication methods. See <i>CURLOPT_PROXY_TLSAUTH_TYPE(3)</i></dd> 
<dt>CURLOPT_PROXY_TLSAUTH_USERNAME</dt> 
<dd>Proxy TLS authentication username. See <i>CURLOPT_PROXY_TLSAUTH_USERNAME(3)</i></dd> 
<dt>CURLOPT_PROXY_TRANSFER_MODE</dt> 
<dd>Add transfer mode to URL over proxy. See <i><a href="/docs/linux/man/3-curlopt_proxy_transfer_mode/">CURLOPT_PROXY_TRANSFER_MODE</a>(3)</i></dd> 
<dt>CURLOPT_PUT</dt> 
<dd><b>Deprecated option</b> Issue an HTTP PUT request. See <i><a href="/docs/linux/man/3-curlopt_put/">CURLOPT_PUT</a>(3)</i></dd> 
<dt>CURLOPT_QUICK_EXIT</dt> 
<dd>To be set by toplevel tools like &quot;curl&quot; to skip lengthy cleanups when they are about to call exit() anyway. See <i>CURLOPT_QUICK_EXIT(3)</i></dd> 
<dt>CURLOPT_QUOTE</dt> 
<dd>Commands to run before transfer. See <i><a href="/docs/linux/man/3-curlopt_quote/">CURLOPT_QUOTE</a>(3)</i></dd> 
<dt>CURLOPT_RANDOM_FILE</dt> 
<dd><b>OBSOLETE</b> Provide source for entropy random data. See <i><a href="/docs/linux/man/3-curlopt_random_file/">CURLOPT_RANDOM_FILE</a>(3)</i></dd> 
<dt>CURLOPT_RANGE</dt> 
<dd>Range requests. See <i><a href="/docs/linux/man/3-curlopt_range/">CURLOPT_RANGE</a>(3)</i></dd> 
<dt>CURLOPT_READDATA</dt> 
<dd>Data pointer to pass to the read callback. See <i><a href="/docs/linux/man/3-curlopt_readdata/">CURLOPT_READDATA</a>(3)</i></dd> 
<dt>CURLOPT_READFUNCTION</dt> 
<dd>Callback for reading data. See <i><a href="/docs/linux/man/3-curlopt_readfunction/">CURLOPT_READFUNCTION</a>(3)</i></dd> 
<dt>CURLOPT_REDIR_PROTOCOLS</dt> 
<dd><b>Deprecated option</b> Protocols to allow redirects to. See <i><a href="/docs/linux/man/3-curlopt_redir_protocols/">CURLOPT_REDIR_PROTOCOLS</a>(3)</i></dd> 
<dt>CURLOPT_REDIR_PROTOCOLS_STR</dt> 
<dd>Protocols to allow redirects to. See <i>CURLOPT_REDIR_PROTOCOLS_STR(3)</i></dd> 
<dt>CURLOPT_REFERER</dt> 
<dd>Referer: header. See <i><a href="/docs/linux/man/3-curlopt_referer/">CURLOPT_REFERER</a>(3)</i></dd> 
<dt>CURLOPT_REQUEST_TARGET</dt> 
<dd>Set the request target. <i>CURLOPT_REQUEST_TARGET(3)</i></dd> 
<dt>CURLOPT_RESOLVE</dt> 
<dd>Provide fixed/fake name resolves. See <i><a href="/docs/linux/man/3-curlopt_resolve/">CURLOPT_RESOLVE</a>(3)</i></dd> 
<dt>CURLOPT_RESOLVER_START_DATA</dt> 
<dd>Data pointer to pass to resolver start callback. See <i>CURLOPT_RESOLVER_START_DATA(3)</i></dd> 
<dt>CURLOPT_RESOLVER_START_FUNCTION</dt> 
<dd>Callback to be called before a new resolve request is started. See <i>CURLOPT_RESOLVER_START_FUNCTION(3)</i></dd> 
<dt>CURLOPT_RESUME_FROM</dt> 
<dd>Resume a transfer. See <i><a href="/docs/linux/man/3-curlopt_resume_from/">CURLOPT_RESUME_FROM</a>(3)</i></dd> 
<dt>CURLOPT_RESUME_FROM_LARGE</dt> 
<dd>Resume a transfer. See <i><a href="/docs/linux/man/3-curlopt_resume_from_large/">CURLOPT_RESUME_FROM_LARGE</a>(3)</i></dd> 
<dt>CURLOPT_RTSP_CLIENT_CSEQ</dt> 
<dd>Client CSEQ number. See <i><a href="/docs/linux/man/3-curlopt_rtsp_client_cseq/">CURLOPT_RTSP_CLIENT_CSEQ</a>(3)</i></dd> 
<dt>CURLOPT_RTSP_REQUEST</dt> 
<dd>RTSP request. See <i><a href="/docs/linux/man/3-curlopt_rtsp_request/">CURLOPT_RTSP_REQUEST</a>(3)</i></dd> 
<dt>CURLOPT_RTSP_SERVER_CSEQ</dt> 
<dd>CSEQ number for RTSP Server-&gt;Client request. See <i><a href="/docs/linux/man/3-curlopt_rtsp_server_cseq/">CURLOPT_RTSP_SERVER_CSEQ</a>(3)</i></dd> 
<dt>CURLOPT_RTSP_SESSION_ID</dt> 
<dd>RTSP session-id. See <i><a href="/docs/linux/man/3-curlopt_rtsp_session_id/">CURLOPT_RTSP_SESSION_ID</a>(3)</i></dd> 
<dt>CURLOPT_RTSP_STREAM_URI</dt> 
<dd>RTSP stream URI. See <i><a href="/docs/linux/man/3-curlopt_rtsp_stream_uri/">CURLOPT_RTSP_STREAM_URI</a>(3)</i></dd> 
<dt>CURLOPT_RTSP_TRANSPORT</dt> 
<dd>RTSP Transport: header. See <i><a href="/docs/linux/man/3-curlopt_rtsp_transport/">CURLOPT_RTSP_TRANSPORT</a>(3)</i></dd> 
<dt>CURLOPT_SASL_AUTHZID</dt> 
<dd>SASL authorization identity (identity to act as). See <i>CURLOPT_SASL_AUTHZID(3)</i></dd> 
<dt>CURLOPT_SASL_IR</dt> 
<dd>Enable SASL initial response. See <i><a href="/docs/linux/man/3-curlopt_sasl_ir/">CURLOPT_SASL_IR</a>(3)</i></dd> 
<dt>CURLOPT_SEEKDATA</dt> 
<dd>Data pointer to pass to the seek callback. See <i><a href="/docs/linux/man/3-curlopt_seekdata/">CURLOPT_SEEKDATA</a>(3)</i></dd> 
<dt>CURLOPT_SEEKFUNCTION</dt> 
<dd>Callback for seek operations. See <i><a href="/docs/linux/man/3-curlopt_seekfunction/">CURLOPT_SEEKFUNCTION</a>(3)</i></dd> 
<dt>CURLOPT_SERVER_RESPONSE_TIMEOUT</dt> 
<dd>Timeout for server responses. See <i>CURLOPT_SERVER_RESPONSE_TIMEOUT(3)</i></dd> 
<dt>CURLOPT_SERVER_RESPONSE_TIMEOUT_MS</dt> 
<dd>Timeout for server responses. See <i>CURLOPT_SERVER_RESPONSE_TIMEOUT_MS(3)</i></dd> 
<dt>CURLOPT_SERVICE_NAME</dt> 
<dd>Authentication service name. <i>CURLOPT_SERVICE_NAME(3)</i></dd> 
<dt>CURLOPT_SHARE</dt> 
<dd>Share object to use. See <i><a href="/docs/linux/man/3-curlopt_share/">CURLOPT_SHARE</a>(3)</i></dd> 
<dt>CURLOPT_SOCKOPTDATA</dt> 
<dd>Data pointer to pass to the sockopt callback. See <i><a href="/docs/linux/man/3-curlopt_sockoptdata/">CURLOPT_SOCKOPTDATA</a>(3)</i></dd> 
<dt>CURLOPT_SOCKOPTFUNCTION</dt> 
<dd>Callback for sockopt operations. See <i><a href="/docs/linux/man/3-curlopt_sockoptfunction/">CURLOPT_SOCKOPTFUNCTION</a>(3)</i></dd> 
<dt>CURLOPT_SOCKS5_AUTH</dt> 
<dd>Socks5 authentication methods. See <i>CURLOPT_SOCKS5_AUTH(3)</i></dd> 
<dt>CURLOPT_SOCKS5_GSSAPI_NEC</dt> 
<dd>Socks5 GSSAPI NEC mode. See <i><a href="/docs/linux/man/3-curlopt_socks5_gssapi_nec/">CURLOPT_SOCKS5_GSSAPI_NEC</a>(3)</i></dd> 
<dt>CURLOPT_SOCKS5_GSSAPI_SERVICE</dt> 
<dd><b>Deprecated option</b> Socks5 GSSAPI service name. See <i><a href="/docs/linux/man/3-curlopt_socks5_gssapi_service/">CURLOPT_SOCKS5_GSSAPI_SERVICE</a>(3)</i></dd> 
<dt>CURLOPT_SSH_AUTH_TYPES</dt> 
<dd>SSH authentication types. See <i><a href="/docs/linux/man/3-curlopt_ssh_auth_types/">CURLOPT_SSH_AUTH_TYPES</a>(3)</i></dd> 
<dt>CURLOPT_SSH_COMPRESSION</dt> 
<dd>Enable SSH compression. See <i>CURLOPT_SSH_COMPRESSION(3)</i></dd> 
<dt>CURLOPT_SSH_HOSTKEYDATA</dt> 
<dd>Custom pointer to pass to ssh host key callback. See <i>CURLOPT_SSH_HOSTKEYDATA(3)</i></dd> 
<dt>CURLOPT_SSH_HOSTKEYFUNCTION</dt> 
<dd>Callback for checking host key handling. See <i>CURLOPT_SSH_HOSTKEYFUNCTION(3)</i></dd> 
<dt>CURLOPT_SSH_HOST_PUBLIC_KEY_MD5</dt> 
<dd>MD5 of host's public key. See <i><a href="/docs/linux/man/3-curlopt_ssh_host_public_key_md5/">CURLOPT_SSH_HOST_PUBLIC_KEY_MD5</a>(3)</i></dd> 
<dt>CURLOPT_SSH_HOST_PUBLIC_KEY_SHA256</dt> 
<dd>SHA256 of host's public key. See <i>CURLOPT_SSH_HOST_PUBLIC_KEY_SHA256(3)</i></dd> 
<dt>CURLOPT_SSH_KEYDATA</dt> 
<dd>Custom pointer to pass to ssh key callback. See <i><a href="/docs/linux/man/3-curlopt_ssh_keydata/">CURLOPT_SSH_KEYDATA</a>(3)</i></dd> 
<dt>CURLOPT_SSH_KEYFUNCTION</dt> 
<dd>Callback for known hosts handling. See <i><a href="/docs/linux/man/3-curlopt_ssh_keyfunction/">CURLOPT_SSH_KEYFUNCTION</a>(3)</i></dd> 
<dt>CURLOPT_SSH_KNOWNHOSTS</dt> 
<dd>Filename with known hosts. See <i><a href="/docs/linux/man/3-curlopt_ssh_knownhosts/">CURLOPT_SSH_KNOWNHOSTS</a>(3)</i></dd> 
<dt>CURLOPT_SSH_PRIVATE_KEYFILE</dt> 
<dd>Filename of the private key. See <i><a href="/docs/linux/man/3-curlopt_ssh_private_keyfile/">CURLOPT_SSH_PRIVATE_KEYFILE</a>(3)</i></dd> 
<dt>CURLOPT_SSH_PUBLIC_KEYFILE</dt> 
<dd>Filename of the public key. See <i><a href="/docs/linux/man/3-curlopt_ssh_public_keyfile/">CURLOPT_SSH_PUBLIC_KEYFILE</a>(3)</i></dd> 
<dt>CURLOPT_SSLCERT</dt> 
<dd>Client cert. See <i><a href="/docs/linux/man/3-curlopt_sslcert/">CURLOPT_SSLCERT</a>(3)</i></dd> 
<dt>CURLOPT_SSLCERTTYPE</dt> 
<dd>Client cert type. See <i><a href="/docs/linux/man/3-curlopt_sslcerttype/">CURLOPT_SSLCERTTYPE</a>(3)</i></dd> 
<dt>CURLOPT_SSLCERT_BLOB</dt> 
<dd>Client cert memory buffer. See <i>CURLOPT_SSLCERT_BLOB(3)</i></dd> 
<dt>CURLOPT_SSLENGINE</dt> 
<dd>Use identifier with SSL engine. See <i><a href="/docs/linux/man/3-curlopt_sslengine/">CURLOPT_SSLENGINE</a>(3)</i></dd> 
<dt>CURLOPT_SSLENGINE_DEFAULT</dt> 
<dd>Default SSL engine. See <i><a href="/docs/linux/man/3-curlopt_sslengine_default/">CURLOPT_SSLENGINE_DEFAULT</a>(3)</i></dd> 
<dt>CURLOPT_SSLKEY</dt> 
<dd>Client key. See <i><a href="/docs/linux/man/3-curlopt_sslkey/">CURLOPT_SSLKEY</a>(3)</i></dd> 
<dt>CURLOPT_SSLKEYTYPE</dt> 
<dd>Client key type. See <i><a href="/docs/linux/man/3-curlopt_sslkeytype/">CURLOPT_SSLKEYTYPE</a>(3)</i></dd> 
<dt>CURLOPT_SSLKEY_BLOB</dt> 
<dd>Client key memory buffer. See <i>CURLOPT_SSLKEY_BLOB(3)</i></dd> 
<dt>CURLOPT_SSLVERSION</dt> 
<dd>SSL version to use. See <i><a href="/docs/linux/man/3-curlopt_sslversion/">CURLOPT_SSLVERSION</a>(3)</i></dd> 
<dt>CURLOPT_SSL_CIPHER_LIST</dt> 
<dd>Ciphers to use. See <i><a href="/docs/linux/man/3-curlopt_ssl_cipher_list/">CURLOPT_SSL_CIPHER_LIST</a>(3)</i></dd> 
<dt>CURLOPT_SSL_CTX_DATA</dt> 
<dd>Data pointer to pass to the SSL context callback. See <i><a href="/docs/linux/man/3-curlopt_ssl_ctx_data/">CURLOPT_SSL_CTX_DATA</a>(3)</i></dd> 
<dt>CURLOPT_SSL_CTX_FUNCTION</dt> 
<dd>Callback for SSL context logic. See <i><a href="/docs/linux/man/3-curlopt_ssl_ctx_function/">CURLOPT_SSL_CTX_FUNCTION</a>(3)</i></dd> 
<dt>CURLOPT_SSL_EC_CURVES</dt> 
<dd>Set key exchange curves. See <i>CURLOPT_SSL_EC_CURVES(3)</i></dd> 
<dt>CURLOPT_SSL_ENABLE_ALPN</dt> 
<dd>Enable use of ALPN. See <i><a href="/docs/linux/man/3-curlopt_ssl_enable_alpn/">CURLOPT_SSL_ENABLE_ALPN</a>(3)</i></dd> 
<dt>CURLOPT_SSL_ENABLE_NPN</dt> 
<dd><b>OBSOLETE</b> Enable use of NPN. See <i><a href="/docs/linux/man/3-curlopt_ssl_enable_npn/">CURLOPT_SSL_ENABLE_NPN</a>(3)</i></dd> 
<dt>CURLOPT_SSL_FALSESTART</dt> 
<dd><b>Deprecated option</b> Enable TLS False Start. See <i>CURLOPT_SSL_FALSESTART(3)</i></dd> 
<dt>CURLOPT_SSL_OPTIONS</dt> 
<dd>Control SSL behavior. See <i><a href="/docs/linux/man/3-curlopt_ssl_options/">CURLOPT_SSL_OPTIONS</a>(3)</i></dd> 
<dt>CURLOPT_SSL_SESSIONID_CACHE</dt> 
<dd>Disable SSL session-id cache. See <i><a href="/docs/linux/man/3-curlopt_ssl_sessionid_cache/">CURLOPT_SSL_SESSIONID_CACHE</a>(3)</i></dd> 
<dt>CURLOPT_SSL_SIGNATURE_ALGORITHMS</dt> 
<dd>TLS signature algorithms to use. See <i>CURLOPT_SSL_SIGNATURE_ALGORITHMS(3)</i></dd> 
<dt>CURLOPT_SSL_VERIFYHOST</dt> 
<dd>Verify the hostname in the SSL certificate. See <i><a href="/docs/linux/man/3-curlopt_ssl_verifyhost/">CURLOPT_SSL_VERIFYHOST</a>(3)</i></dd> 
<dt>CURLOPT_SSL_VERIFYPEER</dt> 
<dd>Verify the SSL certificate. See <i><a href="/docs/linux/man/3-curlopt_ssl_verifypeer/">CURLOPT_SSL_VERIFYPEER</a>(3)</i></dd> 
<dt>CURLOPT_SSL_VERIFYSTATUS</dt> 
<dd>Verify the SSL certificate's status. See <i>CURLOPT_SSL_VERIFYSTATUS(3)</i></dd> 
<dt>CURLOPT_STDERR</dt> 
<dd>Redirect stderr to another stream. See <i><a href="/docs/linux/man/3-curlopt_stderr/">CURLOPT_STDERR</a>(3)</i></dd> 
<dt>CURLOPT_STREAM_DEPENDS</dt> 
<dd><b>Deprecated option</b> This HTTP/2 stream depends on another. See <i>CURLOPT_STREAM_DEPENDS(3)</i></dd> 
<dt>CURLOPT_STREAM_DEPENDS_E</dt> 
<dd><b>Deprecated option</b> This HTTP/2 stream depends on another exclusively. See <i>CURLOPT_STREAM_DEPENDS_E(3)</i></dd> 
<dt>CURLOPT_STREAM_WEIGHT</dt> 
<dd>Set this HTTP/2 stream's weight. See <i>CURLOPT_STREAM_WEIGHT(3)</i></dd> 
<dt>CURLOPT_SUPPRESS_CONNECT_HEADERS</dt> 
<dd>Suppress proxy CONNECT response headers from user callbacks. See <i>CURLOPT_SUPPRESS_CONNECT_HEADERS(3)</i></dd> 
<dt>CURLOPT_TCP_FASTOPEN</dt> 
<dd>Enable TCP Fast Open. See <i>CURLOPT_TCP_FASTOPEN(3)</i></dd> 
<dt>CURLOPT_TCP_KEEPALIVE</dt> 
<dd>Enable TCP keep-alive. See <i><a href="/docs/linux/man/3-curlopt_tcp_keepalive/">CURLOPT_TCP_KEEPALIVE</a>(3)</i></dd> 
<dt>CURLOPT_TCP_KEEPCNT</dt> 
<dd>Maximum number of keep-alive probes. See <i>CURLOPT_TCP_KEEPCNT(3)</i></dd> 
<dt>CURLOPT_TCP_KEEPIDLE</dt> 
<dd>Idle time before sending keep-alive. See <i><a href="/docs/linux/man/3-curlopt_tcp_keepidle/">CURLOPT_TCP_KEEPIDLE</a>(3)</i></dd> 
<dt>CURLOPT_TCP_KEEPINTVL</dt> 
<dd>Interval between keep-alive probes. See <i><a href="/docs/linux/man/3-curlopt_tcp_keepintvl/">CURLOPT_TCP_KEEPINTVL</a>(3)</i></dd> 
<dt>CURLOPT_TCP_NODELAY</dt> 
<dd>Disable the Nagle algorithm. See <i><a href="/docs/linux/man/3-curlopt_tcp_nodelay/">CURLOPT_TCP_NODELAY</a>(3)</i></dd> 
<dt>CURLOPT_TELNETOPTIONS</dt> 
<dd>TELNET options. See <i><a href="/docs/linux/man/3-curlopt_telnetoptions/">CURLOPT_TELNETOPTIONS</a>(3)</i></dd> 
<dt>CURLOPT_TFTP_BLKSIZE</dt> 
<dd>TFTP block size. See <i><a href="/docs/linux/man/3-curlopt_tftp_blksize/">CURLOPT_TFTP_BLKSIZE</a>(3)</i></dd> 
<dt>CURLOPT_TFTP_NO_OPTIONS</dt> 
<dd>Do not send TFTP options requests. See <i>CURLOPT_TFTP_NO_OPTIONS(3)</i></dd> 
<dt>CURLOPT_TIMECONDITION</dt> 
<dd>Make a time conditional request. See <i><a href="/docs/linux/man/3-curlopt_timecondition/">CURLOPT_TIMECONDITION</a>(3)</i></dd> 
<dt>CURLOPT_TIMEOUT</dt> 
<dd>Timeout for the entire request. See <i><a href="/docs/linux/man/3-curlopt_timeout/">CURLOPT_TIMEOUT</a>(3)</i></dd> 
<dt>CURLOPT_TIMEOUT_MS</dt> 
<dd>Millisecond timeout for the entire request. See <i><a href="/docs/linux/man/3-curlopt_timeout_ms/">CURLOPT_TIMEOUT_MS</a>(3)</i></dd> 
<dt>CURLOPT_TIMEVALUE</dt> 
<dd>Time value for the time conditional request. See <i><a href="/docs/linux/man/3-curlopt_timevalue/">CURLOPT_TIMEVALUE</a>(3)</i></dd> 
<dt>CURLOPT_TIMEVALUE_LARGE</dt> 
<dd>Time value for the time conditional request. See <i>CURLOPT_TIMEVALUE_LARGE(3)</i></dd> 
<dt>CURLOPT_TLS13_CIPHERS</dt> 
<dd>TLS 1.3 cipher suites to use. See <i>CURLOPT_TLS13_CIPHERS(3)</i></dd> 
<dt>CURLOPT_TLSAUTH_PASSWORD</dt> 
<dd>TLS authentication password. See <i><a href="/docs/linux/man/3-curlopt_tlsauth_password/">CURLOPT_TLSAUTH_PASSWORD</a>(3)</i></dd> 
<dt>CURLOPT_TLSAUTH_TYPE</dt> 
<dd>TLS authentication methods. See <i><a href="/docs/linux/man/3-curlopt_tlsauth_type/">CURLOPT_TLSAUTH_TYPE</a>(3)</i></dd> 
<dt>CURLOPT_TLSAUTH_USERNAME</dt> 
<dd>TLS authentication username. See <i><a href="/docs/linux/man/3-curlopt_tlsauth_username/">CURLOPT_TLSAUTH_USERNAME</a>(3)</i></dd> 
<dt>CURLOPT_TRAILERDATA</dt> 
<dd>Custom pointer passed to the trailing headers callback. See <i>CURLOPT_TRAILERDATA(3)</i></dd> 
<dt>CURLOPT_TRAILERFUNCTION</dt> 
<dd>Set callback for sending trailing headers. See <i>CURLOPT_TRAILERFUNCTION(3)</i></dd> 
<dt>CURLOPT_TRANSFERTEXT</dt> 
<dd>Use text transfer. See <i><a href="/docs/linux/man/3-curlopt_transfertext/">CURLOPT_TRANSFERTEXT</a>(3)</i></dd> 
<dt>CURLOPT_TRANSFER_ENCODING</dt> 
<dd>Request Transfer-Encoding. See <i><a href="/docs/linux/man/3-curlopt_transfer_encoding/">CURLOPT_TRANSFER_ENCODING</a>(3)</i></dd> 
<dt>CURLOPT_UNIX_SOCKET_PATH</dt> 
<dd>Path to a Unix domain socket. See <i><a href="/docs/linux/man/3-curlopt_unix_socket_path/">CURLOPT_UNIX_SOCKET_PATH</a>(3)</i></dd> 
<dt>CURLOPT_UNRESTRICTED_AUTH</dt> 
<dd>Do not restrict authentication to original host. <i><a href="/docs/linux/man/3-curlopt_unrestricted_auth/">CURLOPT_UNRESTRICTED_AUTH</a>(3)</i></dd> 
<dt>CURLOPT_UPKEEP_INTERVAL_MS</dt> 
<dd>Sets the interval at which connection upkeep are performed. See <i>CURLOPT_UPKEEP_INTERVAL_MS(3)</i></dd> 
<dt>CURLOPT_UPLOAD</dt> 
<dd>Upload data. See <i><a href="/docs/linux/man/3-curlopt_upload/">CURLOPT_UPLOAD</a>(3)</i></dd> 
<dt>CURLOPT_UPLOAD_BUFFERSIZE</dt> 
<dd>Set upload buffer size. See <i>CURLOPT_UPLOAD_BUFFERSIZE(3)</i></dd> 
<dt>CURLOPT_UPLOAD_FLAGS</dt> 
<dd>Set upload flags. See <i>CURLOPT_UPLOAD_FLAGS(3)</i></dd> 
<dt>CURLOPT_URL</dt> 
<dd>URL to work on. See <i><a href="/docs/linux/man/3-curlopt_url/">CURLOPT_URL</a>(3)</i></dd> 
<dt>CURLOPT_USERAGENT</dt> 
<dd>User-Agent: header. See <i><a href="/docs/linux/man/3-curlopt_useragent/">CURLOPT_USERAGENT</a>(3)</i></dd> 
<dt>CURLOPT_USERNAME</dt> 
<dd>Username. See <i><a href="/docs/linux/man/3-curlopt_username/">CURLOPT_USERNAME</a>(3)</i></dd> 
<dt>CURLOPT_USERPWD</dt> 
<dd>Username and password. See <i><a href="/docs/linux/man/3-curlopt_userpwd/">CURLOPT_USERPWD</a>(3)</i></dd> 
<dt>CURLOPT_USE_SSL</dt> 
<dd>Use TLS/SSL. See <i><a href="/docs/linux/man/3-curlopt_use_ssl/">CURLOPT_USE_SSL</a>(3)</i></dd> 
<dt>CURLOPT_VERBOSE</dt> 
<dd>Display verbose information. See <i><a href="/docs/linux/man/3-curlopt_verbose/">CURLOPT_VERBOSE</a>(3)</i></dd> 
<dt>CURLOPT_WILDCARDMATCH</dt> 
<dd>Transfer multiple files according to a filename pattern. See <i><a href="/docs/linux/man/3-curlopt_wildcardmatch/">CURLOPT_WILDCARDMATCH</a>(3)</i></dd> 
<dt>CURLOPT_WRITEDATA</dt> 
<dd>Data pointer to pass to the write callback. See <i><a href="/docs/linux/man/3-curlopt_writedata/">CURLOPT_WRITEDATA</a>(3)</i></dd> 
<dt>CURLOPT_WRITEFUNCTION</dt> 
<dd>Callback for writing data. See <i><a href="/docs/linux/man/3-curlopt_writefunction/">CURLOPT_WRITEFUNCTION</a>(3)</i></dd> 
<dt>CURLOPT_WS_OPTIONS</dt> 
<dd>Set WebSocket options. See <i>CURLOPT_WS_OPTIONS(3)</i></dd> 
<dt>CURLOPT_XFERINFODATA</dt> 
<dd>Data pointer to pass to the progress meter callback. See <i><a href="/docs/linux/man/3-curlopt_xferinfodata/">CURLOPT_XFERINFODATA</a>(3)</i></dd> 
<dt>CURLOPT_XFERINFOFUNCTION</dt> 
<dd>Callback for progress meter. See <i><a href="/docs/linux/man/3-curlopt_xferinfofunction/">CURLOPT_XFERINFOFUNCTION</a>(3)</i></dd> 
<dt>CURLOPT_XOAUTH2_BEARER</dt> 
<dd>OAuth2 bearer token. See <i><a href="/docs/linux/man/3-curlopt_xoauth2_bearer/">CURLOPT_XOAUTH2_BEARER</a>(3)</i></dd>
</dl> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.1</p> <h2>RETURN VALUE</h2>
<p>This function returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>. If <i><a href="/docs/linux/man/3-curlopt_errorbuffer/">CURLOPT_ERRORBUFFER</a>(3)</i> was set with <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> there can be an error message stored in the error buffer when non-zero is returned.</p>
<p>Strings passed on to libcurl must be shorter than 8000000 bytes, otherwise <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns <b>CURLE_BAD_FUNCTION_ARGUMENT</b> (added in 7.65.0).</p>
<p><b>CURLE_BAD_FUNCTION_ARGUMENT</b> is returned when the argument to an option is invalid, like perhaps out of range.</p>
<p>If you try to set an option that libcurl does not know about, perhaps because the library is too old to support it or the option was removed in a recent version, this function returns <i>CURLE_UNKNOWN_OPTION</i>. If support for the option was disabled at compile-time, it returns <i>CURLE_NOT_BUILT_IN</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_easy_cleanup/">curl_easy_cleanup</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_init/">curl_easy_init</a></b>(3), <b>curl_easy_option_by_id</b>(3), <b>curl_easy_option_by_name</b>(3), <b>curl_easy_option_next</b>(3), <b><a href="/docs/linux/man/3-curl_easy_reset/">curl_easy_reset</a></b>(3), <b><a href="/docs/linux/man/3-curl_multi_setopt/">curl_multi_setopt</a></b>(3)</p>
