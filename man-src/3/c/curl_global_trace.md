---
title: "curl_global_trace(3)"
name: "curl_global_trace"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_global_trace/"
description: "curl_global_trace – log configuration"
---

<p>curl_global_trace – log configuration</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_global_trace(const char *config);</code></pre><h2>DESCRIPTION</h2>
<p>This function configures the logging behavior to make some parts of curl more verbose or silent than others.</p>
<p>This function may be called during the initialization phase of a program. It does not have to be. It can be called several times even, possibly overwriting settings of previous calls.</p>
<p>Calling this function after transfers have been started is undefined. On some platforms/architectures it might take effect, on others not.</p>
<p>This function is thread-safe since libcurl 8.3.0 if <i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i> has the CURL_VERSION_THREADSAFE feature bit set (most platforms).</p>
<p>If this is not thread-safe, you must not call this function when any other thread in the program (i.e. a thread sharing the same memory) is running. This does not only mean no other thread that is using libcurl. Because <i><a href="/docs/linux/man/3-curl_global_init/">curl_global_init</a>(3)</i> may call functions of other libraries that are similarly thread-unsafe, it could conflict with any other thread that uses these other libraries.</p>
<p>If you are initializing libcurl from a Windows DLL you should not initialize it from <i>DllMain</i> or a static initializer because Windows holds the loader lock during that time and it could cause a deadlock.</p>
<p>The <i>config</i> string is a list of comma-separated component names. Names are case-insensitive and unknown names are ignored. The special name &quot;all&quot; applies to all components. Names may be prefixed with '+' or '-' to enable or disable detailed logging for a component.</p>
<p>The list of component names is not part of curl's public API. Names may be added or disappear in future versions of libcurl. Since unknown names are silently ignored, outdated log configurations does not cause errors when upgrading libcurl. Given that, some names can be expected to be fairly stable and are listed below for easy reference.</p>
<p>Note that log configuration applies only to transfers where debug logging is enabled. See <i><a href="/docs/linux/man/3-curlopt_verbose/">CURLOPT_VERBOSE</a>(3)</i> or <i><a href="/docs/linux/man/3-curlopt_debugfunction/">CURLOPT_DEBUGFUNCTION</a>(3)</i> on how to control that.</p> <h2>TRACE COMPONENTS</h2>
<dl> 
<dt>tcp</dt> 
<dd>Tracing of TCP socket handling: connect, sends, receives.</dd> 
<dt>ssl</dt> 
<dd>Tracing of SSL/TLS operations, whichever SSL backend is used in your build.</dd> 
<dt>ftp</dt> 
<dd>Tracing of FTP operations when this protocol is enabled in your build.</dd> 
<dt>http/2</dt> 
<dd>Details about HTTP/2 handling: frames, events, I/O, etc.</dd> 
<dt>http/3</dt> 
<dd>Details about HTTP/3 handling: connect, frames, events, I/O etc.</dd> 
<dt>http-proxy</dt> 
<dd>Involved when transfers are tunneled through an HTTP proxy. &quot;h1-proxy&quot; or &quot;h2-proxy&quot; are also involved, depending on the HTTP version negotiated with the proxy. <p>In order to find out all components involved in a transfer, run it with &quot;all&quot; configured. You can then see all names involved in your libcurl version in the trace.</p> </dd> 
<dt>dns</dt> 
<dd>Tracing of DNS operations to resolve hostnames and HTTPS records.</dd> 
<dt>lib-ids</dt> 
<dd>Adds transfer and connection identifiers as prefix to every call to <i><a href="/docs/linux/man/3-curlopt_debugfunction/">CURLOPT_DEBUGFUNCTION</a>(3)</i>. The format is <i>[n-m]</i> where <i>n</i> is the identifier of the transfer and <i>m</i> is the identifier of the connection. A literal <i>x</i> is used for internal transfers or when no connection is assigned. <p>For example, <i>[5-x]</i> is the prefix for transfer 5 that has no connection. The command line tool <i>curl</i>uses the same format for its <i>--trace-ids</i> option.</p> <p><i>lib-ids</i> is intended for libcurl applications that handle multiple transfers but have no own way to identify in trace output which transfer a trace event is connected to.</p> </dd> 
<dt>doh</dt> 
<dd>Former name for DNS-over-HTTP operations. Now an alias for <i>dns</i>.</dd> 
<dt>multi</dt> 
<dd>Traces multi operations managing transfers' state changes and sockets poll states.</dd> 
<dt>read</dt> 
<dd>Traces reading of upload data from the application in order to send it to the server.</dd> 
<dt>ssh</dt> 
<dd>Tracing of SSH related protocols SCP and SFTP.</dd> 
<dt>ssls</dt> 
<dd>Tracing of SSL Session handling, e.g. caching/import/export.</dd> 
<dt>smtp</dt> 
<dd>Tracing of SMTP operations when this protocol is enabled in your build.</dd> 
<dt>threads</dt> 
<dd>Tracing of thread queue and pools, used in threaded DNS resolving.</dd> 
<dt>timer</dt> 
<dd>Tracing of timers set for transfers.</dd> 
<dt>write</dt> 
<dd>Traces writing of download data, received from the server, to the application.</dd> 
<dt>ws</dt> 
<dd>Tracing of WebSocket operations when this protocol is enabled in your build.</dd>
</dl> <h2>TRACE GROUPS</h2>
<p>Besides the specific component names there are the following group names defined:</p>
<dl> 
<dt>all</dt> 
 
<dt>network</dt> 
<dd>All components involved in bare network I/O, including the SSL layer. <p>All components that your libcurl is built with.</p> </dd> 
<dt>protocol</dt> 
<dd>All components involved in transfer protocols, such as 'ftp' and 'http/2'.</dd> 
<dt>proxy</dt> 
<dd>All components involved in use of proxies.</dd>
</dl> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  /* log details of HTTP/2 and SSL handling */
  curl_global_trace(&quot;http/2,ssl&quot;);
  /* log all details, except SSL handling */
  curl_global_trace(&quot;all,-ssl&quot;);
}</pre>
<p>Below is a trace sample where &quot;http/2&quot; was configured. The trace output of an enabled component appears at the beginning in brackets.</p>
<pre>* [HTTP/2] [h2sid=1] cf_send(len=96) submit https://example.com/
...
* [HTTP/2] [h2sid=1] FRAME[HEADERS]
* [HTTP/2] [h2sid=1] 249 header bytes
...</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 8.3.0</p> <h2>RETURN VALUE</h2>
<p>If this function returns non-zero, something went wrong and the configuration may not have any effects or may only been applied partially.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_global_init/">curl_global_init</a></b>(3), <b><a href="/docs/linux/man/3-libcurl/">libcurl</a></b>(3)</p>
