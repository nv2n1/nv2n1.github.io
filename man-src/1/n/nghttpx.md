---

title: "nghttpx(1)"
name: "nghttpx"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nghttpx/"
description: "nghttpx – HTTP/2 proxy"
---

<p>nghttpx – HTTP/2 proxy</p> <h2>SYNOPSIS</h2>
<pre><code>nghttpx [OPTIONS]... [&lt;PRIVATE_KEY&gt; &lt;CERT&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>A reverse proxy for HTTP/3, HTTP/2, and HTTP/1.</p> <dl> 
<dt><b>&lt;PRIVATE_KEY&gt;</b></dt> 
<dd>Set path to server's private key. Required unless &quot;no-tls&quot; parameter is used in <b>--frontend</b> option.</dd>
</dl><dl> 
<dt><b>&lt;CERT&gt;</b></dt> 
<dd>Set path to server's certificate. Required unless &quot;no-tls&quot; parameter is used in <b>--frontend</b> option.</dd>
</dl><h2>OPTIONS</h2>
<p>The options are categorized into several groups.</p> <h3>Connections</h3> <dl> 
<dt><b>-b, --backend=(&lt;HOST&gt;,&lt;PORT&gt;|unix:&lt;PATH&gt;)[;[&lt;PATTERN&gt;[:...]][[;&lt;PARAM&gt;]...]</b></dt> 
<dd>Set backend host and port. The multiple backend addresses are accepted by repeating this option. UNIX domain socket can be specified by prefixing path name with &quot;unix:&quot; (e.g., unix:/var/run/backend.sock). <p>Optionally, if &lt;PATTERN&gt;s are given, the backend address is only used if request matches the pattern. The pattern matching is closely designed to ServeMux in net/http package of Go programming language. &lt;PATTERN&gt; consists of path, host + path or just host. The path must start with &quot;<i>/</i>&quot;. If it ends with &quot;<i>/</i>&quot;, it matches all request path in its subtree. To deal with the request to the directory without trailing slash, the path which ends with &quot;<i>/</i>&quot; also matches the request path which only lacks trailing '<i>/</i>' (e.g., path &quot;<i>/foo/</i>&quot; matches request path &quot;<i>/foo</i>&quot;). If it does not end with &quot;<i>/</i>&quot;, it performs exact match against the request path. If host is given, it performs a match against the request host. For a request received on the frontend listener with &quot;sni-fwd&quot; parameter enabled, SNI host is used instead of a request host. If host alone is given, &quot;<i>/</i>&quot; is appended to it, so that it matches all request paths under the host (e.g., specifying &quot;nghttp2.org&quot; equals to &quot;nghttp2.org/&quot;). CONNECT method is treated specially. It does not have path, and we don't allow empty path. To workaround this, we assume that CONNECT method has &quot;<i>/</i>&quot; as path.</p> <p>Patterns with host take precedence over patterns with just path. Then, longer patterns take precedence over shorter ones.</p> <p>Host can include &quot;*&quot; in the left most position to indicate wildcard match (only suffix match is done). The &quot;*&quot; must match at least one character. For example, host pattern &quot;*.nghttp2.org&quot; matches against &quot;www.nghttp2.org&quot; and &quot;git.ngttp2.org&quot;, but does not match against &quot;nghttp2.org&quot;. The exact hosts match takes precedence over the wildcard hosts match.</p> <p>If path part ends with &quot;*&quot;, it is treated as wildcard path. The wildcard path behaves differently from the normal path. For normal path, match is made around the boundary of path component separator,&quot;<i>/</i>&quot;. On the other hand, the wildcard path does not take into account the path component separator. All paths which include the wildcard path without last &quot;*&quot; as prefix, and are strictly longer than wildcard path without last &quot;*&quot; are matched. &quot;*&quot; must match at least one character. For example, the pattern &quot;<i>/foo*</i>&quot; matches &quot;<i>/foo/</i>&quot; and &quot;<i>/foobar</i>&quot;. But it does not match &quot;<i>/foo</i>&quot;, or &quot;<i>/fo</i>&quot;.</p> <p>If &lt;PATTERN&gt; is omitted or empty string, &quot;<i>/</i>&quot; is used as pattern, which matches all request paths (catch-all pattern). The catch-all backend must be given.</p> <p>When doing a match, nghttpx made some normalization to pattern, request host and path. For host part, they are converted to lower case. For path part, percent-encoded unreserved characters defined in RFC 3986 are decoded, and any dot-segments (&quot;..&quot; and &quot;.&quot;) are resolved and removed.</p> <p>For example, <b>-b</b>'127.0.0.1,8080;nghttp2.org/httpbin/' matches the request host &quot;nghttp2.org&quot; and the request path &quot;<i>/httpbin/get</i>&quot;, but does not match the request host &quot;nghttp2.org&quot; and the request path &quot;<i>/index.html</i>&quot;.</p> <p>The multiple &lt;PATTERN&gt;s can be specified, delimiting them by &quot;:&quot;. Specifying <b>-b</b>'127.0.0.1,8080;nghttp2.org:www.nghttp2.org' has the same effect to specify <b>-b</b>'127.0.0.1,8080;nghttp2.org' and <b>-b</b>'127.0.0.1,8080;www.nghttp2.org'.</p> <p>The backend addresses sharing same &lt;PATTERN&gt; are grouped together forming load balancing group.</p> <p>Several parameters &lt;PARAM&gt; are accepted after &lt;PATTERN&gt;. The parameters are delimited by &quot;;&quot;. The available parameters are: &quot;proto=&lt;PROTO&gt;&quot;, &quot;tls&quot;, &quot;sni=&lt;SNI_HOST&gt;&quot;, &quot;fall=&lt;N&gt;&quot;, &quot;rise=&lt;N&gt;&quot;, &quot;affinity=&lt;METHOD&gt;&quot;, &quot;dns&quot;, &quot;redirect-if-not-tls&quot;, &quot;upgrade-scheme&quot;, &quot;mruby=&lt;PATH&gt;&quot;, &quot;read-timeout=&lt;DURATION&gt;&quot;, &quot;write-timeout=&lt;DURATION&gt;&quot;, &quot;group=&lt;GROUP&gt;&quot;, &quot;group-weight=&lt;N&gt;&quot;, &quot;weight=&lt;N&gt;&quot;, and &quot;dnf&quot;. The parameter consists of keyword, and optionally followed by &quot;=&quot; and value. For example, the parameter &quot;proto=h2&quot; consists of the keyword &quot;proto&quot; and value &quot;h2&quot;. The parameter &quot;tls&quot; consists of the keyword &quot;tls&quot; without value. Each parameter is described as follows.</p> <p>The backend application protocol can be specified using optional &quot;proto&quot; parameter, and in the form of &quot;proto=&lt;PROTO&gt;&quot;. &lt;PROTO&gt; should be one of the following list without quotes: &quot;h2&quot;, &quot;http/1.1&quot;. The default value of &lt;PROTO&gt; is &quot;http/1.1&quot;. Note that usually &quot;h2&quot; refers to HTTP/2 over TLS. But in this option, it may mean HTTP/2 over cleartext TCP unless &quot;tls&quot; keyword is used (see below).</p> <p>TLS can be enabled by specifying optional &quot;tls&quot; parameter. TLS is not enabled by default.</p> <p>With &quot;sni=&lt;SNI_HOST&gt;&quot; parameter, it can override the TLS SNI field value with given &lt;SNI_HOST&gt;. This will default to the backend &lt;HOST&gt; name</p> <p>The feature to detect whether backend is online or offline can be enabled using optional &quot;fall&quot; and &quot;rise&quot; parameters. Using &quot;fall=&lt;N&gt;&quot; parameter, if nghttpx cannot connect to a this backend &lt;N&gt; times in a row, this backend is assumed to be offline, and it is excluded from load balancing. If &lt;N&gt; is 0, this backend never be excluded from load balancing whatever times nghttpx cannot connect to it, and this is the default. There is also &quot;rise=&lt;N&gt;&quot; parameter. After backend was excluded from load balancing group, nghttpx periodically attempts to make a connection to the failed backend, and if the connection is made successfully &lt;N&gt; times in a row, the backend is assumed to be online, and it is now eligible for load balancing target. If &lt;N&gt; is 0, a backend is permanently offline, once it goes in that state, and this is the default behaviour.</p> <p>The session affinity is enabled using &quot;affinity=&lt;METHOD&gt;&quot; parameter. If &quot;ip&quot; is given in &lt;METHOD&gt;, client IP based session affinity is enabled. If &quot;cookie&quot; is given in &lt;METHOD&gt;, cookie based session affinity is enabled. If &quot;none&quot; is given in &lt;METHOD&gt;, session affinity is disabled, and this is the default. The session affinity is enabled per &lt;PATTERN&gt;. If at least one backend has &quot;affinity&quot; parameter, and its &lt;METHOD&gt; is not &quot;none&quot;, session affinity is enabled for all backend servers sharing the same &lt;PATTERN&gt;. It is advised to set &quot;affinity&quot; parameter to all backend explicitly if session affinity is desired. The session affinity may break if one of the backend gets unreachable, or backend settings are reloaded or replaced by API.</p> <p>If &quot;affinity=cookie&quot; is used, the additional configuration is required. &quot;affinity-cookie-name=&lt;NAME&gt;&quot; must be used to specify a name of cookie to use. Optionally, &quot;affinity-cookie-path=&lt;PATH&gt;&quot; can be used to specify a path which cookie is applied. The optional &quot;affinity-cookie-secure=&lt;SECURE&gt;&quot; controls the Secure attribute of a cookie. The default value is &quot;auto&quot;, and the Secure attribute is determined by a request scheme. If a request scheme is &quot;https&quot;, then Secure attribute is set. Otherwise, it is not set. If &lt;SECURE&gt; is &quot;yes&quot;, the Secure attribute is always set. If &lt;SECURE&gt; is &quot;no&quot;, the Secure attribute is always omitted. &quot;affinity-cookie-stickiness=&lt;STICKINESS&gt;&quot; controls stickiness of this affinity. If &lt;STICKINESS&gt; is &quot;loose&quot;, removing or adding a backend server might break the affinity and the request might be forwarded to a different backend server. If &lt;STICKINESS&gt; is &quot;strict&quot;, removing the designated backend server breaks affinity, but adding new backend server does not cause breakage. If the designated backend server becomes unavailable, new backend server is chosen as if the request does not have an affinity cookie. &lt;STICKINESS&gt; defaults to &quot;loose&quot;.</p> <p>By default, name resolution of backend host name is done at start up, or reloading configuration. If &quot;dns&quot; parameter is given, name resolution takes place dynamically. This is useful if backend address changes frequently. If &quot;dns&quot; is given, name resolution of backend host name at start up, or reloading configuration is skipped.</p> <p>If &quot;redirect-if-not-tls&quot; parameter is used, the matched backend requires that frontend connection is TLS encrypted. If it isn't, nghttpx responds to the request with 308 status code, and https URI the client should use instead is included in Location header field. The port number in redirect URI is 443 by default, and can be changed using <b>--redirect-https-port</b> option. If at least one backend has &quot;redirect-if-not-tls&quot; parameter, this feature is enabled for all backend servers sharing the same &lt;PATTERN&gt;. It is advised to set &quot;redirect-if-no-tls&quot; parameter to all backends explicitly if this feature is desired.</p> <p>If &quot;upgrade-scheme&quot; parameter is used along with &quot;tls&quot; parameter, HTTP/2 :scheme pseudo header field is changed to &quot;https&quot; from &quot;http&quot; when forwarding a request to this particular backend. This is a workaround for a backend server which requires &quot;https&quot; :scheme pseudo header field on TLS encrypted connection.</p> <p>&quot;mruby=&lt;PATH&gt;&quot; parameter specifies a path to mruby script file which is invoked when this pattern is matched. All backends which share the same pattern must have the same mruby path.</p> <p>&quot;read-timeout=&lt;DURATION&gt;&quot; and &quot;write-timeout=&lt;DURATION&gt;&quot; parameters specify the read and write timeout of the backend connection when this pattern is matched. All backends which share the same pattern must have the same timeouts. If these timeouts are entirely omitted for a pattern, <b>--backend-read-timeout</b> and <b>--backend-write-timeout</b> are used.</p> <p>&quot;group=&lt;GROUP&gt;&quot; parameter specifies the name of group this backend address belongs to. By default, it belongs to the unnamed default group. The name of group is unique per pattern. &quot;group-weight=&lt;N&gt;&quot; parameter specifies the weight of the group. The higher weight gets more frequently selected by the load balancing algorithm. &lt;N&gt; must be [1, 256] inclusive. The weight 8 has 4 times more weight than 2. &lt;N&gt; must be the same for all addresses which share the same &lt;GROUP&gt;. If &quot;group-weight&quot; is omitted in an address, but the other address which belongs to the same group specifies &quot;group-weight&quot;, its weight is used. If no &quot;group-weight&quot; is specified for all addresses, the weight of a group becomes 1. &quot;group&quot; and &quot;group-weight&quot; are ignored if session affinity is enabled.</p> <p>&quot;weight=&lt;N&gt;&quot; parameter specifies the weight of the backend address inside a group which this address belongs to. The higher weight gets more frequently selected by the load balancing algorithm. &lt;N&gt; must be [1, 256] inclusive. The weight 8 has 4 times more weight than weight 2. If this parameter is omitted, weight becomes 1. &quot;weight&quot; is ignored if session affinity is enabled.</p> <p>If &quot;dnf&quot; parameter is specified, an incoming request is not forwarded to a backend and just consumed along with the request body (actually a backend server never be contacted). It is expected that the HTTP response is generated by mruby script (see &quot;mruby=&lt;PATH&gt;&quot; parameter above). &quot;dnf&quot; is an abbreviation of &quot;do not forward&quot;.</p> <p>Since &quot;;&quot; and &quot;:&quot; are used as delimiter, &lt;PATTERN&gt; must not contain these characters. In order to include &quot;:&quot; in &lt;PATTERN&gt;, one has to specify &quot;%3A&quot; (which is percent-encoded from of &quot;:&quot;) instead. Since &quot;;&quot; has special meaning in shell, the option value must be quoted.</p> <p>Default: <b>127.0.0.1,80</b></p> </dd>
</dl><dl> 
<dt><b>-f, --frontend=(&lt;HOST&gt;,&lt;PORT&gt;|unix:&lt;PATH&gt;)[[;&lt;PARAM&gt;]...]</b></dt> 
<dd>Set frontend host and port. If &lt;HOST&gt; is '*', it assumes all addresses including both IPv4 and IPv6. UNIX domain socket can be specified by prefixing path name with &quot;unix:&quot; (e.g., unix:/var/run/nghttpx.sock). This option can be used multiple times to listen to multiple addresses. <p>This option can take 0 or more parameters, which are described below. Note that &quot;api&quot; and &quot;healthmon&quot; parameters are mutually exclusive.</p> <p>Optionally, TLS can be disabled by specifying &quot;no-tls&quot; parameter. TLS is enabled by default.</p> <p>If &quot;sni-fwd&quot; parameter is used, when performing a match to select a backend server, SNI host name received from the client is used instead of the request host. See <b>--backend</b> option about the pattern match.</p> <p>To make this frontend as API endpoint, specify &quot;api&quot; parameter. This is disabled by default. It is important to limit the access to the API frontend. Otherwise, someone may change the backend server, and break your services, or expose confidential information to the outside the world.</p> <p>To make this frontend as health monitor endpoint, specify &quot;healthmon&quot; parameter. This is disabled by default. Any requests which come through this address are replied with 200 HTTP status, without no body.</p> <p>To accept PROXY protocol version 1 and 2 on frontend connection, specify &quot;proxyproto&quot; parameter. This is disabled by default.</p> <p>To receive HTTP/3 (QUIC) traffic, specify &quot;quic&quot; parameter. It makes nghttpx listen on UDP port rather than TCP port. UNIX domain socket, &quot;api&quot;, and &quot;healthmon&quot; parameters cannot be used with &quot;quic&quot; parameter.</p> <p>Default: <b>*,3000</b></p> </dd>
</dl><dl> 
<dt><b>--backlog=&lt;N&gt;</b></dt> 
<dd>Set listen backlog size. <p>Default: <b>65536</b></p> </dd>
</dl><dl> 
<dt><b>--backend-address-family=(auto|IPv4|IPv6)</b></dt> 
<dd>Specify address family of backend connections. If &quot;auto&quot; is given, both IPv4 and IPv6 are considered. If &quot;IPv4&quot; is given, only IPv4 address is considered. If &quot;IPv6&quot; is given, only IPv6 address is considered. <p>Default: <b>auto</b></p> </dd>
</dl><dl> 
<dt><b>--backend-http-proxy-uri=&lt;URI&gt;</b></dt> 
<dd>Specify proxy URI in the form &lt;http:/&gt;/[&lt;USER&gt;:&lt;PASS&gt;@]&lt;PROXY&gt;:&lt;PORT&gt;. If a proxy requires authentication, specify &lt;USER&gt; and &lt;PASS&gt;. Note that they must be properly percent-encoded. This proxy is used when the backend connection is HTTP/2. First, make a CONNECT request to the proxy and it connects to the backend on behalf of nghttpx. This forms tunnel. After that, nghttpx performs SSL/TLS handshake with the downstream through the tunnel. The timeouts when connecting and making CONNECT request can be specified by <b>--backend-read-timeout</b> and <b>--backend-write-timeout</b> options.</dd>
</dl><h3>Performance</h3> <dl> 
<dt><b>-n, --workers=&lt;N&gt;</b></dt> 
<dd>Set the number of worker threads. <p>Default: <b>1</b></p> </dd>
</dl><dl> 
<dt><b>--single-thread</b></dt> 
<dd>Run everything in one thread inside the worker process. This feature is provided for better debugging experience, or for the platforms which lack thread support. If threading is disabled, this option is always enabled.</dd>
</dl><dl> 
<dt><b>--read-rate=&lt;SIZE&gt;</b></dt> 
<dd>Set maximum average read rate on frontend connection. Setting 0 to this option means read rate is unlimited. <p>Default: <b>0</b></p> </dd>
</dl><dl> 
<dt><b>--read-burst=&lt;SIZE&gt;</b></dt> 
<dd>Set maximum read burst size on frontend connection. Setting 0 to this option means read burst size is unlimited. <p>Default: <b>0</b></p> </dd>
</dl><dl> 
<dt><b>--write-rate=&lt;SIZE&gt;</b></dt> 
<dd>Set maximum average write rate on frontend connection. Setting 0 to this option means write rate is unlimited. <p>Default: <b>0</b></p> </dd>
</dl><dl> 
<dt><b>--write-burst=&lt;SIZE&gt;</b></dt> 
<dd>Set maximum write burst size on frontend connection. Setting 0 to this option means write burst size is unlimited. <p>Default: <b>0</b></p> </dd>
</dl><dl> 
<dt><b>--worker-read-rate=&lt;SIZE&gt;</b></dt> 
<dd>Set maximum average read rate on frontend connection per worker. Setting 0 to this option means read rate is unlimited. Not implemented yet. <p>Default: <b>0</b></p> </dd>
</dl><dl> 
<dt><b>--worker-read-burst=&lt;SIZE&gt;</b></dt> 
<dd>Set maximum read burst size on frontend connection per worker. Setting 0 to this option means read burst size is unlimited. Not implemented yet. <p>Default: <b>0</b></p> </dd>
</dl><dl> 
<dt><b>--worker-write-rate=&lt;SIZE&gt;</b></dt> 
<dd>Set maximum average write rate on frontend connection per worker. Setting 0 to this option means write rate is unlimited. Not implemented yet. <p>Default: <b>0</b></p> </dd>
</dl><dl> 
<dt><b>--worker-write-burst=&lt;SIZE&gt;</b></dt> 
<dd>Set maximum write burst size on frontend connection per worker. Setting 0 to this option means write burst size is unlimited. Not implemented yet. <p>Default: <b>0</b></p> </dd>
</dl><dl> 
<dt><b>--worker-frontend-connections=&lt;N&gt;</b></dt> 
<dd>Set maximum number of simultaneous connections frontend accepts. Setting 0 means unlimited. <p>Default: <b>0</b></p> </dd>
</dl><dl> 
<dt><b>--backend-connections-per-host=&lt;N&gt;</b></dt> 
<dd>Set maximum number of backend concurrent connections (and/or streams in case of HTTP/2) per origin host. This option is meaningful when <b>--http2-proxy</b> option is used. The origin host is determined by authority portion of request URI (or :authority header field for HTTP/2). To limit the number of connections per frontend for default mode, use <b>--backend-connections-per-frontend</b>. <p>Default: <b>8</b></p> </dd>
</dl><dl> 
<dt><b>--backend-connections-per-frontend=&lt;N&gt;</b></dt> 
<dd>Set maximum number of backend concurrent connections (and/or streams in case of HTTP/2) per frontend. This option is only used for default mode. 0 means unlimited. To limit the number of connections per host with <b>--http2-proxy</b> option, use <b>--backend-connections-per-host</b>. <p>Default: <b>0</b></p> </dd>
</dl><dl> 
<dt><b>--rlimit-nofile=&lt;N&gt;</b></dt> 
<dd>Set maximum number of open files (RLIMIT_NOFILE) to &lt;N&gt;. If 0 is given, nghttpx does not set the limit. <p>Default: <b>0</b></p> </dd>
</dl><dl> 
<dt><b>--rlimit-memlock=&lt;N&gt;</b></dt> 
<dd>Set maximum number of bytes of memory that may be locked into RAM. If 0 is given, nghttpx does not set the limit. <p>Default: <b>0</b></p> </dd>
</dl><dl> 
<dt><b>--backend-request-buffer=&lt;SIZE&gt;</b></dt> 
<dd>Set buffer size used to store backend request. <p>Default: <b>16K</b></p> </dd>
</dl><dl> 
<dt><b>--backend-response-buffer=&lt;SIZE&gt;</b></dt> 
<dd>Set buffer size used to store backend response. <p>Default: <b>128K</b></p> </dd>
</dl><dl> 
<dt><b>--fastopen=&lt;N&gt;</b></dt> 
<dd>Enables &quot;TCP Fast Open&quot; for the listening socket and limits the maximum length for the queue of connections that have not yet completed the three-way handshake. If value is 0 then fast open is disabled. <p>Default: <b>0</b></p> </dd>
</dl><dl> 
<dt><b>--no-kqueue</b></dt> 
<dd>Don't use kqueue. This option is only applicable for the platforms which have kqueue. For other platforms, this option will be simply ignored.</dd>
</dl><h3>Timeout</h3> <dl> 
<dt><b>--frontend-http2-idle-timeout=&lt;DURATION&gt;</b></dt> 
<dd>Specify idle timeout for HTTP/2 frontend connection. If no active streams exist for this duration, connection is closed. <p>Default: <b>3m</b></p> </dd>
</dl><dl> 
<dt><b>--frontend-http3-idle-timeout=&lt;DURATION&gt;</b></dt> 
<dd>Specify idle timeout for HTTP/3 frontend connection. If no active streams exist for this duration, connection is closed. <p>Default: <b>3m</b></p> </dd>
</dl><dl> 
<dt><b>--frontend-write-timeout=&lt;DURATION&gt;</b></dt> 
<dd>Specify write timeout for all frontend connections. <p>Default: <b>30s</b></p> </dd>
</dl><dl> 
<dt><b>--frontend-keep-alive-timeout=&lt;DURATION&gt;</b></dt> 
<dd>Specify keep-alive timeout for frontend HTTP/1 connection. <p>Default: <b>1m</b></p> </dd>
</dl><dl> 
<dt><b>--frontend-header-timeout=&lt;DURATION&gt;</b></dt> 
<dd>Specify duration that the server waits for an HTTP request header fields to be received completely. On timeout, HTTP/1 and HTTP/2 connections are closed. For HTTP/3, the stream is shutdown, and the connection itself is left intact. <p>Default: <b>1m</b></p> </dd>
</dl><dl> 
<dt><b>--frontend-stream-read-timeout=&lt;DURATION&gt;</b></dt> 
<dd>Specify read timeout for HTTP/2 and HTTP/3 streams in the frontend connection. 0 means no timeout. <p>Default: <b>0</b></p> </dd>
</dl><dl> 
<dt><b>--frontend-stream-write-timeout=&lt;DURATION&gt;</b></dt> 
<dd>Specify write timeout for HTTP/2 and HTTP/3 streams in the frontend connection. 0 means no timeout. <p>Default: <b>1m</b></p> </dd>
</dl><dl> 
<dt><b>--backend-stream-read-timeout=&lt;DURATION&gt;</b></dt> 
<dd>Specify read timeout for HTTP/2 streams in the backend connection. 0 means no timeout. <p>Default: <b>0</b></p> </dd>
</dl><dl> 
<dt><b>--backend-stream-write-timeout=&lt;DURATION&gt;</b></dt> 
<dd>Specify write timeout for HTTP/2 streams in the backend connection. 0 means no timeout. <p>Default: <b>1m</b></p> </dd>
</dl><dl> 
<dt><b>--backend-read-timeout=&lt;DURATION&gt;</b></dt> 
<dd>Specify read timeout for backend connection. <p>Default: <b>1m</b></p> </dd>
</dl><dl> 
<dt><b>--backend-write-timeout=&lt;DURATION&gt;</b></dt> 
<dd>Specify write timeout for backend connection. <p>Default: <b>30s</b></p> </dd>
</dl><dl> 
<dt><b>--backend-connect-timeout=&lt;DURATION&gt;</b></dt> 
<dd>Specify timeout before establishing TCP connection to backend. <p>Default: <b>30s</b></p> </dd>
</dl><dl> 
<dt><b>--backend-keep-alive-timeout=&lt;DURATION&gt;</b></dt> 
<dd>Specify keep-alive timeout for backend HTTP/1 connection. <p>Default: <b>2s</b></p> </dd>
</dl><dl> 
<dt><b>--listener-disable-timeout=&lt;DURATION&gt;</b></dt> 
<dd>After accepting connection failed, connection listener is disabled for a given amount of time. Specifying 0 disables this feature. <p>Default: <b>30s</b></p> </dd>
</dl><dl> 
<dt><b>--frontend-http2-setting-timeout=&lt;DURATION&gt;</b></dt> 
<dd>Specify timeout before SETTINGS ACK is received from client. <p>Default: <b>10s</b></p> </dd>
</dl><dl> 
<dt><b>--backend-http2-settings-timeout=&lt;DURATION&gt;</b></dt> 
<dd>Specify timeout before SETTINGS ACK is received from backend server. <p>Default: <b>10s</b></p> </dd>
</dl><dl> 
<dt><b>--backend-max-backoff=&lt;DURATION&gt;</b></dt> 
<dd>Specify maximum backoff interval. This is used when doing health check against offline backend (see &quot;fail&quot; parameter in <b>--backend</b> option). It is also used to limit the maximum interval to temporarily disable backend when nghttpx failed to connect to it. These intervals are calculated using exponential backoff, and consecutive failed attempts increase the interval. This option caps its maximum value. <p>Default: <b>2m</b></p> </dd>
</dl><dl> 
<dt><b>--frontend-min-write-rate=&lt;SIZE&gt;</b></dt> 
<dd>Set the minimum rate of stream data that client must read from frontend connection. The &lt;SIZE&gt; specifies the number of bytes per second. If client is unable to read at least the given rate, the connection is closed. The implementation extends the timeout by the stream data to send. Use <b>--frontend-initial-write-rate-timeout</b> to specify the initial timeout. Use <b>--frontend-max-write-rate-timeout</b> to set the maximum timeout. Setting 0 disables this feature. <p>Default: <b>0</b></p> </dd>
</dl><dl> 
<dt><b>--frontend-initial-write-rate-timeout=&lt;DURATION&gt;</b></dt> 
<dd>Set the initial timeout set by <b>--frontend-min-write-rate</b> feature. <p>Default: <b>10s</b></p> </dd>
</dl><dl> 
<dt><b>--frontend-max-write-rate-timeout=&lt;DURATION&gt;</b></dt> 
<dd>Set the maximum timeout set by <b>--frontend-min-write-rate</b> feature. <p>Default: <b>1m</b></p> </dd>
</dl><h3>SSL/TLS</h3> <dl> 
<dt><b>--ciphers=&lt;SUITE&gt;</b></dt> 
<dd>Set allowed cipher list for frontend connection. The format of the string is described in OpenSSL ciphers(1). This option sets cipher suites for TLSv1.2. Use <b>--tls13-ciphers</b> for TLSv1.3. <p>Default: <b>ECDHE-ECDSA-AES128-GCM-SHA256:ECDHE-RSA-AES128-GCM-SHA256:ECDHE-ECDSA-AES256-GCM-SHA384:ECDHE-RSA-AES256-GCM-SHA384:ECDHE-ECDSA-CHACHA20-POLY1305:ECDHE-RSA-CHACHA20-POLY1305:DHE-RSA-AES128-GCM-SHA256:DHE-RSA-AES256-GCM-SHA384</b></p> </dd>
</dl><dl> 
<dt><b>--tls13-ciphers=&lt;SUITE&gt;</b></dt> 
<dd>Set allowed cipher list for frontend connection. The format of the string is described in OpenSSL ciphers(1). This option sets cipher suites for TLSv1.3. Use <b>--ciphers</b> for TLSv1.2. <p>Default: <b>TLS_AES_128_GCM_SHA256:TLS_AES_256_GCM_SHA384:TLS_CHACHA20_POLY1305_SHA256</b></p> </dd>
</dl><dl> 
<dt><b>--client-ciphers=&lt;SUITE&gt;</b></dt> 
<dd>Set allowed cipher list for backend connection. The format of the string is described in OpenSSL ciphers(1). This option sets cipher suites for TLSv1.2. Use <b>--tls13-client-ciphers</b> for TLSv1.3. <p>Default: <b>ECDHE-ECDSA-AES128-GCM-SHA256:ECDHE-RSA-AES128-GCM-SHA256:ECDHE-ECDSA-AES256-GCM-SHA384:ECDHE-RSA-AES256-GCM-SHA384:ECDHE-ECDSA-CHACHA20-POLY1305:ECDHE-RSA-CHACHA20-POLY1305:DHE-RSA-AES128-GCM-SHA256:DHE-RSA-AES256-GCM-SHA384</b></p> </dd>
</dl><dl> 
<dt><b>--tls13-client-ciphers=&lt;SUITE&gt;</b></dt> 
<dd>Set allowed cipher list for backend connection. The format of the string is described in OpenSSL ciphers(1). This option sets cipher suites for TLSv1.3. Use <b>--client-ciphers</b> for TLSv1.2. <p>Default: <b>TLS_AES_128_GCM_SHA256:TLS_AES_256_GCM_SHA384:TLS_CHACHA20_POLY1305_SHA256</b></p> </dd>
</dl><dl> 
<dt><b>--groups=&lt;LIST&gt;</b></dt> 
<dd>Set the supported group list for frontend connections. &lt;LIST&gt; is a colon separated list of group NID or names in the preference order. The supported curves depend on the linked OpenSSL library. This function requires OpenSSL &gt;= 1.0.2. <p>Default: <b>X25519:P-256:P-384:P-521</b></p> </dd>
</dl><dl> 
<dt><b>-k, --insecure</b></dt> 
<dd>Don't verify backend server's certificate if TLS is enabled for backend connections.</dd>
</dl><dl> 
<dt><b>--cacert=&lt;PATH&gt;</b></dt> 
<dd>Set path to trusted CA certificate file. It is used in backend TLS connections to verify peer's certificate. The file must be in PEM format. It can contain multiple certificates. If the linked OpenSSL is configured to load system wide certificates, they are loaded at startup regardless of this option.</dd>
</dl><dl> 
<dt><b>--private-key-passwd-file=&lt;PATH&gt;</b></dt> 
<dd>Path to file that contains password for the server's private key. If none is given and the private key is password protected it'll be requested interactively.</dd>
</dl><dl> 
<dt><b>--subcert=&lt;KEYPATH&gt;:&lt;CERTPATH&gt;[[;&lt;PARAM&gt;]...]</b></dt> 
<dd>Specify additional certificate and private key file. nghttpx will choose certificates based on the hostname indicated by client using TLS SNI extension. If nghttpx is built with OpenSSL &gt;= 1.0.2, the signature algorithms (e.g., ECDSA+SHA256) presented by client are also taken into consideration. This allows nghttpx to send ML-DSA or ECDSA certificate to modern clients, while sending RSA based certificate to older clients. This option can be used multiple times. <p>Additional parameter can be specified in &lt;PARAM&gt;. The available &lt;PARAM&gt; is &quot;sct-dir=&lt;DIR&gt;&quot;.</p> <p>&quot;sct-dir=&lt;DIR&gt;&quot; specifies the path to directory which contains *.sct files for TLS signed_certificate_timestamp extension (RFC 6962). This feature requires OpenSSL &gt;= 1.0.2. See also <b>--tls-sct-dir</b> option.</p> </dd>
</dl><dl> 
<dt><b>--dh-param-file=&lt;PATH&gt;</b></dt> 
<dd>Path to file that contains DH parameters in PEM format. Without this option, DHE cipher suites are not available.</dd>
</dl><dl> 
<dt><b>--alpn-list=&lt;LIST&gt;</b></dt> 
<dd>Comma delimited list of ALPN protocol identifier sorted in the order of preference. That means most desirable protocol comes first. The parameter must be delimited by a single comma only and any white spaces are treated as a part of protocol string. <p>Default: <b>h2,http/1.1</b></p> </dd>
</dl><dl> 
<dt><b>--verify-client</b></dt> 
<dd>Require and verify client certificate.</dd>
</dl><dl> 
<dt><b>--verify-client-cacert=&lt;PATH&gt;</b></dt> 
<dd>Path to file that contains CA certificates to verify client certificate. The file must be in PEM format. It can contain multiple certificates.</dd>
</dl><dl> 
<dt><b>--verify-client-tolerate-expired</b></dt> 
<dd>Accept expired client certificate. Operator should handle the expired client certificate by some means (e.g., mruby script). Otherwise, this option might cause a security risk.</dd>
</dl><dl> 
<dt><b>--client-private-key-file=&lt;PATH&gt;</b></dt> 
<dd>Path to file that contains client private key used in backend client authentication.</dd>
</dl><dl> 
<dt><b>--client-cert-file=&lt;PATH&gt;</b></dt> 
<dd>Path to file that contains client certificate used in backend client authentication.</dd>
</dl><dl> 
<dt><b>--tls-min-proto-version=&lt;VER&gt;</b></dt> 
<dd>Specify minimum SSL/TLS protocol. The name matching is done in case-insensitive manner. The versions between <b>--tls-min-proto-version</b> and <b>--tls-max-proto-version</b> are enabled. If the protocol list advertised by client does not overlap this range, you will receive the error message &quot;unknown protocol&quot;. The available versions are: TLSv1.3 and TLSv1.2 <p>Default: <b>TLSv1.2</b></p> </dd>
</dl><dl> 
<dt><b>--tls-max-proto-version=&lt;VER&gt;</b></dt> 
<dd>Specify maximum SSL/TLS protocol. The name matching is done in case-insensitive manner. The versions between <b>--tls-min-proto-version</b> and <b>--tls-max-proto-version</b> are enabled. If the protocol list advertised by client does not overlap this range, you will receive the error message &quot;unknown protocol&quot;. The available versions are: TLSv1.3 and TLSv1.2 <p>Default: <b>TLSv1.3</b></p> </dd>
</dl><dl> 
<dt><b>--tls-ticket-key-file=&lt;PATH&gt;</b></dt> 
<dd>Path to file that contains random data to construct TLS session ticket parameters. If aes-128-cbc is given in <b>--tls-ticket-key-cipher</b>, the file must contain exactly 48 bytes. If aes-256-cbc is given in <b>--tls-ticket-key-cipher</b>, the file must contain exactly 80 bytes. This options can be used repeatedly to specify multiple ticket parameters. If several files are given, only the first key is used to encrypt TLS session tickets. Other keys are accepted but server will issue new session ticket with first key. This allows session key rotation. Please note that key rotation does not occur automatically. User should rearrange files or change options values and restart nghttpx gracefully. If opening or reading given file fails, all loaded keys are discarded and it is treated as if none of this option is given. If this option is not given or an error occurred while opening or reading a file, key is generated every 1 hour internally and they are valid for 12 hours. This is recommended if ticket key sharing between nghttpx instances is not required.</dd>
</dl><dl> 
<dt><b>--tls-ticket-key-memcached=&lt;HOST&gt;,&lt;PORT&gt;[;tls]</b></dt> 
<dd>Specify address of memcached server to get TLS ticket keys for session resumption. This enables shared TLS ticket key between multiple nghttpx instances. nghttpx does not set TLS ticket key to memcached. The external ticket key generator is required. nghttpx just gets TLS ticket keys from memcached, and use them, possibly replacing current set of keys. It is up to extern TLS ticket key generator to rotate keys frequently. See &quot;TLS SESSION TICKET RESUMPTION&quot; section in manual page to know the data format in memcached entry. Optionally, memcached connection can be encrypted with TLS by specifying &quot;tls&quot; parameter.</dd>
</dl><dl> 
<dt><b>--tls-ticket-key-memcached-address-family=(auto|IPv4|IPv6)</b></dt> 
<dd>Specify address family of memcached connections to get TLS ticket keys. If &quot;auto&quot; is given, both IPv4 and IPv6 are considered. If &quot;IPv4&quot; is given, only IPv4 address is considered. If &quot;IPv6&quot; is given, only IPv6 address is considered. <p>Default: <b>auto</b></p> </dd>
</dl><dl> 
<dt><b>--tls-ticket-key-memcached-interval=&lt;DURATION&gt;</b></dt> 
<dd>Set interval to get TLS ticket keys from memcached. <p>Default: <b>10m</b></p> </dd>
</dl><dl> 
<dt><b>--tls-ticket-key-memcached-max-retry=&lt;N&gt;</b></dt> 
<dd>Set maximum number of consecutive retries before abandoning TLS ticket key retrieval. If this number is reached, the attempt is considered as failure, and &quot;failure&quot; count is incremented by 1, which contributed to the value controlled <b>--tls-ticket-key-memcached-max-fail</b> option. <p>Default: <b>3</b></p> </dd>
</dl><dl> 
<dt><b>--tls-ticket-key-memcached-max-fail=&lt;N&gt;</b></dt> 
<dd>Set maximum number of consecutive failure before disabling TLS ticket until next scheduled key retrieval. <p>Default: <b>2</b></p> </dd>
</dl><dl> 
<dt><b>--tls-ticket-key-cipher=&lt;CIPHER&gt;</b></dt> 
<dd>Specify cipher to encrypt TLS session ticket. Specify either aes-128-cbc or aes-256-cbc. By default, aes-128-cbc is used.</dd>
</dl><dl> 
<dt><b>--tls-ticket-key-memcached-cert-file=&lt;PATH&gt;</b></dt> 
<dd>Path to client certificate for memcached connections to get TLS ticket keys.</dd>
</dl><dl> 
<dt><b>--tls-ticket-key-memcached-private-key-file=&lt;PATH&gt;</b></dt> 
<dd>Path to client private key for memcached connections to get TLS ticket keys.</dd>
</dl><dl> 
<dt><b>--tls-dyn-rec-warmup-threshold=&lt;SIZE&gt;</b></dt> 
<dd>Specify the threshold size for TLS dynamic record size behaviour. During a TLS session, after the threshold number of bytes have been written, the TLS record size will be increased to the maximum allowed (16K). The max record size will continue to be used on the active TLS session. After <b>--tls-dyn-rec-idle-timeout</b> has elapsed, the record size is reduced to 1300 bytes. Specify 0 to always use the maximum record size, regardless of idle period. This behaviour applies to all TLS based frontends, and TLS HTTP/2 backends. <p>Default: <b>1M</b></p> </dd>
</dl><dl> 
<dt><b>--tls-dyn-rec-idle-timeout=&lt;DURATION&gt;</b></dt> 
<dd>Specify TLS dynamic record size behaviour timeout. See <b>--tls-dyn-rec-warmup-threshold</b> for more information. This behaviour applies to all TLS based frontends, and TLS HTTP/2 backends. <p>Default: <b>1s</b></p> </dd>
</dl><dl> 
<dt><b>--no-http2-cipher-block-list</b></dt> 
<dd>Allow block listed cipher suite on frontend HTTP/2 connection. See &lt;https://tools.ietf.org/html/rfc7540#appendix-A&gt; for the complete HTTP/2 cipher suites block list.</dd>
</dl><dl> 
<dt><b>--client-no-http2-cipher-block-list</b></dt> 
<dd>Allow block listed cipher suite on backend HTTP/2 connection. See &lt;https://tools.ietf.org/html/rfc7540#appendix-A&gt; for the complete HTTP/2 cipher suites block list.</dd>
</dl><dl> 
<dt><b>--tls-sct-dir=&lt;DIR&gt;</b></dt> 
<dd>Specifies the directory where *.sct files exist. All *.sct files in &lt;DIR&gt; are read, and sent as extension_data of TLS signed_certificate_timestamp (RFC 6962) to client. These *.sct files are for the certificate specified in positional command-line argument &lt;CERT&gt;, or certificate option in configuration file. For additional certificates, use <b>--subcert</b> option. This option requires OpenSSL &gt;= 1.0.2.</dd>
</dl><dl> 
<dt><b>--psk-secrets=&lt;PATH&gt;</b></dt> 
<dd>Read list of PSK identity and secrets from &lt;PATH&gt;. This is used for frontend connection. The each line of input file is formatted as &lt;identity&gt;:&lt;hex-secret&gt;, where &lt;identity&gt; is PSK identity, and &lt;hex-secret&gt; is secret in hex. An empty line, and line which starts with '#' are skipped. The default enabled cipher list might not contain any PSK cipher suite. In that case, desired PSK cipher suites must be enabled using <b>--ciphers</b> option. The desired PSK cipher suite may be block listed by HTTP/2. To use those cipher suites with HTTP/2, consider to use <b>--no-http2-cipher-block-list</b> option. But be aware its implications.</dd>
</dl><dl> 
<dt><b>--client-psk-secrets=&lt;PATH&gt;</b></dt> 
<dd>Read PSK identity and secrets from &lt;PATH&gt;. This is used for backend connection. The each line of input file is formatted as &lt;identity&gt;:&lt;hex-secret&gt;, where &lt;identity&gt; is PSK identity, and &lt;hex-secret&gt; is secret in hex. An empty line, and line which starts with '#' are skipped. The first identity and secret pair encountered is used. The default enabled cipher list might not contain any PSK cipher suite. In that case, desired PSK cipher suites must be enabled using <b>--client-ciphers</b> option. The desired PSK cipher suite may be block listed by HTTP/2. To use those cipher suites with HTTP/2, consider to use <b>--client-no-http2-cipher-block-list</b> option. But be aware its implications.</dd>
</dl><dl> 
<dt><b>--tls-no-postpone-early-data</b></dt> 
<dd>By default, except for QUIC connections, nghttpx postpones forwarding HTTP requests sent in early data, including those sent in partially in it, until TLS handshake finishes. If all backend server recognizes &quot;Early-Data&quot; header field, using this option makes nghttpx not postpone forwarding request and get full potential of 0-RTT data.</dd>
</dl><dl> 
<dt><b>--tls-max-early-data=&lt;SIZE&gt;</b></dt> 
<dd>Sets the maximum amount of 0-RTT data that server accepts. <p>Default: <b>16K</b></p> </dd>
</dl><dl> 
<dt><b>--tls-ktls</b></dt> 
<dd>Enable ktls.</dd>
</dl><dl> 
<dt><b>--ech-config-file=&lt;PATH&gt;</b></dt> 
<dd>Read Encrypted Client Hello (ECH) server configuration from &lt;PATH&gt;. See <b>--ech-retry-config-file</b> for details.</dd>
</dl><dl> 
<dt><b>--ech-retry-config-file=&lt;PATH&gt;</b></dt> 
<dd>This option and <b>--ech-config-file</b> option read Encrypted Client Hello (ECH) server configuration from &lt;PATH&gt;. If <b>--ech-retry-config-file</b> is used, the configurations are included in the retry configurations. The file format must be PEM ECH file described in RFC 9934. These options can be used repeatedly to read multiple files. <b>--ech-retry-config-file</b> must be used at least once when enabling ECH.</dd>
</dl><h3>HTTP/2</h3> <dl> 
<dt><b>-c, --frontend-http2-max-concurrent-streams=&lt;N&gt;</b></dt> 
<dd>Set the maximum number of the concurrent streams in one frontend HTTP/2 session. <p>Default: <b>100</b></p> </dd>
</dl><dl> 
<dt><b>--backend-http2-max-concurrent-streams=&lt;N&gt;</b></dt> 
<dd>Set the maximum number of the concurrent streams in one backend HTTP/2 session. This sets maximum number of concurrent opened pushed streams. The maximum number of concurrent requests are set by a remote server. <p>Default: <b>100</b></p> </dd>
</dl><dl> 
<dt><b>--frontend-http2-window-size=&lt;SIZE&gt;</b></dt> 
<dd>Sets the per-stream initial window size of HTTP/2 frontend connection. <p>Default: <b>65535</b></p> </dd>
</dl><dl> 
<dt><b>--frontend-http2-connection-window-size=&lt;SIZE&gt;</b></dt> 
<dd>Sets the per-connection window size of HTTP/2 frontend connection. <p>Default: <b>65535</b></p> </dd>
</dl><dl> 
<dt><b>--backend-http2-window-size=&lt;SIZE&gt;</b></dt> 
<dd>Sets the initial window size of HTTP/2 backend connection. <p>Default: <b>65535</b></p> </dd>
</dl><dl> 
<dt><b>--backend-http2-connection-window-size=&lt;SIZE&gt;</b></dt> 
<dd>Sets the per-connection window size of HTTP/2 backend connection. <p>Default: <b>2147483647</b></p> </dd>
</dl><dl> 
<dt><b>--http2-no-cookie-crumbling</b></dt> 
<dd>Don't crumble cookie header field.</dd>
</dl><dl> 
<dt><b>--padding=&lt;N&gt;</b></dt> 
<dd>Add at most &lt;N&gt; bytes to a HTTP/2 frame payload as padding. Specify 0 to disable padding. This option is meant for debugging purpose and not intended to enhance protocol security.</dd>
</dl><dl> 
<dt><b>--no-server-push</b></dt> 
<dd>Disable HTTP/2 server push. Server push is supported by default mode and HTTP/2 frontend via Link header field. It is also supported if both frontend and backend are HTTP/2 in default mode. In this case, server push from backend session is relayed to frontend, and server push via Link header field is also supported.</dd>
</dl><dl> 
<dt><b>--frontend-http2-optimize-write-buffer-size</b></dt> 
<dd>(Experimental) Enable write buffer size optimization in frontend HTTP/2 TLS connection. This optimization aims to reduce write buffer size so that it only contains bytes which can send immediately. This makes server more responsive to prioritized HTTP/2 stream because the buffering of lower priority stream is reduced. This option is only effective on recent Linux platform.</dd>
</dl><dl> 
<dt><b>--frontend-http2-optimize-window-size</b></dt> 
<dd>(Experimental) Automatically tune connection level window size of frontend HTTP/2 TLS connection. If this feature is enabled, connection window size starts with the default window size, 65535 bytes. nghttpx automatically adjusts connection window size based on TCP receiving window size. The maximum window size is capped by the value specified by <b>--frontend-http2-connection-window-size</b>. Since the stream is subject to stream level window size, it should be adjusted using <b>--frontend-http2-window-size</b> option as well. This option is only effective on recent Linux platform.</dd>
</dl><dl> 
<dt><b>--frontend-http2-encoder-dynamic-table-size=&lt;SIZE&gt;</b></dt> 
<dd>Specify the maximum dynamic table size of HPACK encoder in the frontend HTTP/2 connection. The decoder (client) specifies the maximum dynamic table size it accepts. Then the negotiated dynamic table size is the minimum of this option value and the value which client specified. <p>Default: <b>4K</b></p> </dd>
</dl><dl> 
<dt><b>--frontend-http2-decoder-dynamic-table-size=&lt;SIZE&gt;</b></dt> 
<dd>Specify the maximum dynamic table size of HPACK decoder in the frontend HTTP/2 connection. <p>Default: <b>4K</b></p> </dd>
</dl><dl> 
<dt><b>--backend-http2-encoder-dynamic-table-size=&lt;SIZE&gt;</b></dt> 
<dd>Specify the maximum dynamic table size of HPACK encoder in the backend HTTP/2 connection. The decoder (backend) specifies the maximum dynamic table size it accepts. Then the negotiated dynamic table size is the minimum of this option value and the value which backend specified. <p>Default: <b>4K</b></p> </dd>
</dl><dl> 
<dt><b>--backend-http2-decoder-dynamic-table-size=&lt;SIZE&gt;</b></dt> 
<dd>Specify the maximum dynamic table size of HPACK decoder in the backend HTTP/2 connection. <p>Default: <b>4K</b></p> </dd>
</dl><h3>Mode</h3> <dl> 
<dt><b>(default mode)</b></dt> 
<dd>Accept HTTP/2, and HTTP/1.1 over SSL/TLS. &quot;no-tls&quot; parameter is used in <b>--frontend</b> option, accept HTTP/2 and HTTP/1.1 over cleartext TCP. The incoming HTTP/1.1 connection can be upgraded to HTTP/2 through HTTP Upgrade.</dd>
</dl><dl> 
<dt><b>-s, --http2-proxy</b></dt> 
<dd>Like default mode, but enable forward proxy. This is so called HTTP/2 proxy mode.</dd>
</dl><h3>Logging</h3> <dl> 
<dt><b>-L, --log-level=&lt;LEVEL&gt;</b></dt> 
<dd>Set the severity level of log output. &lt;LEVEL&gt; must be one of INFO, NOTICE, WARN, ERROR and FATAL. <p>Default: <b>NOTICE</b></p> </dd>
</dl><dl> 
<dt><b>--accesslog-file=&lt;PATH&gt;</b></dt> 
<dd>Set path to write access log. To reopen file, send USR1 signal to nghttpx.</dd>
</dl><dl> 
<dt><b>--accesslog-syslog</b></dt> 
<dd>Send access log to syslog. If this option is used, <b>--accesslog-file</b> option is ignored.</dd>
</dl><dl> 
<dt><b>--accesslog-format=&lt;FORMAT&gt;</b></dt> 
<dd>Specify format string for access log. The default format is combined format. The following variables are available:</dd>
</dl> <ul> <li>$remote_addr: client IP address.</li> <li>$time_local: local time in Common Log format.</li> <li>$time_iso8601: local time in ISO 8601 format.</li> <li>$request: HTTP request line.</li> <li>$status: HTTP response status code.</li> <li>$body_bytes_sent: the number of bytes sent to client as response body.</li> <li>$http_&lt;VAR&gt;: value of HTTP request header &lt;VAR&gt; where '_' in &lt;VAR&gt; is replaced with '-'.</li> <li>$remote_port: client port.</li> <li>$server_port: server port.</li> <li>$request_time: request processing time in seconds with milliseconds resolution.</li> <li>$pid: PID of the running process.</li> <li>$alpn: ALPN identifier of the protocol which generates the response. For HTTP/1, ALPN is always http/1.1, regardless of minor version.</li> <li>$tls_cipher: cipher used for SSL/TLS connection.</li> <li>$tls_client_fingerprint_sha256: SHA-256 fingerprint of client certificate.</li> <li>$tls_client_fingerprint_sha1: SHA-1 fingerprint of client certificate.</li> <li>$tls_client_subject_name: subject name in client certificate.</li> <li>$tls_client_issuer_name: issuer name in client certificate.</li> <li>$tls_client_serial: serial number in client certificate.</li> <li>$tls_protocol: protocol for SSL/TLS connection.</li> <li>$tls_session_id: session ID for SSL/TLS connection.</li> <li>$tls_session_reused: &quot;r&quot; if SSL/TLS session was reused. Otherwise, &quot;.&quot;</li> <li>$tls_sni: SNI server name for SSL/TLS connection.</li> <li>$tls_ech_accepted: &quot;e&quot; if ECH was accepted in SSL/TLS session. Otherwise, &quot;.&quot;</li> <li>$backend_host: backend host used to fulfill the request. &quot;-&quot; if backend host is not available.</li> <li>$backend_port: backend port used to fulfill the request. &quot;-&quot; if backend host is not available.</li> <li>$method: HTTP method</li> <li>$path: Request path including query. For CONNECT request, authority is recorded.</li> <li>$path_without_query: $path up to the first '?' character. For CONNECT request, authority is recorded.</li> <li>$protocol_version: HTTP version (e.g., HTTP/1.1, HTTP/2)</li>
</ul>
<p>The variable can be enclosed by &quot;{&quot; and &quot;}&quot; for disambiguation (e.g., ${remote_addr}).</p>
<p>Default: <b>$remote_addr - - [$time_local] &quot;$request&quot; $status $body_bytes_sent &quot;$http_referer&quot; &quot;$http_user_agent&quot;</b></p><dl> 
<dt><b>--accesslog-write-early</b></dt> 
<dd>Write access log when response header fields are received from backend rather than when request transaction finishes.</dd>
</dl><dl> 
<dt><b>--errorlog-file=&lt;PATH&gt;</b></dt> 
<dd>Set path to write error log. To reopen file, send USR1 signal to nghttpx. stderr will be redirected to the error log file unless <b>--errorlog-syslog</b> is used. <p>Default: <b>/dev/stderr</b></p> </dd>
</dl><dl> 
<dt><b>--errorlog-syslog</b></dt> 
<dd>Send error log to syslog. If this option is used, <b>--errorlog-file</b> option is ignored.</dd>
</dl><dl> 
<dt><b>--syslog-facility=&lt;FACILITY&gt;</b></dt> 
<dd>Set syslog facility to &lt;FACILITY&gt;. <p>Default: <b>daemon</b></p> </dd>
</dl><h3>HTTP</h3> <dl> 
<dt><b>--add-x-forwarded-for</b></dt> 
<dd>Append X-Forwarded-For header field to the downstream request.</dd>
</dl><dl> 
<dt><b>--strip-incoming-x-forwarded-for</b></dt> 
<dd>Strip X-Forwarded-For header field from inbound client requests.</dd>
</dl><dl> 
<dt><b>--no-add-x-forwarded-proto</b></dt> 
<dd>Don't append additional X-Forwarded-Proto header field to the backend request. If inbound client sets X-Forwarded-Proto, and <b>--no-strip-incoming-x-forwarded-proto</b> option is used, they are passed to the backend.</dd>
</dl><dl> 
<dt><b>--no-strip-incoming-x-forwarded-proto</b></dt> 
<dd>Don't strip X-Forwarded-Proto header field from inbound client requests.</dd>
</dl><dl> 
<dt><b>--add-forwarded=&lt;LIST&gt;</b></dt> 
<dd>Append RFC 7239 Forwarded header field with parameters specified in comma delimited list &lt;LIST&gt;. The supported parameters are &quot;by&quot;, &quot;for&quot;, &quot;host&quot;, and &quot;proto&quot;. By default, the value of &quot;by&quot; and &quot;for&quot; parameters are obfuscated string. See <b>--forwarded-by</b> and <b>--forwarded-for</b> options respectively. Note that nghttpx does not translate non-standard X-Forwarded-* header fields into Forwarded header field, and vice versa.</dd>
</dl><dl> 
<dt><b>--strip-incoming-forwarded</b></dt> 
<dd>Strip Forwarded header field from inbound client requests.</dd>
</dl><dl> 
<dt><b>--forwarded-by=(obfuscated|ip|&lt;VALUE&gt;)</b></dt> 
<dd>Specify the parameter value sent out with &quot;by&quot; parameter of Forwarded header field. If &quot;obfuscated&quot; is given, the string is randomly generated at startup. If &quot;ip&quot; is given, the interface address of the connection, including port number, is sent with &quot;by&quot; parameter. In case of UNIX domain socket, &quot;localhost&quot; is used instead of address and port. User can also specify the static obfuscated string. The limitation is that it must start with &quot;_&quot;, and only consists of character set [A-Za-z0-9._-], as described in RFC 7239. <p>Default: <b>obfuscated</b></p> </dd>
</dl><dl> 
<dt><b>--forwarded-for=(obfuscated|ip)</b></dt> 
<dd>Specify the parameter value sent out with &quot;for&quot; parameter of Forwarded header field. If &quot;obfuscated&quot; is given, the string is randomly generated for each client connection. If &quot;ip&quot; is given, the remote client address of the connection, without port number, is sent with &quot;for&quot; parameter. In case of UNIX domain socket, &quot;localhost&quot; is used instead of address. <p>Default: <b>obfuscated</b></p> </dd>
</dl><dl> 
<dt><b>--no-via</b></dt> 
<dd>Don't append to Via header field. If Via header field is received, it is left unaltered.</dd>
</dl><dl> 
<dt><b>--no-strip-incoming-early-data</b></dt> 
<dd>Don't strip Early-Data header field from inbound client requests.</dd>
</dl><dl> 
<dt><b>--no-location-rewrite</b></dt> 
<dd>Don't rewrite location header field in default mode. When <b>--http2-proxy</b> is used, location header field will not be altered regardless of this option.</dd>
</dl><dl> 
<dt><b>--host-rewrite</b></dt> 
<dd>Rewrite host and :authority header fields in default mode. When <b>--http2-proxy</b> is used, these headers will not be altered regardless of this option.</dd>
</dl><dl> 
<dt><b>--altsvc=&lt;PROTOID,PORT[,HOST,[ORIGIN[,PARAMS]]]&gt;</b></dt> 
<dd>Specify protocol ID, port, host and origin of alternative service. &lt;HOST&gt;, &lt;ORIGIN&gt; and &lt;PARAMS&gt; are optional. Empty &lt;HOST&gt; and &lt;ORIGIN&gt; are allowed and they are treated as nothing is specified. They are advertised in alt-svc header field only in HTTP/1.1 frontend. This option can be used multiple times to specify multiple alternative services. Example: <b>--altsvc</b>=&quot;h2,443,,,ma=3600; persist=1&quot;</dd>
</dl><dl> 
<dt><b>--http2-altsvc=&lt;PROTOID,PORT[,HOST,[ORIGIN[,PARAMS]]]&gt;</b></dt> 
<dd>Just like <b>--altsvc</b> option, but this altsvc is only sent in HTTP/2 frontend.</dd>
</dl><dl> 
<dt><b>--add-request-header=&lt;HEADER&gt;</b></dt> 
<dd>Specify additional header field to add to request header set. The field name must be lowercase. This option just appends header field and won't replace anything already set. This option can be used several times to specify multiple header fields. Example: <b>--add-request-header</b>=&quot;foo: bar&quot;</dd>
</dl><dl> 
<dt><b>--add-response-header=&lt;HEADER&gt;</b></dt> 
<dd>Specify additional header field to add to response header set. The field name must be lowercase. This option just appends header field and won't replace anything already set. This option can be used several times to specify multiple header fields. Example: <b>--add-response-header</b>=&quot;foo: bar&quot;</dd>
</dl><dl> 
<dt><b>--request-header-field-buffer=&lt;SIZE&gt;</b></dt> 
<dd>Set maximum buffer size for incoming HTTP request header field list. This is the sum of header name and value in bytes. If trailer fields exist, they are counted towards this number. <p>Default: <b>64K</b></p> </dd>
</dl><dl> 
<dt><b>--max-request-header-fields=&lt;N&gt;</b></dt> 
<dd>Set maximum number of incoming HTTP request header fields. If trailer fields exist, they are counted towards this number. <p>Default: <b>100</b></p> </dd>
</dl><dl> 
<dt><b>--response-header-field-buffer=&lt;SIZE&gt;</b></dt> 
<dd>Set maximum buffer size for incoming HTTP response header field list. This is the sum of header name and value in bytes. If trailer fields exist, they are counted towards this number. <p>Default: <b>64K</b></p> </dd>
</dl><dl> 
<dt><b>--max-response-header-fields=&lt;N&gt;</b></dt> 
<dd>Set maximum number of incoming HTTP response header fields. If trailer fields exist, they are counted towards this number. <p>Default: <b>500</b></p> </dd>
</dl><dl> 
<dt><b>--error-page=(&lt;CODE&gt;|*)=&lt;PATH&gt;</b></dt> 
<dd>Set file path to custom error page served when nghttpx originally generates HTTP error status code &lt;CODE&gt;. &lt;CODE&gt; must be greater than or equal to 400, and at most 599. If &quot;*&quot; is used instead of &lt;CODE&gt;, it matches all HTTP status code. If error status code comes from backend server, the custom error pages are not used.</dd>
</dl><dl> 
<dt><b>--server-name=&lt;NAME&gt;</b></dt> 
<dd>Change server response header field value to &lt;NAME&gt;. <p>Default: <b>nghttpx</b></p> </dd>
</dl><dl> 
<dt><b>--no-server-rewrite</b></dt> 
<dd>Don't rewrite server header field in default mode. When <b>--http2-proxy</b> is used, these headers will not be altered regardless of this option.</dd>
</dl><dl> 
<dt><b>--redirect-https-port=&lt;PORT&gt;</b></dt> 
<dd>Specify the port number which appears in Location header field when redirect to HTTPS URI is made due to &quot;redirect-if-not-tls&quot; parameter in <b>--backend</b> option. <p>Default: <b>443</b></p> </dd>
</dl><dl> 
<dt><b>--require-http-scheme</b></dt> 
<dd>Always require http or https scheme in HTTP request. It also requires that https scheme must be used for an encrypted connection. Otherwise, http scheme must be used. This option is recommended for a server deployment which directly faces clients and the services it provides only require http or https scheme.</dd>
</dl><h3>API</h3> <dl> 
<dt><b>--api-max-request-body=&lt;SIZE&gt;</b></dt> 
<dd>Set the maximum size of request body for API request. <p>Default: <b>32M</b></p> </dd>
</dl><h3>DNS</h3> <dl> 
<dt><b>--dns-cache-timeout=&lt;DURATION&gt;</b></dt> 
<dd>Set duration that cached DNS results remain valid. Note that nghttpx caches the unsuccessful results as well. <p>Default: <b>10s</b></p> </dd>
</dl><dl> 
<dt><b>--dns-lookup-timeout=&lt;DURATION&gt;</b></dt> 
<dd>Set timeout that DNS server is given to respond to the initial DNS query. For the 2nd and later queries, server is given time based on this timeout, and it is scaled linearly. <p>Default: <b>250ms</b></p> </dd>
</dl><dl> 
<dt><b>--dns-max-try=&lt;N&gt;</b></dt> 
<dd>Set the number of DNS query before nghttpx gives up name lookup. <p>Default: <b>3</b></p> </dd>
</dl><dl> 
<dt><b>--frontend-max-requests=&lt;N&gt;</b></dt> 
<dd>The number of requests that single frontend connection can process. For HTTP/2, this is the number of streams in one HTTP/2 connection. For HTTP/1, this is the number of keep alive requests. This is hint to nghttpx, and it may allow additional few requests. The default value is unlimited.</dd>
</dl><h3>Debug</h3> <dl> 
<dt><b>--frontend-http2-dump-request-header=&lt;PATH&gt;</b></dt> 
<dd>Dumps request headers received by HTTP/2 frontend to the file denoted in &lt;PATH&gt;. The output is done in HTTP/1 header field format and each header block is followed by an empty line. This option is not thread safe and MUST NOT be used with option <b>-n</b>&lt;N&gt;, where &lt;N&gt; &gt;= 2.</dd>
</dl><dl> 
<dt><b>--frontend-http2-dump-response-header=&lt;PATH&gt;</b></dt> 
<dd>Dumps response headers sent from HTTP/2 frontend to the file denoted in &lt;PATH&gt;. The output is done in HTTP/1 header field format and each header block is followed by an empty line. This option is not thread safe and MUST NOT be used with option <b>-n</b>&lt;N&gt;, where &lt;N&gt; &gt;= 2.</dd>
</dl><dl> 
<dt><b>-o, --frontend-frame-debug</b></dt> 
<dd>Print HTTP/2 frames in frontend to stderr. This option is not thread safe and MUST NOT be used with option <b>-n</b>=N, where N &gt;= 2.</dd>
</dl><h3>Process</h3> <dl> 
<dt><b>-D, --daemon</b></dt> 
<dd>Run in a background. If <b>-D</b> is used, the current working directory is changed to '<i>/</i>'.</dd>
</dl><dl> 
<dt><b>--pid-file=&lt;PATH&gt;</b></dt> 
<dd>Set path to save PID of this program.</dd>
</dl><dl> 
<dt><b>--user=&lt;USER&gt;</b></dt> 
<dd>Run this program as &lt;USER&gt;. This option is intended to be used to drop root privileges.</dd>
</dl><dl> 
<dt><b>--single-process</b></dt> 
<dd>Run this program in a single process mode for debugging purpose. Without this option, nghttpx creates at least 2 processes: main and worker processes. If this option is used, main and worker are unified into a single process. nghttpx still spawns additional process if neverbleed is used. In the single process mode, the signal handling feature is disabled.</dd>
</dl><dl> 
<dt><b>--max-worker-processes=&lt;N&gt;</b></dt> 
<dd>The maximum number of worker processes. nghttpx spawns new worker process when it reloads its configuration. The previous worker process enters graceful termination period and will terminate when it finishes handling the existing connections. However, if reloading configurations happen very frequently, the worker processes might be piled up if they take a bit long time to finish the existing connections. With this option, if the number of worker processes exceeds the given value, the oldest worker process is terminated immediately. Specifying 0 means no limit and it is the default behaviour.</dd>
</dl><dl> 
<dt><b>--worker-process-grace-shutdown-period=&lt;DURATION&gt;</b></dt> 
<dd>Maximum period for a worker process to terminate gracefully. When a worker process enters in graceful shutdown period (e.g., when nghttpx reloads its configuration) and it does not finish handling the existing connections in the given period of time, it is immediately terminated. Specifying 0 means no limit and it is the default behaviour.</dd>
</dl><h3>Scripting</h3> <dl> 
<dt><b>--mruby-file=&lt;PATH&gt;</b></dt> 
<dd>Set mruby script file</dd>
</dl><dl> 
<dt><b>--ignore-per-pattern-mruby-error</b></dt> 
<dd>Ignore mruby compile error for per-pattern mruby script file. If error occurred, it is treated as if no mruby file were specified for the pattern.</dd>
</dl><h3>HTTP/3 and QUIC</h3> <dl> 
<dt><b>--frontend-quic-idle-timeout=&lt;DURATION&gt;</b></dt> 
<dd>Specify an idle timeout for QUIC connection. <p>Default: <b>30s</b></p> </dd>
</dl><dl> 
<dt><b>--frontend-quic-debug-log</b></dt> 
<dd>Output QUIC debug log to <i>/dev/stderr.</i></dd>
</dl><dl> 
<dt><b>--quic-bpf-program-file=&lt;PATH&gt;</b></dt> 
<dd>Specify a path to eBPF program file reuseport_kern.o to direct an incoming QUIC UDP datagram to a correct socket. <p>Default: <b>/usr/local/lib/nghttp2/reuseport_kern.o</b></p> </dd>
</dl><dl> 
<dt><b>--frontend-quic-early-data</b></dt> 
<dd>Enable early data on frontend QUIC connections. nghttpx sends &quot;Early-Data&quot; header field to a backend server if a request is received in early data and handshake has not finished. All backend servers should deal with possibly replayed requests.</dd>
</dl><dl> 
<dt><b>--frontend-quic-qlog-dir=&lt;DIR&gt;</b></dt> 
<dd>Specify a directory where a qlog file is written for frontend QUIC connections. A qlog file is created per each QUIC connection. The file name is ISO8601 basic format, followed by &quot;-&quot;, server Source Connection ID and &quot;.sqlog&quot;.</dd>
</dl><dl> 
<dt><b>--frontend-quic-require-token</b></dt> 
<dd>Require an address validation token for a frontend QUIC connection. Server sends a token in Retry packet or NEW_TOKEN frame in the previous connection.</dd>
</dl><dl> 
<dt><b>--frontend-quic-congestion-controller=&lt;CC&gt;</b></dt> 
<dd>Specify a congestion controller algorithm for a frontend QUIC connection. &lt;CC&gt; should be either &quot;cubic&quot; or &quot;bbr&quot;. <p>Default: <b>cubic</b></p> </dd>
</dl><dl> 
<dt><b>--frontend-quic-secret-file=&lt;PATH&gt;</b></dt> 
<dd>Path to file that contains secure random data to be used as QUIC keying materials. It is used to derive keys for encrypting tokens and Connection IDs. It is not used to encrypt QUIC packets. Each line of this file must contain exactly 136 bytes hex-encoded string (when decoded the byte string is 68 bytes long). The first 3 bits of decoded byte string are used to identify the keying material. An empty line or a line which starts '#' is ignored. The file can contain more than one keying materials. Because the identifier is 3 bits, at most 8 keying materials are read and the remaining data is discarded. The first keying material in the file is primarily used for encryption and decryption for new connection. The other ones are used to decrypt data for the existing connections. Specifying multiple keying materials enables key rotation. Please note that key rotation does not occur automatically. User should update files or change options values and restart nghttpx gracefully. If opening or reading given file fails, all loaded keying materials are discarded and it is treated as if none of this option is given. If this option is not given or an error occurred while opening or reading a file, a keying material is generated internally on startup and reload.</dd>
</dl><dl> 
<dt><b>--quic-server-id=&lt;HEXSTRING&gt;</b></dt> 
<dd>Specify server ID encoded in Connection ID to identify this particular server instance. Connection ID is encrypted and this part is not visible in public. It must be 4 bytes long and must be encoded in hex string (which is 8 bytes long). If this option is omitted, a random server ID is generated on startup and configuration reload.</dd>
</dl><dl> 
<dt><b>--frontend-quic-initial-rtt=&lt;DURATION&gt;</b></dt> 
<dd>Specify the initial RTT of the frontend QUIC connection. <p>Default: <b>333ms</b></p> </dd>
</dl><dl> 
<dt><b>--no-quic-bpf</b></dt> 
<dd>Disable eBPF.</dd>
</dl><dl> 
<dt><b>--frontend-http3-window-size=&lt;SIZE&gt;</b></dt> 
<dd>Sets the per-stream initial window size of HTTP/3 frontend connection. <p>Default: <b>256K</b></p> </dd>
</dl><dl> 
<dt><b>--frontend-http3-connection-window-size=&lt;SIZE&gt;</b></dt> 
<dd>Sets the per-connection window size of HTTP/3 frontend connection. <p>Default: <b>1M</b></p> </dd>
</dl><dl> 
<dt><b>--frontend-http3-max-window-size=&lt;SIZE&gt;</b></dt> 
<dd>Sets the maximum per-stream window size of HTTP/3 frontend connection. The window size is adjusted based on the receiving rate of stream data. The initial value is the value specified by <b>--frontend-http3-window-size</b> and the window size grows up to &lt;SIZE&gt; bytes. <p>Default: <b>6M</b></p> </dd>
</dl><dl> 
<dt><b>--frontend-http3-max-connection-window-size=&lt;SIZE&gt;</b></dt> 
<dd>Sets the maximum per-connection window size of HTTP/3 frontend connection. The window size is adjusted based on the receiving rate of stream data. The initial value is the value specified by <b>--frontend-http3-connection-window-size</b> and the window size grows up to &lt;SIZE&gt; bytes. <p>Default: <b>8M</b></p> </dd>
</dl><dl> 
<dt><b>--frontend-http3-max-concurrent-streams=&lt;N&gt;</b></dt> 
<dd>Set the maximum number of the concurrent streams in one frontend HTTP/3 connection. <p>Default: <b>100</b></p> </dd>
</dl><h3>Misc</h3> <dl> 
<dt><b>--conf=&lt;PATH&gt;</b></dt> 
<dd>Load configuration from &lt;PATH&gt;. Please note that nghttpx always tries to read the default configuration file if <b>--conf</b> is not given. <p>Default: <b>/etc/nghttpx/nghttpx.conf</b></p> </dd>
</dl><dl> 
<dt><b>--include=&lt;PATH&gt;</b></dt> 
<dd>Load additional configurations from &lt;PATH&gt;. File &lt;PATH&gt; is read when configuration parser encountered this option. This option can be used multiple times, or even recursively.</dd>
</dl><dl> 
<dt><b>-v, --version</b></dt> 
<dd>Print version and exit.</dd>
</dl><dl> 
<dt><b>-h, --help</b></dt> 
<dd>Print this help and exit.</dd>
</dl><p>The &lt;SIZE&gt; argument is an integer and an optional unit (e.g., 10K is 10 * 1024). Units are K, M and G (powers of 1024).</p>
<p>The &lt;DURATION&gt; argument is an integer and an optional unit (e.g., 1s is 1 second and 500ms is 500 milliseconds). Units are h, m, s or ms (hours, minutes, seconds and milliseconds, respectively). If a unit is omitted, a second is used as unit.</p> <h2>FILES</h2> <dl> 
<dt><b><i>/etc/nghttpx/nghttpx.conf</i></b></dt> 
<dd>The default configuration file path nghttpx searches at startup. The configuration file path can be changed using <b>--conf</b> option. <p>Those lines which are staring <b>#</b> are treated as comment.</p> <p>The option name in the configuration file is the long command-line option name with leading <b>--</b> stripped (e.g., <b>frontend</b>). Put <b>=</b> between option name and value. Don't put extra leading or trailing spaces.</p> <p>When specifying arguments including characters which have special meaning to a shell, we usually use quotes so that shell does not interpret them. When writing this configuration file, quotes for this purpose must not be used. For example, specify additional request header field, do this:</p> </dd>
</dl> 
<pre>add-request-header=foo: bar
</pre>
<p>instead of:</p> 
<pre>add-request-header=&quot;foo: bar&quot;
</pre>
<p>The options which do not take argument in the command-line <i>take</i> argument in the configuration file. Specify <b>yes</b> as an argument (e.g., <b>http2-proxy=yes</b>). If other string is given, it is ignored.</p>
<p>To specify private key and certificate file which are given as positional arguments in command-line, use <b>private-key-file</b> and <b>certificate-file</b>.</p>
<p><b>--conf</b> option cannot be used in the configuration file and will be ignored if specified.</p>
<dl> 
<dt><b>Error log</b></dt> 
<dd>Error log is written to stderr by default. It can be configured using <b>--errorlog-file</b>. The format of log message is as follows: <p>&lt;datetime&gt; &lt;main-pid&gt; &lt;current-pid&gt; &lt;thread-id&gt; &lt;level&gt; (&lt;filename&gt;:&lt;line&gt;) &lt;msg&gt;</p> </dd>
</dl> <dl> 
<dt><b>&lt;datetime&gt;</b></dt> 
<dd>It is a combination of date and time when the log is written. It is in ISO 8601 format.</dd> 
<dt><b>&lt;main-pid&gt;</b></dt> 
<dd>It is a main process ID.</dd> 
<dt><b>&lt;current-pid&gt;</b></dt> 
<dd>It is a process ID which writes this log.</dd> 
<dt><b>&lt;thread-id&gt;</b></dt> 
<dd>It is a thread ID which writes this log. It would be unique within &lt;current-pid&gt;.</dd> 
<dt><b>&lt;filename&gt; and &lt;line&gt;</b></dt> 
<dd>They are source file name, and line number which produce this log.</dd> 
<dt><b>&lt;msg&gt;</b></dt> 
<dd>It is a log message body.</dd>
</dl>
<h2>SIGNALS</h2> <dl> 
<dt><b>SIGQUIT</b></dt> 
<dd>Shutdown gracefully. First accept pending connections and stop accepting connection. After all connections are handled, nghttpx exits.</dd> 
<dt><b>SIGHUP</b></dt> 
<dd>Reload configuration file given in <b>--conf</b>.</dd> 
<dt><b>SIGUSR1</b></dt> 
<dd>Reopen log files.</dd>
</dl><p>SIGUSR2</p> <p>Fork and execute nghttpx. It will execute the binary in the same path with same command-line arguments and environment variables. As of nghttpx version 1.20.0, the new main process sends SIGQUIT to the original main process when it is ready to serve requests. For the earlier versions of nghttpx, user has to send SIGQUIT to the original main process.</p><p>The difference between SIGUSR2 (+ SIGQUIT) and SIGHUP is that former is usually used to execute new binary, and the main process is newly spawned. On the other hand, the latter just reloads configuration file, and the same main process continues to exist.</p>
<p><b>Note:</b></p> <p>nghttpx consists of multiple processes: one process for processing these signals, and another one for processing requests. The former spawns the latter. The former is called main process, and the latter is called worker process. If neverbleed is enabled, the worker process spawns neverbleed daemon process which does RSA key processing. The above signal must be sent to the main process. If the other processes received one of them, it is ignored. This behaviour of these processes may change in the future release. In other words, in the future release, the processes other than main process may terminate upon the reception of these signals. Therefore these signals should not be sent to the processes other than main process.</p><h2>SERVER PUSH</h2>
<p>nghttpx supports HTTP/2 server push in default mode with Link header field. nghttpx looks for Link header field (RFC 5988 &lt;http://tools.ietf.org/html/rfc5988&gt;) in response headers from backend server and extracts URI-reference with parameter <b>rel=preload</b> (see preload &lt;http://w3c.github.io/preload/#interoperability-with-http-link-header&gt;) and pushes those URIs to the frontend client. Here is a sample Link header field to initiate server push:</p> 
<pre>Link: &lt;/fonts/font.woff&gt;; rel=preload
Link: &lt;/css/theme.css&gt;; rel=preload
</pre>
<p>Currently, the following restriction is applied for server push:</p> <dl> 
<dt>1.</dt> 
<dd>The associated stream must have method &quot;GET&quot; or &quot;POST&quot;. The associated stream's status code must be 200.</dd>
</dl><p>This limitation may be loosened in the future release.</p>
<p>nghttpx also supports server push if both frontend and backend are HTTP/2 in default mode. In this case, in addition to server push via Link header field, server push from backend is forwarded to frontend HTTP/2 session.</p>
<p>HTTP/2 server push will be disabled if <b>--http2-proxy</b> is used.</p> <h2>UNIX DOMAIN SOCKET</h2>
<p>nghttpx supports UNIX domain socket with a filename for both frontend and backend connections.</p>
<p>Please note that current nghttpx implementation does not delete a socket with a filename. And on start up, if nghttpx detects that the specified socket already exists in the file system, nghttpx first deletes it. However, if SIGUSR2 is used to execute new binary and both old and new configurations use same filename, new binary does not delete the socket and continues to use it.</p> <h2>TLS SESSION RESUMPTION</h2>
<p>nghttpx supports TLS session resumption through both session ID and session ticket.</p> <h3>SESSION ID RESUMPTION</h3>
<p>By default, session ID is shared by all worker threads.</p> <h3>TLS SESSION TICKET RESUMPTION</h3>
<p>By default, session ticket is shared by all worker threads. The automatic key rotation is also enabled by default. Every an hour, new encryption key is generated, and previous encryption key becomes decryption only key. We set session timeout to 12 hours, and thus we keep at most 12 keys.</p>
<p>If <b>--tls-ticket-key-memcached</b> is given, encryption keys are retrieved from memcached. nghttpx just reads keys from memcached; one has to deploy key generator program to update keys frequently (e.g., every 1 hour). The example key generator tlsticketupdate.go is available under contrib directory in nghttp2 archive. The memcached entry key is <b>nghttpx:tls-ticket-key</b>. The data format stored in memcached is the binary format described below:</p> 
<pre>+--------------+-------+----------------+
| VERSION (4)  |LEN (2)|KEY(48 or 80) ...
+--------------+-------+----------------+
               ^                        |
               |                        |
               +------------------------+
               (LEN, KEY) pair can be repeated
</pre>
<p>All numbers in the above figure is bytes. All integer fields are network byte order.</p>
<p>First 4 bytes integer VERSION field, which must be 1. The 2 bytes integer LEN field gives the length of following KEY field, which contains key. If <b>--tls-ticket-key-cipher</b>=aes-128-cbc is used, LEN must be 48. If <b>--tls-ticket-key-cipher</b>=aes-256-cbc is used, LEN must be 80. LEN and KEY pair can be repeated multiple times to store multiple keys. The key appeared first is used as encryption key. All the remaining keys are used as decryption only.</p>
<p>By default, connections to memcached server are not encrypted. To enable encryption, use <b>tls</b> keyword in <b>--tls-ticket-key-memcached</b> option.</p>
<p>If <b>--tls-ticket-key-file</b> is given, encryption key is read from the given file. In this case, nghttpx does not rotate key automatically. To rotate key, one has to restart nghttpx (see SIGNALS).</p> <h2>CERTIFICATE TRANSPARENCY</h2>
<p>nghttpx supports TLS <b>signed_certificate_timestamp</b> extension (RFC 6962 &lt;https://tools.ietf.org/html/rfc6962&gt;). The relevant options are <b>--tls-sct-dir</b> and <b>sct-dir</b> parameter in <b>--subcert</b>. They takes a directory, and nghttpx reads all files whose extension is <b>.sct</b> under the directory. The <b>*.sct</b> files are encoded as <b>SignedCertificateTimestamp</b> struct described in section 3.2 of RFC 69662 &lt;https://tools.ietf.org/html/rfc6962#section-3.2&gt;. This format is the same one used by nginx-ct &lt;https://github.com/grahamedgecombe/nginx-ct&gt; and mod_ssl_ct &lt;https://httpd.apache.org/docs/trunk/mod/mod_ssl_ct.html&gt;. ct-submit &lt;https://github.com/grahamedgecombe/ct-submit&gt; can be used to submit certificates to log servers, and obtain the <b>SignedCertificateTimestamp</b> struct which can be used with nghttpx.</p> <h2>MRUBY SCRIPTING</h2>
<p><b>Warning:</b></p> <p>The current mruby extension API is experimental and not frozen. The API is subject to change in the future release.</p><p><b>Warning:</b></p> <p>Almost all string value returned from method, or attribute is a fresh new mruby string, which involves memory allocation, and copies. Therefore, it is strongly recommended to store a return value in a local variable, and use it, instead of calling method or accessing attribute repeatedly.</p><p>nghttpx allows users to extend its capability using mruby scripts. nghttpx has 2 hook points to execute mruby script: request phase and response phase. The request phase hook is invoked after all request header fields are received from client. The response phase hook is invoked after all response header fields are received from backend server. These hooks allows users to modify header fields, or common HTTP variables, like authority or request path, and even return custom response without forwarding request to backend servers.</p>
<p>There are 2 levels of mruby script invocations: global and per-pattern. The global mruby script is set by <b>--mruby-file</b> option and is called for all requests. The per-pattern mruby script is set by &quot;mruby&quot; parameter in <b>-b</b> option. It is invoked for a request which matches the particular pattern. The order of hook invocation is: global request phase hook, per-pattern request phase hook, per-pattern response phase hook, and finally global response phase hook. If a hook returns a response, any later hooks are not invoked. The global request hook is invoked before the pattern matching is made and changing request path may affect the pattern matching.</p>
<p>Please note that request and response hooks of per-pattern mruby script for a single request might not come from the same script. This might happen after a request hook is executed, backend failed for some reason, and at the same time, backend configuration is replaced by API request, and then the request uses new configuration on retry. The response hook from new configuration, if it is specified, will be invoked.</p>
<p>The all mruby script will be evaluated once per thread on startup, and it must instantiate object and evaluate it as the return value (e.g., <b>App.new</b>). This object is called app object. If app object defines <b>on_req</b> method, it is called with <b>Nghttpx::Env</b> object on request hook. Similarly, if app object defines <b>on_resp</b> method, it is called with <b>Nghttpx::Env</b> object on response hook. For each method invocation, user can can access <b>Nghttpx::Request</b> and <b>Nghttpx::Response</b> objects via <b>Nghttpx::Env#req</b> and <b>Nghttpx::Env#resp</b> respectively.</p> <dl> 
<dt><b>Nghttpx::REQUEST_PHASE</b></dt> 
<dd>Constant to represent request phase.</dd>
</dl><dl> 
<dt><b>Nghttpx::RESPONSE_PHASE</b></dt> 
<dd>Constant to represent response phase.</dd>
</dl><dl> 
<dt><b>class Nghttpx::Env</b></dt> 
<dd>Object to represent current request specific context.</dd>
</dl> <dl> 
<dt><b>attribute [R] req</b></dt> 
<dd>Return <b>Request</b> object.</dd>
</dl>

<dl> 
<dt><b>attribute [R] resp</b></dt> 
<dd>Return <b>Response</b> object.</dd>
</dl>

<dl> 
<dt><b>attribute [R] ctx</b></dt> 
<dd>Return Ruby hash object. It persists until request finishes. So values set in request phase hook can be retrieved in response phase hook.</dd>
</dl>

<dl> 
<dt><b>attribute [R] phase</b></dt> 
<dd>Return the current phase.</dd>
</dl>

<dl> 
<dt><b>attribute [R] remote_addr</b></dt> 
<dd>Return IP address of a remote client. If connection is made via UNIX domain socket, this returns the string &quot;localhost&quot;.</dd>
</dl>

<dl> 
<dt><b>attribute [R] server_addr</b></dt> 
<dd>Return address of server that accepted the connection. This is a string which specified in <b>--frontend</b> option, excluding port number, and not a resolved IP address. For UNIX domain socket, this is a path to UNIX domain socket.</dd>
</dl>

<dl> 
<dt><b>attribute [R] server_port</b></dt> 
<dd>Return port number of the server frontend which accepted the connection from client.</dd>
</dl>

<dl> 
<dt><b>attribute [R] tls_used</b></dt> 
<dd>Return true if TLS is used on the connection.</dd>
</dl>

<dl> 
<dt><b>attribute [R] tls_sni</b></dt> 
<dd>Return the TLS SNI value which client sent in this connection.</dd>
</dl>

<dl> 
<dt><b>attribute [R] tls_client_fingerprint_sha256</b></dt> 
<dd>Return the SHA-256 fingerprint of a client certificate.</dd>
</dl>

<dl> 
<dt><b>attribute [R] tls_client_fingerprint_sha1</b></dt> 
<dd>Return the SHA-1 fingerprint of a client certificate.</dd>
</dl>

<dl> 
<dt><b>attribute [R] tls_client_issuer_name</b></dt> 
<dd>Return the issuer name of a client certificate.</dd>
</dl>

<dl> 
<dt><b>attribute [R] tls_client_subject_name</b></dt> 
<dd>Return the subject name of a client certificate.</dd>
</dl>

<dl> 
<dt><b>attribute [R] tls_client_serial</b></dt> 
<dd>Return the serial number of a client certificate.</dd>
</dl>

<dl> 
<dt><b>attribute [R] tls_client_not_before</b></dt> 
<dd>Return the start date of a client certificate in seconds since the epoch.</dd>
</dl>

<dl> 
<dt><b>attribute [R] tls_client_not_after</b></dt> 
<dd>Return the end date of a client certificate in seconds since the epoch.</dd>
</dl>

<dl> 
<dt><b>attribute [R] tls_cipher</b></dt> 
<dd>Return a TLS cipher negotiated in this connection.</dd>
</dl>

<dl> 
<dt><b>attribute [R] tls_protocol</b></dt> 
<dd>Return a TLS protocol version negotiated in this connection.</dd>
</dl>

<dl> 
<dt><b>attribute [R] tls_session_id</b></dt> 
<dd>Return a session ID for this connection in hex string.</dd>
</dl>

<dl> 
<dt><b>attribute [R] tls_session_reused</b></dt> 
<dd>Return true if, and only if a SSL/TLS session is reused.</dd>
</dl>

<dl> 
<dt><b>attribute [R] alpn</b></dt> 
<dd>Return ALPN identifier negotiated in this connection.</dd>
</dl>

<dl> 
<dt><b>attribute [R] tls_handshake_finished</b></dt> 
<dd>Return true if SSL/TLS handshake has finished. If it returns false in the request phase hook, the request is received in TLSv1.3 early data (0-RTT) and might be vulnerable to the replay attack. nghttpx will send Early-Data header field to backend servers to indicate this.</dd>
</dl>
<dl> 
<dt><b>class Nghttpx::Request</b></dt> 
<dd>Object to represent request from client. The modification to Request object is allowed only in request phase hook.</dd>
</dl> <dl> 
<dt><b>attribute [R] http_version_major</b></dt> 
<dd>Return HTTP major version.</dd>
</dl>

<dl> 
<dt><b>attribute [R] http_version_minor</b></dt> 
<dd>Return HTTP minor version.</dd>
</dl>

<dl> 
<dt><b>attribute [R/W] method</b></dt> 
<dd>HTTP method. On assignment, copy of given value is assigned. We don't accept arbitrary method name. We will document them later, but well known methods, like GET, PUT and POST, are all supported.</dd>
</dl>

<dl> 
<dt><b>attribute [R/W] authority</b></dt> 
<dd>Authority (i.e., example.org), including optional port component . On assignment, copy of given value is assigned.</dd>
</dl>

<dl> 
<dt><b>attribute [R/W] scheme</b></dt> 
<dd>Scheme (i.e., http, https). On assignment, copy of given value is assigned.</dd>
</dl>

<dl> 
<dt><b>attribute [R/W] path</b></dt> 
<dd>Request path, including query component (i.e., /index.html). On assignment, copy of given value is assigned. The path does not include authority component of URI. This may include query component. nghttpx makes certain normalization for path. It decodes percent-encoding for unreserved characters (see &lt;https://tools.ietf.org/html/rfc3986#section-2.3&gt;), and resolves &quot;..&quot; and &quot;.&quot;. But it may leave characters which should be percent-encoded as is. So be careful when comparing path against desired string.</dd>
</dl>

<dl> 
<dt><b>attribute [R] headers</b></dt> 
<dd>Return Ruby hash containing copy of request header fields. Changing values in returned hash does not change request header fields actually used in request processing. Use <b>Nghttpx::Request#add_header</b> or <b>Nghttpx::Request#set_header</b> to change request header fields.</dd>
</dl>

<dl> 
<dt><b>add_header(key, value)</b></dt> 
<dd>Add header entry associated with key. The value can be single string or array of string. It does not replace any existing values associated with key.</dd>
</dl>

<dl> 
<dt><b>set_header(key, value)</b></dt> 
<dd>Set header entry associated with key. The value can be single string or array of string. It replaces any existing values associated with key.</dd>
</dl>

<dl> 
<dt><b>clear_headers()</b></dt> 
<dd>Clear all existing request header fields.</dd>
</dl>

<dl> 
<dt><b>push(uri)</b></dt> 
<dd>Initiate to push resource identified by <i>uri</i>. Only HTTP/2 protocol supports this feature. For the other protocols, this method is noop. <i>uri</i> can be absolute URI, absolute path or relative path to the current request. For absolute or relative path, scheme and authority are inherited from the current request. Currently, method is always GET. nghttpx will issue request to backend servers to fulfill this request. The request and response phase hooks will be called for pushed resource as well.</dd>
</dl>
<dl> 
<dt><b>class Nghttpx::Response</b></dt> 
<dd>Object to represent response from backend server.</dd>
</dl> <dl> 
<dt><b>attribute [R] http_version_major</b></dt> 
<dd>Return HTTP major version.</dd>
</dl>

<dl> 
<dt><b>attribute [R] http_version_minor</b></dt> 
<dd>Return HTTP minor version.</dd>
</dl>

<dl> 
<dt><b>attribute [R/W] status</b></dt> 
<dd>HTTP status code. It must be in the range [200, 999], inclusive. The non-final status code is not supported in mruby scripting at the moment.</dd>
</dl>

<dl> 
<dt><b>attribute [R] headers</b></dt> 
<dd>Return Ruby hash containing copy of response header fields. Changing values in returned hash does not change response header fields actually used in response processing. Use <b>Nghttpx::Response#add_header</b> or <b>Nghttpx::Response#set_header</b> to change response header fields.</dd>
</dl>

<dl> 
<dt><b>add_header(key, value)</b></dt> 
<dd>Add header entry associated with key. The value can be single string or array of string. It does not replace any existing values associated with key.</dd>
</dl>

<dl> 
<dt><b>set_header(key, value)</b></dt> 
<dd>Set header entry associated with key. The value can be single string or array of string. It replaces any existing values associated with key.</dd>
</dl>

<dl> 
<dt><b>clear_headers()</b></dt> 
<dd>Clear all existing response header fields.</dd>
</dl>

<dl> 
<dt><b>return(body)</b></dt> 
<dd>Return custom response <i>body</i> to a client. When this method is called in request phase hook, the request is not forwarded to the backend, and response phase hook for this request will not be invoked. When this method is called in response phase hook, response from backend server is canceled and discarded. The status code and response header fields should be set before using this method. To set status code, use <b>Nghttpx::Response#status</b>. If status code is not set, 200 is used. To set response header fields, <b>Nghttpx::Response#add_header</b> and <b>Nghttpx::Response#set_header</b>. When this method is invoked in response phase hook, the response headers are filled with the ones received from backend server. To send completely custom header fields, first call <b>Nghttpx::Response#clear_headers</b> to erase all existing header fields, and then add required header fields. It is an error to call this method twice for a given request.</dd>
</dl>

<dl> 
<dt><b>send_info(status, headers)</b></dt> 
<dd>Send non-final (informational) response to a client. <i>status</i> must be in the range [100, 199], inclusive. <i>headers</i> is a hash containing response header fields. Its key must be a string, and the associated value must be either string or array of strings. Since this is not a final response, even if this method is invoked, request is still forwarded to a backend unless <b>Nghttpx::Response#return</b> is called. This method can be called multiple times. It cannot be called after <b>Nghttpx::Response#return</b> is called.</dd>
</dl>
<h3>MRUBY EXAMPLES</h3>
<p>Modify request path:</p> 
<pre>class App
  def on_req(env)
    env.req.path = &quot;/apps#{env.req.path}&quot;
  end
end
App.new
</pre>
<p>Don't forget to instantiate and evaluate object at the last line.</p>
<p>Restrict permission of viewing a content to a specific client addresses:</p> 
<pre>class App
  def on_req(env)
    allowed_clients = [&quot;127.0.0.1&quot;, &quot;::1&quot;]
    if env.req.path.start_with?(&quot;/log/&quot;) &amp;&amp;
       !allowed_clients.include?(env.remote_addr) then
      env.resp.status = 404
      env.resp.return &quot;permission denied&quot;
    end
  end
end
App.new
</pre>
<h2>API ENDPOINTS</h2>
<p>nghttpx exposes API endpoints to manipulate it via HTTP based API. By default, API endpoint is disabled. To enable it, add a dedicated frontend for API using <b>--frontend</b> option with &quot;api&quot; parameter. All requests which come from this frontend address, will be treated as API request.</p>
<p>The response is normally JSON dictionary, and at least includes the following keys:</p> <dl> 
<dt><b>status</b></dt> 
<dd>The status of the request processing. The following values are defined:</dd>
</dl> <dl> 
<dt><b>Success</b></dt> 
<dd>The request was successful.</dd> 
<dt><b>Failure</b></dt> 
<dd>The request was failed. No change has been made.</dd>
</dl>
<dl> 
<dt><b>code</b></dt> 
<dd>HTTP status code</dd>
</dl><p>Additionally, depending on the API endpoint, <b>data</b> key may be present, and its value contains the API endpoint specific data.</p>
<p>We wrote &quot;normally&quot;, since nghttpx may return ordinal HTML response in some cases where the error has occurred before reaching API endpoint (e.g., header field is too large).</p>
<p>The following section describes available API endpoints.</p> <h3>POST /api/v1beta1/backendconfig</h3>
<p>This API replaces the current backend server settings with the requested ones. The request method should be POST, but PUT is also acceptable. The request body must be nghttpx configuration file format. For configuration file format, see FILES section. The line separator inside the request body must be single LF (0x0A). Currently, only <b>backend</b> option is parsed, the others are simply ignored. The semantics of this API is replace the current backend with the backend options in request body. Describe the desired set of backend severs, and nghttpx makes it happen. If there is no <b>backend</b> option is found in request body, the current set of backend is replaced with the <b>backend</b> option's default value, which is <b>127.0.0.1,80</b>.</p>
<p>The replacement is done instantly without breaking existing connections or requests. It also avoids any process creation as is the case with hot swapping with signals.</p>
<p>The one limitation is that only numeric IP address is allowed in <b>backend</b> in request body unless &quot;dns&quot; parameter is used while non numeric hostname is allowed in command-line or configuration file is read using <b>--conf</b>.</p> <h3>GET /api/v1beta1/configrevision</h3>
<p>This API returns configuration revision of the current nghttpx. The configuration revision is opaque string, and it changes after each reloading by SIGHUP. With this API, an external application knows that whether nghttpx has finished reloading its configuration by comparing the configuration revisions between before and after reloading. It is recommended to disable persistent (keep-alive) connection for this purpose in order to avoid to send a request using the reused connection which may bound to an old process.</p>
<p>This API returns response including <b>data</b> key. Its value is JSON object, and it contains at least the following key:</p> <dl> 
<dt><b>configRevision</b></dt> 
<dd>The configuration revision of the current nghttpx</dd>
</dl><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nghttp/">nghttp</a>(1)</b>, <b><a href="/docs/linux/man/1-nghttpd/">nghttpd</a>(1)</b>, <b><a href="/docs/linux/man/1-h2load/">h2load</a>(1)</b></p> <h2>Author</h2>
<p>Tatsuhiro Tsujikawa</p> <h2>Copyright</h2>
<p>2012, 2015, 2016, Tatsuhiro Tsujikawa</p>
