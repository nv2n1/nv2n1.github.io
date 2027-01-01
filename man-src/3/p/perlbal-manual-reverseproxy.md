---
title: "Perlbal::Manual::ReverseProxy(3)"
name: "perlbal-manual-reverseproxy"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perlbal-manual-reverseproxy/"
description: "Perlbal::Manual::ReverseProxy – Configuring Perlbal as a Reverse Proxy"
---

<p>Perlbal::Manual::ReverseProxy – Configuring Perlbal as a Reverse Proxy</p> <h3>VERSION</h3>
<p>Perlbal 1.78.</p> <h3>DESCRIPTION</h3>
<p>How to configure a Perlbal Reverse Proxy service.</p> <h3>READ ME FIRST</h3>
<p>Please read Perlbal::Manual::Configuration first for a better explanation on how to configure Perlbal. This document will make much more sense after reading that.</p> <h3>Configuring Perlbal as a Reverse Proxy</h3>
<p>Configuration of Perlbal as a Reverse Proxy is similar to configuration as a Load Balancer.</p>
<p>Check Perlbal::Manual::LoadBalancer under &quot;Using Perlbal as a Load Balancer&quot; for a sample configuration file and for a brief explanation of the differences between a Load Balancer and a Reverse Proxy.</p> <h3>Parameters</h3>
<p>You can set parameters via commands of either forms:</p>

<pre>    SET &lt;service-name&gt; &lt;param&gt; = &lt;value&gt;
    SET &lt;param&gt; = &lt;value&gt;
