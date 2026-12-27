---
title: "libcurl-env-dbg(3)"
name: "libcurl-env-dbg"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libcurl-env-dbg/"
description: "libcurl-env-dbg – environment variables libcurl DEBUGBUILD understands"
---

<p>libcurl-env-dbg – environment variables libcurl DEBUGBUILD understands</p> <h2>DESCRIPTION</h2>
<p>This is a set of variables only recognized and used if libcurl was built &quot;debug enabled&quot;, which should never be true for a library used in production. These variables are intended for internal use only, subject to change and have many effects on the behavior of libcurl. Refer to the source code to determine how exactly they are being used.</p>
<dl> 
<dt>CURL_ALTSVC_HTTP</dt> 
<dd>Bypass the AltSvc HTTPS protocol restriction if this variable exists.</dd> 
<dt>CURL_DBG_SOCK_RBLOCK</dt> 
<dd>The percentage of recv() calls that should be answered with an EAGAIN at random. For TCP/UNIX sockets.</dd> 
<dt>CURL_DBG_SOCK_RMAX</dt> 
<dd>The maximum data that shall be received from the network in one recv() call. For TCP/UNIX sockets. This is applied to every recv. <p>Example: <b>CURL_DBG_SOCK_RMAX=400</b> means recv buffer size is limited to a maximum of 400 bytes.</p> </dd> 
<dt>CURL_DBG_SOCK_WBLOCK</dt> 
<dd>The percentage of send() calls that should be answered with an EAGAIN at random. For TCP/UNIX sockets.</dd> 
<dt>CURL_DBG_SOCK_WPARTIAL</dt> 
<dd>The percentage of data that shall be written to the network. For TCP/UNIX sockets. This is applied to every send. <p>Example: <b>CURL_DBG_SOCK_WPARTIAL=80</b> means a send with 1000 bytes would only send 800.</p> </dd> 
<dt>CURL_DBG_QUIC_WBLOCK</dt> 
<dd>The percentage of send() calls that should be answered with EAGAIN at random. QUIC only.</dd> 
<dt>CURL_DBG_SOCK_FAIL_IPV6</dt> 
<dd>Fail opening of sockets for the IPv6 address family.</dd> 
<dt>CURL_DEBUG</dt> 
<dd>Trace logging behavior as an alternative to calling <i>curl_global_trace(3)</i>. <p>Example: <b>CURL_DEBUG=http/2</b> means trace details about HTTP/2 handling.</p> <p>In the curl command line tool, built with <i>--enable-debug</i>, this environment variable adds to arguments like <i>--verbose</i>, <i>-vvv</i>. At least a single <i>-v</i> is needed to make the run emit trace output, but when it does, the contents of <i>CURL_DEBUG</i> are added and can override existing options.</p> <p>Example: <b>CURL_DEBUG=tcp,-http/2 curl -vv url</b> means trace protocol details, triggered by <i>-vv</i>, add tracing of TCP in addition and remove tracing of HTTP/2.</p> </dd> 
<dt>CURL_DEBUG_SIZE</dt> 
<dd>Fake the size returned by CURLINFO_HEADER_SIZE and CURLINFO_REQUEST_SIZE.</dd> 
<dt>CURL_DNS_SERVER</dt> 
<dd>When built with c-ares for name resolving, setting this environment variable to <i>[IP:port]</i> makes libcurl use that DNS server instead of the system default. This is used by the curl test suite.</dd> 
<dt>CURL_FTP_PWD_STOP</dt> 
<dd>When set, the first transfer - when using ftp: - returns before sending the <i>PWD</i> command and stop any further progress. This is used to test an edge case</dd> 
<dt>CURL_GETHOSTNAME</dt> 
<dd>Fake the local machine's unqualified hostname for NTLM and SMTP.</dd> 
<dt>CURL_HSTS_HTTP</dt> 
<dd>Bypass the HSTS HTTPS protocol restriction if this variable exists.</dd> 
<dt>CURL_FORCETIME</dt> 
<dd>A time of 0 is used for AWS signatures and NTLM if this variable exists.</dd> 
<dt>CURL_ENTROPY</dt> 
<dd>A fixed faked value to use instead of a proper random number so that functions in libcurl that are otherwise getting random outputs can be tested for what they generate.</dd> 
<dt>CURL_SIGPIPE_DEBUG</dt> 
<dd>When present, <i>curl</i> does not set <i>SIGPIPE</i> to ignore. This allows verification that <i>libcurl</i> does not cause <i>SIGPIPE</i> to be raised.</dd> 
<dt>CURL_SMALLREQSEND</dt> 
<dd>An alternative size of HTTP data to be sent at a time only if smaller than the current.</dd> 
<dt>CURL_SMALLSENDS</dt> 
<dd>An alternative size of socket data to be sent at a time only if smaller than the current.</dd> 
<dt>CURL_TIME</dt> 
<dd>Fake Unix timestamp to use for AltSvc, HSTS and CURLINFO variables that are time related. <p>This variable can also be used to fake the data returned by some CURLINFO variables that are not time-related (such as CURLINFO_LOCAL_PORT), and in that case the value is not a timestamp.</p> </dd> 
<dt>CURL_TRACE</dt> 
<dd>LDAP tracing is enabled if this variable exists and its value is 1 or greater. <p>OpenLDAP tracing is separate. Refer to CURL_OPENLDAP_TRACE.</p> </dd> 
<dt>CURL_OPENLDAP_TRACE</dt> 
<dd>OpenLDAP tracing is enabled if this variable exists and its value is 1 or greater. There is a number of debug levels, refer to <i>openldap.c</i> comments.</dd> 
<dt>CURL_WS_CHUNK_SIZE</dt> 
<dd>Used to influence the buffer chunk size used for WebSocket encoding and decoding.</dd> 
<dt>CURL_WS_CHUNK_EAGAIN</dt> 
<dd>Used to simulate blocking sends after this chunk size for WebSocket connections.</dd> 
<dt>CURL_WS_FORCE_ZERO_MASK</dt> 
<dd>Used to set the bitmask of all sent WebSocket frames to zero. The value of the environment variable does not matter.</dd> 
<dt>CURL_FORBID_REUSE</dt> 
<dd>Used to set the CURLOPT_FORBID_REUSE flag on each transfer initiated by the curl command line tool. The value of the environment variable does not matter.</dd> 
<dt>CURL_GRACEFUL_SHUTDOWN</dt> 
<dd>Make a blocking, graceful shutdown of all remaining connections when a multi handle is destroyed. This implicitly triggers for easy handles that are run via easy_perform. The value of the environment variable gives the shutdown timeout in milliseconds.</dd> 
<dt>CURL_DBG_RESOLV_MAX_THREADS</dt> 
<dd>Overrides the maximum number of threads for resolver.</dd> 
<dt>CURL_DBG_RESOLV_DELAY</dt> 
<dd>Makes ever threaded resolve experience an initial delay in milliseconds.</dd> 
<dt>CURL_DBG_RESOLV_FAIL_DELAY</dt> 
<dd>With a threaded resolver, delay each lookup by the given milliseconds and give a negative answer.</dd> 
<dt>CURL_DBG_RESOLV_FAIL_IPV6</dt> 
<dd>Make libcurl fail a resolve for IPv6 only.</dd> 
<dt>CURL_QUICK_EXIT</dt> 
<dd>Make <i>curl</i> use the quick exit option, even when built in debug mode.</dd> 
<dt>CURL_DBG_AWAIT_HTTPSRR</dt> 
<dd>When happy eyeballing for https: wait for the HTTPS-RR resolve answer to arrive before starting any connect attempt.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>libcurl-env</b>(3)</p>
