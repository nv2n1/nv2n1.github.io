---

title: "curl_easy_getinfo(3)"
name: "curl_easy_getinfo"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_easy_getinfo/"
description: "curl_easy_getinfo – extract information from a curl handle"
---

<p>curl_easy_getinfo – extract information from a curl handle</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_getinfo(CURL *curl, CURLINFO info, ...);</code></pre><h2>DESCRIPTION</h2>
<p>Get the <i>info</i> kept in the <i>curl</i> handle. The third argument <b>MUST</b> be pointing to the specific type of the used option which is documented in each man page of the <i>info</i> option. The data is stored accordingly and can be relied upon only if this function returns CURLE_OK. Use this function after a performed transfer if you want to get transfer related data.</p>
<p>You should not free the memory returned by this function unless it is explicitly mentioned below.</p> <h2>OPTIONS</h2>
<p>The following information can be extracted:</p>
<dl> 
<dt>CURLINFO_ACTIVESOCKET</dt> 
<dd>The session's active socket. See <i>CURLINFO_ACTIVESOCKET(3)</i></dd> 
<dt>CURLINFO_APPCONNECT_TIME</dt> 
<dd>The time it took from the start until the SSL connect/handshake with the remote host was completed as a double in number of seconds.</dd> 
<dt>CURLINFO_APPCONNECT_TIME_T</dt> 
<dd>The time it took from the start until the SSL connect/handshake with the remote host was completed in number of microseconds. (Added in 7.60.0) See <i>CURLINFO_APPCONNECT_TIME_T(3)</i></dd> 
<dt>CURLINFO_CAINFO</dt> 
<dd>Get the default value for <i><a href="/docs/linux/man/3-curlopt_cainfo/">CURLOPT_CAINFO</a>(3)</i>. See <i>CURLINFO_CAINFO(3)</i></dd> 
<dt>CURLINFO_CAPATH</dt> 
<dd>Get the default value for <i><a href="/docs/linux/man/3-curlopt_capath/">CURLOPT_CAPATH</a>(3)</i>. See <i>CURLINFO_CAPATH(3)</i></dd> 
<dt>CURLINFO_CERTINFO</dt> 
<dd>Certificate chain. See <i>CURLINFO_CERTINFO(3)</i></dd> 
<dt>CURLINFO_CONDITION_UNMET</dt> 
<dd>Whether or not a time conditional was met or 304 HTTP response. See <i>CURLINFO_CONDITION_UNMET(3)</i></dd> 
<dt>CURLINFO_CONNECT_TIME</dt> 
<dd>The time it took from the start until the connect to the remote host (or proxy) was completed. As a double. See <i>CURLINFO_CONNECT_TIME(3)</i></dd> 
<dt>CURLINFO_CONNECT_TIME_T</dt> 
<dd>The time it took from the start until the connect to the remote host (or proxy) was completed. In microseconds. See <i>CURLINFO_CONNECT_TIME_T(3)</i>.</dd> 
<dt>CURLINFO_CONN_ID</dt> 
<dd>The ID of the last connection used by the transfer. (Added in 8.2.0) See <i>CURLINFO_CONN_ID(3)</i></dd> 
<dt>CURLINFO_CONTENT_LENGTH_DOWNLOAD</dt> 
<dd>(<b>Deprecated</b>) Content length from the Content-Length header. See <i>CURLINFO_CONTENT_LENGTH_DOWNLOAD(3)</i></dd> 
<dt>CURLINFO_CONTENT_LENGTH_DOWNLOAD_T</dt> 
<dd>Content length from the Content-Length header. See <i>CURLINFO_CONTENT_LENGTH_DOWNLOAD_T(3)</i></dd> 
<dt>CURLINFO_CONTENT_LENGTH_UPLOAD</dt> 
<dd>(<b>Deprecated</b>) Upload size. See <i>CURLINFO_CONTENT_LENGTH_UPLOAD(3)</i></dd> 
<dt>CURLINFO_CONTENT_LENGTH_UPLOAD_T</dt> 
<dd>Upload size. See <i>CURLINFO_CONTENT_LENGTH_UPLOAD_T(3)</i></dd> 
<dt>CURLINFO_CONTENT_TYPE</dt> 
<dd>Content type from the <i>Content-Type:</i> header. We recommend using <i>curl_easy_header(3)</i> instead. See <i>CURLINFO_CONTENT_TYPE(3)</i></dd> 
<dt>CURLINFO_COOKIELIST</dt> 
<dd>List of all known cookies. See <i>CURLINFO_COOKIELIST(3)</i></dd> 
<dt>CURLINFO_EARLYDATA_SENT_T</dt> 
<dd>Amount of TLS early data sent (in number of bytes) when CURLSSLOPT_EARLYDATA is enabled.</dd> 
<dt>CURLINFO_EFFECTIVE_METHOD</dt> 
<dd>Last used HTTP method. See <i>CURLINFO_EFFECTIVE_METHOD(3)</i></dd> 
<dt>CURLINFO_EFFECTIVE_URL</dt> 
<dd>Last used URL. See <i>CURLINFO_EFFECTIVE_URL(3)</i></dd> 
<dt>CURLINFO_FILETIME</dt> 
<dd>Remote time of the retrieved document. See <i>CURLINFO_FILETIME(3)</i></dd> 
<dt>CURLINFO_FILETIME_T</dt> 
<dd>Remote time of the retrieved document. See <i>CURLINFO_FILETIME_T(3)</i></dd> 
<dt>CURLINFO_FTP_ENTRY_PATH</dt> 
<dd>The entry path after logging in to an FTP server. See <i>CURLINFO_FTP_ENTRY_PATH(3)</i></dd> 
<dt>CURLINFO_HEADER_SIZE</dt> 
<dd>Number of bytes of all headers received. See <i>CURLINFO_HEADER_SIZE(3)</i></dd> 
<dt>CURLINFO_HTTPAUTH_AVAIL</dt> 
<dd>Available HTTP authentication methods. See <i>CURLINFO_HTTPAUTH_AVAIL(3)</i></dd> 
<dt>CURLINFO_HTTPAUTH_USED</dt> 
<dd>Used HTTP authentication method. See <i>CURLINFO_HTTPAUTH_USED(3)</i></dd> 
<dt>CURLINFO_HTTP_CONNECTCODE</dt> 
<dd>Last proxy CONNECT response code. See <i>CURLINFO_HTTP_CONNECTCODE(3)</i></dd> 
<dt>CURLINFO_HTTP_VERSION</dt> 
<dd>The http version used in the connection. See <i>CURLINFO_HTTP_VERSION(3)</i></dd> 
<dt>CURLINFO_LASTSOCKET</dt> 
<dd>(<b>Deprecated</b>) Last socket used. See <i>CURLINFO_LASTSOCKET(3)</i></dd> 
<dt>CURLINFO_LOCAL_IP</dt> 
<dd>Source IP address of the last connection. See <i>CURLINFO_LOCAL_IP(3)</i></dd> 
<dt>CURLINFO_LOCAL_PORT</dt> 
<dd>Source port number of the last connection. See <i>CURLINFO_LOCAL_PORT(3)</i></dd> 
<dt>CURLINFO_NAMELOOKUP_TIME</dt> 
<dd>Time from start until name resolving completed as a double. See <i>CURLINFO_NAMELOOKUP_TIME(3)</i></dd> 
<dt>CURLINFO_NAMELOOKUP_TIME_T</dt> 
<dd>Time from start until name resolving completed in number of microseconds. See <i>CURLINFO_NAMELOOKUP_TIME_T(3)</i></dd> 
<dt>CURLINFO_NUM_CONNECTS</dt> 
<dd>Number of new successful connections used for previous transfer. See <i>CURLINFO_NUM_CONNECTS(3)</i></dd> 
<dt>CURLINFO_OS_ERRNO</dt> 
<dd>The errno from the last failure to connect. See <i>CURLINFO_OS_ERRNO(3)</i></dd> 
<dt>CURLINFO_POSTTRANSFER_TIME_T</dt> 
<dd>The time it took from the start until the last byte is sent by libcurl. In microseconds. (Added in 8.10.0) See <i>CURLINFO_POSTTRANSFER_TIME_T(3)</i></dd> 
<dt>CURLINFO_PRETRANSFER_TIME</dt> 
<dd>The time it took from the start until the file transfer is about to begin. This includes all pre-transfer commands and negotiations that are specific to the particular protocol(s) involved. See <i>CURLINFO_PRETRANSFER_TIME(3)</i></dd> 
<dt>CURLINFO_PRETRANSFER_TIME_T</dt> 
<dd>The time it took from the start until the file transfer is about to begin. This includes all pre-transfer commands and negotiations that are specific to the particular protocol(s) involved. In microseconds. See <i>CURLINFO_PRETRANSFER_TIME_T(3)</i></dd> 
<dt>CURLINFO_PRIMARY_IP</dt> 
<dd>Destination IP address of the last connection. See <i>CURLINFO_PRIMARY_IP(3)</i></dd> 
<dt>CURLINFO_PRIMARY_PORT</dt> 
<dd>Destination port of the last connection. See <i>CURLINFO_PRIMARY_PORT(3)</i></dd> 
<dt>CURLINFO_PRIVATE</dt> 
<dd>User's private data pointer. See <i>CURLINFO_PRIVATE(3)</i></dd> 
<dt>CURLINFO_PROTOCOL</dt> 
<dd>(<b>Deprecated</b>) The protocol used for the connection. See <i>CURLINFO_PROTOCOL(3)</i></dd> 
<dt>CURLINFO_PROXYAUTH_AVAIL</dt> 
<dd>Available HTTP proxy authentication methods. See <i>CURLINFO_PROXYAUTH_AVAIL(3)</i></dd> 
<dt>CURLINFO_PROXYAUTH_USED</dt> 
<dd>Used HTTP proxy authentication methods. See <i>CURLINFO_PROXYAUTH_USED(3)</i></dd> 
<dt>CURLINFO_PROXY_ERROR</dt> 
<dd>Detailed proxy error. See <i>CURLINFO_PROXY_ERROR(3)</i></dd> 
<dt>CURLINFO_PROXY_SSL_VERIFYRESULT</dt> 
<dd>Proxy certificate verification result. See <i>CURLINFO_PROXY_SSL_VERIFYRESULT(3)</i></dd> 
<dt>CURLINFO_QUEUE_TIME_T</dt> 
<dd>The time during which the transfer was held in a waiting queue before it could start for real in number of microseconds. (Added in 8.6.0) See <i>CURLINFO_QUEUE_TIME_T(3)</i></dd> 
<dt>CURLINFO_REDIRECT_COUNT</dt> 
<dd>Total number of redirects that were followed. See <i>CURLINFO_REDIRECT_COUNT(3)</i></dd> 
<dt>CURLINFO_REDIRECT_TIME</dt> 
<dd>The time it took for all redirection steps include name lookup, connect, pretransfer and transfer before final transaction was started. This is zero if no redirection took place. As a double. See <i>CURLINFO_REDIRECT_TIME(3)</i></dd> 
<dt>CURLINFO_REDIRECT_TIME_T</dt> 
<dd>The time it took for all redirection steps include name lookup, connect, pretransfer and transfer before final transaction was started. This is zero if no redirection took place. In number of microseconds. See <i>CURLINFO_REDIRECT_TIME_T(3)</i></dd> 
<dt>CURLINFO_REDIRECT_URL</dt> 
<dd>URL a redirect would take you to, had you enabled redirects. See <i>CURLINFO_REDIRECT_URL(3)</i></dd> 
<dt>CURLINFO_REFERER</dt> 
<dd>Referrer header. See <i>CURLINFO_REFERER(3)</i></dd> 
<dt>CURLINFO_REQUEST_SIZE</dt> 
<dd>Number of bytes sent in the issued HTTP requests. See <i>CURLINFO_REQUEST_SIZE(3)</i></dd> 
<dt>CURLINFO_RESPONSE_CODE</dt> 
<dd>Last received response code. See <i>CURLINFO_RESPONSE_CODE(3)</i></dd> 
<dt>CURLINFO_RETRY_AFTER</dt> 
<dd>The value from the Retry-After header. See <i>CURLINFO_RETRY_AFTER(3)</i></dd> 
<dt>CURLINFO_RTSP_CLIENT_CSEQ</dt> 
<dd>The RTSP client CSeq that is expected next. See <i>CURLINFO_RTSP_CLIENT_CSEQ(3)</i></dd> 
<dt>CURLINFO_RTSP_CSEQ_RECV</dt> 
<dd>RTSP CSeq last received. See <i>CURLINFO_RTSP_CSEQ_RECV(3)</i></dd> 
<dt>CURLINFO_RTSP_SERVER_CSEQ</dt> 
<dd>The RTSP server CSeq that is expected next. See <i>CURLINFO_RTSP_SERVER_CSEQ(3)</i></dd> 
<dt>CURLINFO_RTSP_SESSION_ID</dt> 
<dd>RTSP session ID. See <i>CURLINFO_RTSP_SESSION_ID(3)</i></dd> 
<dt>CURLINFO_SCHEME</dt> 
<dd>The scheme used for the connection. See <i>CURLINFO_SCHEME(3)</i></dd> 
<dt>CURLINFO_SIZE_DELIVERED</dt> 
<dd>Number of bytes passed to the write callback. See <i>CURLINFO_SIZE_DELIVERED(3)</i></dd> 
<dt>CURLINFO_SIZE_DOWNLOAD</dt> 
<dd>(<b>Deprecated</b>) Number of bytes downloaded. See <i>CURLINFO_SIZE_DOWNLOAD(3)</i></dd> 
<dt>CURLINFO_SIZE_DOWNLOAD_T</dt> 
<dd>Number of bytes downloaded. See <i>CURLINFO_SIZE_DOWNLOAD_T(3)</i></dd> 
<dt>CURLINFO_SIZE_UPLOAD</dt> 
<dd>(<b>Deprecated</b>) Number of bytes uploaded. See <i>CURLINFO_SIZE_UPLOAD(3)</i></dd> 
<dt>CURLINFO_SIZE_UPLOAD_T</dt> 
<dd>Number of bytes uploaded. See <i>CURLINFO_SIZE_UPLOAD_T(3)</i></dd> 
<dt>CURLINFO_SPEED_DOWNLOAD</dt> 
<dd>(<b>Deprecated</b>) Average download speed. See <i>CURLINFO_SPEED_DOWNLOAD(3)</i></dd> 
<dt>CURLINFO_SPEED_DOWNLOAD_T</dt> 
<dd>Average download speed. See <i>CURLINFO_SPEED_DOWNLOAD_T(3)</i></dd> 
<dt>CURLINFO_SPEED_UPLOAD</dt> 
<dd>(<b>Deprecated</b>) Average upload speed. See <i>CURLINFO_SPEED_UPLOAD(3)</i></dd> 
<dt>CURLINFO_SPEED_UPLOAD_T</dt> 
<dd>Average upload speed in number of bytes per second. See <i>CURLINFO_SPEED_UPLOAD_T(3)</i></dd> 
<dt>CURLINFO_SSL_ENGINES</dt> 
<dd>A list of OpenSSL crypto engines. See <i>CURLINFO_SSL_ENGINES(3)</i></dd> 
<dt>CURLINFO_SSL_VERIFYRESULT</dt> 
<dd>Certificate verification result. See <i>CURLINFO_SSL_VERIFYRESULT(3)</i></dd> 
<dt>CURLINFO_STARTTRANSFER_TIME</dt> 
<dd>The time it took from the start until the first byte is received by libcurl. As a double. See <i>CURLINFO_STARTTRANSFER_TIME(3)</i></dd> 
<dt>CURLINFO_STARTTRANSFER_TIME_T</dt> 
<dd>The time it took from the start until the first byte is received by libcurl. In microseconds. See <i>CURLINFO_STARTTRANSFER_TIME_T(3)</i></dd> 
<dt>CURLINFO_TLS_SESSION</dt> 
<dd>(<b>Deprecated</b>) TLS session info that can be used for further processing. See <i>CURLINFO_TLS_SESSION(3)</i>. Use <i>CURLINFO_TLS_SSL_PTR(3)</i> instead.</dd> 
<dt>CURLINFO_TLS_SSL_PTR</dt> 
<dd>TLS session info that can be used for further processing. See <i>CURLINFO_TLS_SSL_PTR(3)</i></dd> 
<dt>CURLINFO_TOTAL_TIME</dt> 
<dd>Total time of previous transfer. See <i>CURLINFO_TOTAL_TIME(3)</i></dd> 
<dt>CURLINFO_TOTAL_TIME_T</dt> 
<dd>Total time of previous transfer. See <i>CURLINFO_TOTAL_TIME_T(3)</i></dd> 
<dt>CURLINFO_USED_PROXY</dt> 
<dd>Whether the proxy was used (Added in 8.7.0). See <i>CURLINFO_USED_PROXY(3)</i></dd> 
<dt>CURLINFO_XFER_ID</dt> 
<dd>The ID of the transfer. (Added in 8.2.0) See <i>CURLINFO_XFER_ID(3)</i></dd>
</dl> <h2>TIMES</h2>
<p>An overview of the time values available from <i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i></p>