</pre>
<dl> 
<dt><b>always_trusted</b> = bool</dt> 
<dd>Whether to trust all incoming requests' X-Forwarded-For and related headers. Set to true only if you know that all incoming requests from your own proxy servers that clean/set those headers. <p>Default is false.</p> </dd> 
<dt><b>backend_persist_cache</b> = int</dt> 
<dd>The number of backend connections to keep alive on reserve while there are no clients. <p>Default is 2.</p> </dd> 
<dt><b>blind_proxy</b> = bool</dt> 
<dd>Flag to disable any modification of X-Forwarded-For, X-Host, and X-Forwarded-Host headers. <p>Default is false.</p> </dd> 
<dt><b>buffer_backend_connect</b> = size</dt> 
<dd>How much content-body (POST/PUT/etc) data we read from a client before we start sending it to a backend web node. If &quot;buffer_uploads&quot; is enabled, this value is used to determine how many bytes are read before Perlbal makes a determination on whether or not to spool the upload to disk. <p>Default is 100k.</p> </dd> 
<dt><b>buffer_size</b> = size</dt> 
<dd>How much ahead of a client we'll get while copying from a backend to a client. If a client gets behind this much, we stop reading from the backend for a bit. Once all remaining data fits in the buffer, the backend is released and may be reused. <p>Default is 256k.</p> </dd> 
<dt><b>buffer_size_reproxy_url</b> = size</dt> 
<dd>How much ahead of a client we'll get while copying from a reproxied URL to a client. If a client gets behind this much, we stop reading from the reproxied URL for a bit. The default is lower than the regular &quot;buffer_size&quot; (50k instead of 256k) because it's assumed that you're only reproxying to large files on event-based webservers, which are less sensitive to many open connections, whereas the 256k buffer size is good for keeping heavy process-based free of slow clients. <p>Default if 50k.</p> </dd> 
<dt><b>buffer_upload_threshold_rate</b> = int</dt> 
<dd>If an upload is coming in at a rate less than this value in bytes per second, it will be buffered to disk. A value of 0 means the rate will not be checked. <p>Default is 0.</p> </dd> 
<dt><b>buffer_upload_threshold_size</b> = size</dt> 
<dd>If an upload is larger than this size in bytes, it will be buffered to disk. A value of 0 means the size will not be checked. <p>Default is 250k.</p> </dd> 
<dt><b>buffer_upload_threshold_time</b> = int</dt> 
<dd>If an upload is estimated to take more than this number of seconds, it will be buffered to disk. A value of 0 means the time will not be estimated. <p>Default is 5.</p> </dd> 
<dt><b>buffer_uploads</b> = bool</dt> 
<dd>Used to enable or disable the buffer uploads to disk system. If enabled, &quot;buffer_backend_connect&quot; bytes worth of the upload will be stored in memory. At that point, the buffer upload thresholds will be checked to see if we should just send this upload to the backend or if we should spool it to the disk. <p>Default if false.</p> </dd> 
<dt><b>buffer_uploads_path</b> = path/to/directory</dt> 
<dd>Directory root for storing files used to buffer uploads.</dd> 
<dt><b>client_sndbuf_size</b> = <i>size</i></dt> 
<dd>How large to set the client's socket SNDBUF. <p>Default is 0.</p> </dd> 
<dt><b>connect_ahead</b> = int</dt> 
<dd>How many extra backend connections we keep alive in addition to the current ones, in anticipation of new client connections. <p>Default is 0.</p> </dd> 
<dt><b>enable_error_retries</b> = bool</dt> 
<dd>Whether Perlbal should transparently retry requests to backends if a backend returns a 500 server error. <p>Default is false.</p> </dd> 
<dt><b>enable_reproxy</b> = bool</dt> 
<dd>Enable 'reproxying' (end-user-transparent internal redirects) to either local files or other URLs. When enabled, the backend servers in the pool that this service is configured for will have access to tell this Perlbal instance to serve any local readable file, or connect to any other URL that this Perlbal can connect to. Only enable this if you trust the backend web nodes. <p>Default is false.</p> <p>See the section &quot;Reproxying&quot; in this document for more information.</p> </dd> 
<dt><b>error_retry_schedule</b> = string of comma-separated seconds (full or partial)</dt> 
<dd>String of comma-separated seconds (full or partial) to delay between retries. For example &quot;0,2&quot; would mean do at most two retries, the first zero seconds after the first failure, and the second 2 seconds after the second failure. You probably don't need to modify the default value. <p>Default it 0,0.25,0.50,1,1,1,1,1</p> </dd> 
<dt><b>enable_ssl</b> = bool</dt> 
<dd>Enable SSL to the client. <p>Default is false.</p> </dd> 
<dt><b>high_priority_cookie</b> = cookie_name</dt> 
<dd>The cookie name to inspect to determine if the client goes onto the high-priority queue. <p>See Perlbal::Manual::HighPriority for more information.</p> </dd> 
<dt><b>high_priority_cookie_contents</b> = string</dt> 
<dd>A string that the &quot;high_priority_cookie&quot; must contain to go onto the high-priority queue. <p>See Perlbal::Manual::HighPriority for more information.</p> </dd> 
<dt><b>idle_timeout</b> = int</dt> 
<dd>Timeout in seconds for idle connections to the end user. It's also the limit for how long a backend may take to respond or transfer data. <p>Default is 30.</p> </dd> 
<dt><b>listen</b> = ip:port</dt> 
<dd>The ip:port to listen on. For a service to work, you must either make it listen, or make another selector service map to a non-listening service.</dd> 
<dt><b>max_backend_uses</b> = int</dt> 
<dd>The maximum number of requests to be made on a single persistent backend connection before releasing the connection. <p>A value of 0 means there is no limit and the connection will only be discarded once the backend asks it to be or when Perlbal is sufficiently idle.</p> <p>Default is 0.</p> </dd> 
<dt><b>max_chunked_request_size</b> = size</dt> 
<dd>The maximum size that will be accepted for a chunked request (which is written to disk, buffered uploads must be on). A value of 0 means no limit. <p>Default is 209715200 (200MB).</p> </dd> 
<dt><b>persist_client</b> = bool</dt> 
<dd>Whether to enable HTTP keep-alives to the end user. <p>Default is false.</p> </dd> 
<dt><b>persist_backend</b> = bool</dt> 
<dd>Whether to enable HTTP keep-alives to the backend webnodes. <p>Default is false, but setting it to true is highly recommended if Perlbal is the only client to your backends. If not, beware that Perlbal will hog the connections, starving other clients.</p> </dd> 
<dt><b>persist_client_idle_timeout</b> = int</dt> 
<dd>Timeout in seconds for HTTP persist_client_idle_timeout keep-alives to the end user. <p>Default is 30.</p> </dd> 
<dt><b>persist_client_timeout</b> = int (<b>DEPRECATED</b>)</dt> 
<dd>Set both the persist_client_timeout persist_client_idle_timeout and idle_timeout. <p>Deprecated.</p> </dd> 
<dt><b>pool</b></dt> 
<dd>Name of previously-created pool object containing the backend nodes that this reverse proxy sends requests to.</dd> 
<dt><b>queue_relief_chance</b> = int:0-100</dt> 
<dd>Chance (percentage) to take a standard priority request when we're in pressure relief mode. <p>Default is 0.</p> <p>See Perlbal::Manual::HighPriority for more information.</p> </dd> 
<dt><b>queue_relief_size</b> = int</dt> 
<dd>Number of outstanding standard priority connections to activate pressure relief at. <p>A value of 0 disables the high priority queue system entirely.</p> <p>Default is 0.</p> <p>See Perlbal::Manual::HighPriority for more information.</p> </dd> 
<dt><b>reproxy_cache_maxsize</b> = int</dt> 
<dd>Set the maximum number of cached reproxy results (X-REPROXY-CACHE-FOR) that may be kept in the service cache. These cached requests take up about 1.25KB of RAM each (on Linux x86), but will vary with usage. Perlbal still starts with 0 in the cache and will grow over time. Be careful when adjusting this and watch your RAM usage like a hawk. <p>Default is 0, which means cache is disabled.</p> </dd> 
<dt><b>role</b> = reverse_proxy|web_server|management|selector</dt> 
<dd>What type of service. One of 'reverse_proxy' for a service that load balances to a pool of backend webserver nodes, 'web_server' for a typical webserver', 'management' for a Perlbal management interface (speaks both command-line or HTTP, auto-detected), or 'selector', for a virtual service that maps onto other services.</dd> 
<dt><b>server_process</b></dt> 
<dd>Executable which will be the HTTP server on stdin/stdout. (<b>ALPHA</b>, <b>EXPERIMENTAL</b>)</dd> 
<dt><b>ssl_cert_file</b> = path/to/file</dt> 
<dd>Path to certificate PEM file for SSL. <p>Default is &quot;certs/server-cert.pem&quot;.</p> </dd> 
<dt><b>ssl_cipher_list</b> = cipher list</dt> 
<dd>OpenSSL-style cipher list. <p>Default is &quot;ALL:!LOW:!EXP&quot;.</p> </dd> 
<dt><b>ssl_key_file</b> = path/to/file</dt> 
<dd>Path to private key PEM file for SSL. <p>Default is &quot;certs/server-key.pem&quot;.</p> </dd> 
<dt><b>trusted_upstream_proxies</b> = Net::Netmask filter</dt> 
<dd>A comma separated list of Net::Netmask filters (e.g. 10.0.0.0/24, see Net::Netmask) that determines whether upstream clients are trusted or not, where trusted means their X-Forwarded-For/etc headers are not munged.</dd> 
<dt><b>upload_status_listeners</b> = comma separated list of hosts</dt> 
<dd>Comma separated list of hosts in form 'a.b.c.d:port' which will receive UDP upload status packets no faster than once a second per HTTP request (PUT/POST) from clients that have requested an upload status bar, which they request by appending the URL get argument ?client_up_sess=[xxxxx] where xxxxx is 5-50 'word' characters (a-z, A-Z, 0-9, underscore).</dd> 
<dt><b>verify_backend</b> = bool</dt> 
<dd>Whether Perlbal should send a quick OPTIONS request to the backends before sending an actual client request to them. If your backend is Apache or some other process-based webserver, this is highly recommended. All too often a loaded backend box will reply to new TCP connections, but it's the kernel's TCP stack Perlbal is talking to, not and actual Apache process yet. Using this option reduces end-user latency a ton on loaded sites. <p>Default if false.</p> </dd> 
<dt><b>verify_backend_path</b> = path</dt> 
<dd>What path the OPTIONS request sent by &quot;verify_backend&quot; should use. <p>Default is &quot;*&quot;.</p> </dd> 
<dt><b>server_tokens</b> = bool</dt> 
<dd>Whether to provide a &quot;Server&quot; header. <p>Perlbal by default adds a header to all replies (such as the web_server role). By setting this default to &quot;off&quot;, you can prevent Perlbal from identifying itself.</p> <p>Default is &quot;on&quot;.</p> </dd>
</dl> <h3>More on Parameters</h3>
<p><i>backend_persist_cache vs. connect_ahead</i></p>
<p>The &quot;backend_persist_cache&quot; parameter refers to connections kept alive after being used, while &quot;connect_ahead&quot; refers to connections opened in anticipation.</p>
<p>For instance:</p>

<pre>    SET backend_persist_cache = 2
    SET connect_ahead         = 1
</pre>
<p>Let's assume, for simplification purposes, that your service only has one server. Here's an example of what could happen:</p>
<ul> <li>Perlbal starts <p>No connections open until the very first request comes in (this may change in the future).</p> </li> <li>one requests arrives <p>This request starts being served on the open connection; Perlbal opens another connection because &quot;connect_ahead&quot;'s value tells it to always open one in anticipation.</p> </li> <li>a second request arrives <p>(the first request hasn't concluded yet)</p> <p>The second connection is used, a third one is created so we still have one in anticipation.</p> </li> <li>the first request finishes <p>The connection is kept open; this means we now have three open connections: two being used and one free (the first and the third one are free).</p> </li> <li>the second request finishes <p>The connection is killed, as we already have two other open connections (the first and the third), and that's the number set by &quot;backend_persist_cache&quot; for the number of connections to be kept alive.</p> </li>
</ul>
<p><i>Reproxying</i></p>
<p>Perlbal supports the concept of reproxying. Basically, this gives it the ability to ask a backend node for a file and get back a specific header that says &quot;this file is really over there, get it there.&quot; Perlbal will then load that file or URL and send it to the user transparently, without them ever knowing that they got reproxied to another location.</p>
<p>Add the following line to your <i>perlbal.conf</i> to enable reproxying on a per service basis ( reproxying is disabled by default in &gt;= 1.38 ):</p>