<pre>curl_easy_perform()
    |
    |--QUEUE
    |--|--NAMELOOKUP
    |--|--|--CONNECT
    |--|--|--|--APPCONNECT
    |--|--|--|--|--PRETRANSFER
    |--|--|--|--|--|--POSTTRANSFER
    |--|--|--|--|--|--|--STARTTRANSFER
    |--|--|--|--|--|--|--|--TOTAL
    |--|--|--|--|--|--|--|--REDIRECT</pre>
<p><i>CURLINFO_QUEUE_TIME_T(3)</i>, <i>CURLINFO_NAMELOOKUP_TIME_T(3)</i>, <i>CURLINFO_CONNECT_TIME_T(3)</i>, <i>CURLINFO_APPCONNECT_TIME_T(3)</i>, <i>CURLINFO_PRETRANSFER_TIME_T(3)</i>, <i>CURLINFO_POSTTRANSFER_TIME_T(3)</i>, <i>CURLINFO_STARTTRANSFER_TIME_T(3)</i>, <i>CURLINFO_TOTAL_TIME_T(3)</i>, <i>CURLINFO_REDIRECT_TIME_T(3)</i></p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://www.example.com/&quot;);
    result = curl_easy_perform(curl);
    if(result == CURLE_OK) {
      char *ct;
      /* ask for the content-type */
      result = curl_easy_getinfo(curl, CURLINFO_CONTENT_TYPE, &amp;ct);
      if((result == CURLE_OK) &amp;&amp; ct)
        printf(&quot;We received Content-Type: %s\n&quot;, ct);
    }
    /* always cleanup */
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.4.1</p> <h2>RETURN VALUE</h2>
<p>This function returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>. If <i><a href="/docs/linux/man/3-curlopt_errorbuffer/">CURLOPT_ERRORBUFFER</a>(3)</i> was set with <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> there can be an error message stored in the error buffer when non-zero is returned.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3)</p>