<pre>    SET enable_reproxy  = true
</pre>
<p>This can be useful for having URLs that get mapped to files on disk without giving users enough information to map out your directory structure. For example, you can create a file structure such as:</p>

<pre>    /home/pics/$userid/$pic
</pre>
<p>Then you can have URLs such as:</p>

<pre>    http://foo.com/mysite/users/$userid/picture/$pic
</pre>
<p>When this URL gets passed to the backend web node, it could return a simple response that includes this header:</p>

<pre>    X-REPROXY-FILE: /home/pics/$userid/$pic
</pre>
<p>Perlbal will then use asynchronous IO to send the file to the user without slowing down Perlbal at all.</p>
<p>This support also extends to URLs that can be located anywhere Perlbal has access to. It's the same syntax, nearly:</p>

<pre>    X-REPROXY-URL: http://foo.com:80/resource.html
</pre>
<p>You can also specify multiple URLs:</p>

<pre>    X-REPROXY-URL: http://foo.com:80/resource.html http://baz.com:8080/res.htm
</pre>
<p>Just specify any number of space separated URLs. Perlbal will request them one by one until one returns a response code of 200. At that point Perlbal will proxy the response back to the user just like normal.</p>
<p>Note that the user's headers are NOT passed through to the web server. To the target server, it looks simply like Perlbal is requesting the resource for itself. This behavior may change at some point.</p>
<p>One final note: the server that returns the reproxy header can also return a &quot;X-REPROXY-EXPECTED-SIZE&quot; header. If present, Perlbal will consider a reproxy a failure if the file returned by the target system is of a different size than what the expected size header says. On failure, Perlbal tries the next URI in the list. If it's a file being reproxied, a 404 is returned if the file size is different.</p> <h3>SEE ALSO</h3>
<p>Perlbal::Manual::Configuration, Perlbal::Manual::FailOver, Perlbal::Manual::LoadBalancer, Perlbal::Manual::Management.</p>
