---
title: "vcl-var(7)"
name: "vcl-var"
section: "7"
letter: "v"
url: "/docs/linux/man/7-vcl-var/"
description: "VCL-Variables – The complete album"
---

<p>VCL-Variables - The complete album</p> <h2>DESCRIPTION</h2>
<p>This is a list of all variables in the VCL language.</p>
<p>Variable names take the form <b>scope.variable[.index]</b>, for instance:</p> 
<pre>req.url
beresp.http.date
client.ip
</pre>
<p>Which operations are possible on each variable is described below, often with the shorthand &quot;backend&quot; which covers the <b>vcl_backend_* {}</b> subroutines and &quot;client&quot; which covers the rest, except <b>vcl_init {}</b> and <b>vcl_fini {}</b>.</p> <h3>local, server, remote and client</h3>
<p>These variables describe the network connection between the client and varnishd.</p>
<p>Without PROXY protocol:</p> 
<pre>     client    server
     remote    local
       v          v
CLIENT ------------ VARNISHD
</pre>
<p>With PROXY protocol:</p> 
<pre>     client    server   remote     local
       v          v       v          v
CLIENT ------------ PROXY ------------ VARNISHD
</pre>
<p>client.identity</p> <p>Type: STRING</p><p>Readable from: client, backend</p>
<p>Writable from: client</p>
<p>Identification of the client, used to load balance in the client director. Defaults to <b>client.ip</b></p>
<p>This variable can be overwritten with more precise information, for instance extracted from a <b>Cookie:</b> header.</p>
<p>client.ip</p> <p>Type: IP</p><p>Readable from: client, backend</p>
<p>The client's IP address, either the same as <b>remote.ip</b> or what the PROXY protocol told us.</p>
<p>server.hostname</p> <p>Type: STRING</p><p>Readable from: all</p>
<p>The host name of the server, as returned by the <i><a href="/docs/linux/man/3-gethostname/">gethostname</a>(3)</i> system function.</p>
<p>server.identity</p> <p>Type: STRING</p><p>Readable from: all</p>
<p>The identity of the server, as set by the <b>-i</b> parameter.</p>
<p>If an <b>-i</b> parameter is not passed to varnishd, the return value from <i><a href="/docs/linux/man/3-gethostname/">gethostname</a>(3)</i> system function will be used.</p>
<p>server.ip</p> <p>Type: IP</p><p>Readable from: client, backend</p>
<p>The IP address of the socket on which the client connection was received, either the same as <b>local.ip</b> or what the PROXY protocol told us.</p>
<p>remote.ip</p> <p>Type: IP</p><p>Readable from: client, backend</p>
<p>The IP address of the other end of the TCP connection. This can either be the clients IP, or the outgoing IP of a proxy server.</p>
<p>If the connection is a UNIX domain socket, the value will be <b>0.0.0.0:0</b></p>
<p>local.endpoint <b>VCL &gt;= 4.1</b></p> <p>Type: STRING</p><p>Readable from: client, backend</p>
<p>The address of the '-a' socket the session was accepted on.</p>
<p>If the argument was <b>-a foo=:81</b> this would be &quot;:81&quot;</p>
<p>local.ip</p> <p>Type: IP</p><p>Readable from: client, backend</p>
<p>The IP address (and port number) of the local end of the TCP connection, for instance <b>192.168.1.1:81</b></p>
<p>If the connection is a UNIX domain socket, the value will be <b>0.0.0.0:0</b></p>
<p>local.socket <b>VCL &gt;= 4.1</b></p> <p>Type: STRING</p><p>Readable from: client, backend</p>
<p>The name of the '-a' socket the session was accepted on.</p>
<p>If the argument was <b>-a foo=:81</b> this would be &quot;foo&quot;.</p>
<p>Note that all '-a' gets a default name on the form <b>a%d</b> if no name is provided.</p>
<h3>req and req_top</h3>
<p>These variables describe the present request, and when ESI:include requests are being processed, req_top points to the request received from the client.</p>
<p>req</p> <p>Type: HTTP</p><p>Readable from: client</p>
<p>The entire request HTTP data structure. Mostly useful for passing to VMODs.</p>
<p>req.backend_hint</p> <p>Type: BACKEND</p><p>Readable from: client</p>
<p>Writable from: client</p>
<p>Set bereq.backend to this if we attempt to fetch. When set to a director, reading this variable returns an actual backend if the director has resolved immediately, or the director otherwise. When used in string context, returns the name of the director or backend, respectively.</p>
<p>req.can_gzip</p> <p>Type: BOOL</p><p>Readable from: client</p>
<p>True if the client provided <b>gzip</b> or <b>x-gzip</b> in the <b>Accept-Encoding</b> header.</p>
<p>req.esi <b>VCL &lt;= 4.0</b></p> <p>Type: BOOL</p><p>Readable from: client</p>
<p>Writable from: client</p>
<p>Set to <b>false</b> to disable ESI processing regardless of any value in beresp.do_esi. Defaults to <b>true</b>. This variable is replaced by <b>resp.do_esi</b> in VCL 4.1.</p>
<p>req.esi_level</p> <p>Type: INT</p><p>Readable from: client</p>
<p>A count of how many levels of ESI requests we're currently at.</p>
<p>req.filters</p> <p>Type: STRING</p><p>Readable from: vcl_recv</p>
<p>Writable from: vcl_recv</p>
<p>List of Varnish Fetch Processor (VFP) filters the req.body will be pulled through. The order left to right signifies processing from client to cache, iow the leftmost filter is run first on the body as received from the client after decoding of any transfer encodings.</p>
<p>VFP Filters change the body before potentially being cached (e.g. using <b>std.cache_req.body()</b>) and/or being handled by the backend side, where it may get processed again by bereq.filters.</p>
<p>Trying to set req.filters after processing the request body (again, for example with <b>std.cache_req.body()</b>) triggers a VCL error.</p>
<p>req.grace</p> <p>Type: DURATION</p><p>Readable from: client</p>
<p>Writable from: client</p>
<p>Unsettable from: client</p>
<p>Upper limit on the object grace.</p>
<p>During lookup the minimum of req.grace and the object's stored grace value will be used as the object's grace.</p>
<p>When reading the unset value, it is returned as -1.</p>
<p>req.hash</p> <p>Type: BLOB</p><p>Readable from: vcl_hit, vcl_miss, vcl_pass, vcl_purge, vcl_deliver, vcl_synth, vcl_pipe</p>
<p>The hash key of this request. Mostly useful for passing to VMODs, but can also be useful for debugging hit/miss status.</p>
<p>req.hash_always_miss</p> <p>Type: BOOL</p><p>Readable from: client</p>
<p>Writable from: client</p>
<p>Default: <b>false</b>.</p>
<p>Force a cache miss for this request, even if perfectly good matching objects are in the cache.</p>
<p>This is useful to force-update the cache without invalidating existing entries in case the fetch fails.</p>
<p>req.hash_ignore_busy</p> <p>Type: BOOL</p><p>Readable from: client</p>
<p>Writable from: client</p>
<p>Default: <b>false</b>.</p>
<p>Ignore any busy object during cache lookup.</p>
<p>You only want to do this when you have two server looking up content sideways from each other to avoid deadlocks.</p>
<p>req.hash_ignore_vary</p> <p>Type: BOOL</p><p>Readable from: client</p>
<p>Writable from: client</p>
<p>Default: <b>false</b>.</p>
<p>Ignore objects vary headers during cache lookup.</p>
<p>This returns the very first match regardless of the object compatibility with the client request. This is useful when variants are irrelevant to certain clients, and differences in the way the resource is presented don't change how the client will interpret it.</p>
<p>Use with caution.</p>
<p>req.http.*</p> <p>Type: HEADER</p><p>Readable from: client</p>
<p>Writable from: client</p>
<p>Unsettable from: client</p>
<p>The headers of request, things like <b>req.http.date</b>.</p>
<p>The RFCs allow multiple headers with the same name, and both <b>set</b> and <b>unset</b> will remove <i>all</i> headers with the name given.</p>
<p>The header name <b>*</b> is a VCL symbol and as such cannot, for example, start with a numeral. To work with valid header that can't be represented as VCL symbols it is possible to quote the name, like <b>req.http.&quot;grammatically.valid&quot;</b>. None of the HTTP headers present in IANA registries need to be quoted, so the quoted syntax is discouraged but available for interoperability.</p>
<p>Some headers that cannot be tampered with for proper HTTP fetch or delivery are read-only.</p>
<p>req.http.content-length</p> <p>Type: HEADER</p><p>Readable from: client</p>
<p>The content-length header field is protected, see protected_headers.</p>
<p>req.http.transfer-encoding</p> <p>Type: HEADER</p><p>Readable from: client</p>
<p>The transfer-encoding header field is protected, see protected_headers.</p>
<p>req.is_hitmiss</p> <p>Type: BOOL</p><p>Readable from: vcl_miss, vcl_deliver, vcl_pass, vcl_synth</p>
<p>If this request resulted in a hitmiss</p>
<p>req.is_hitpass</p> <p>Type: BOOL</p><p>Readable from: vcl_pass, vcl_deliver, vcl_synth</p>
<p>If this request resulted in a hitpass</p>
<p>req.method</p> <p>Type: STRING</p><p>Readable from: client</p>
<p>Writable from: client</p>
<p>The request method (e.g. &quot;GET&quot;, &quot;HEAD&quot;, ...)</p>
<p>req.proto <b>VCL &lt;= 4.0</b></p> <p>Type: STRING</p><p>Readable from: client</p>
<p>Writable from: client</p>
<p>The HTTP protocol version used by the client, usually &quot;HTTP/1.1&quot; or &quot;HTTP/2.0&quot;.</p>
<p>req.proto <b>VCL &gt;= 4.1</b></p> <p>Type: STRING</p><p>Readable from: client</p>
<p>The HTTP protocol version used by the client, usually &quot;HTTP/1.1&quot; or &quot;HTTP/2.0&quot;.</p>
<p>req.restarts</p> <p>Type: INT</p><p>Readable from: client</p>
<p>A count of how many times this request has been restarted.</p>
<p>req.storage</p> <p>Type: STEVEDORE</p><p>Readable from: client</p>
<p>Writable from: client</p>
<p>The storage backend to use to save this request body.</p>
<p>req.time</p> <p>Type: TIME</p><p>Readable from: client</p>
<p>The time when the request was fully received, remains constant across restarts.</p>
<p>req.trace</p> <p>Type: BOOL</p><p>Readable from: client</p>
<p>Writable from: client</p>
<p>Controls if <b>VCL_trace</b> VSL records are emitted for the current request, see <i><a href="/docs/linux/man/7-vsl/">vsl</a>(7)</i>.</p>
<p>Defaults to the setting of the <b>feature trace</b> parameter, see <i><a href="/docs/linux/man/1-varnishd/">varnishd</a>(1)</i>. Does not get reset by a rollback.</p>
<p>req.transport</p> <p>Type: STRING</p><p>Readable from: client</p>
<p>The transport protocol which brought this request.</p>
<p>req.ttl</p> <p>Type: DURATION</p><p>Readable from: client</p>
<p>Writable from: client</p>
<p>Unsettable from: client</p>
<p>Upper limit on the object age for cache lookups to return hit.</p>
<p>When reading the unset value, it is returned as -1.</p>
<p>req.url</p> <p>Type: STRING</p><p>Readable from: client</p>
<p>Writable from: client</p>
<p>The requested URL, for instance &quot;/robots.txt&quot;.</p>
<p>req.xid</p> <p>Type: INT</p><p>Readable from: client</p>
<p>Unique ID of this request.</p>
<p>req_top.http.*</p> <p>Type: HEADER</p><p>Readable from: client</p>
<p>HTTP headers of the top-level request in a tree of ESI requests. Identical to req.http. in non-ESI requests.</p>
<p>See req.http for general notes.</p>
<p>req_top.method</p> <p>Type: STRING</p><p>Readable from: client</p>
<p>The request method of the top-level request in a tree of ESI requests. (e.g. &quot;GET&quot;, &quot;HEAD&quot;). Identical to req.method in non-ESI requests.</p>
<p>req_top.proto</p> <p>Type: STRING</p><p>Readable from: client</p>
<p>HTTP protocol version of the top-level request in a tree of ESI requests. Identical to req.proto in non-ESI requests.</p>
<p>req_top.time</p> <p>Type: TIME</p><p>Readable from: client</p>
<p>The time when the top-level request was fully received, remains constant across restarts.</p>
<p>req_top.url</p> <p>Type: STRING</p><p>Readable from: client</p>
<p>The requested URL of the top-level request in a tree of ESI requests. Identical to req.url in non-ESI requests.</p>
<h3>bereq</h3>
<p>This is the request we send to the backend, it is built from the clients <b>req.*</b> fields by filtering out &quot;per-hop&quot; fields which should not be passed along (<b>Connection:</b>, <b>Range:</b> and similar).</p>
<p>Slightly more fields are allowed through for <b>pass` fetches</b> <b>than for `miss` fetches, for instance ``Range</b>.</p>
<p>bereq</p> <p>Type: HTTP</p><p>Readable from: backend</p>
<p>The entire backend request HTTP data structure. Mostly useful as argument to VMODs.</p>
<p>bereq.backend</p> <p>Type: BACKEND</p><p>Readable from: vcl_pipe, backend</p>
<p>Writable from: vcl_pipe, backend</p>
<p>This is the backend or director we attempt to fetch from. When set to a director, reading this variable returns an actual backend if the director has resolved immediately, or the director otherwise. When used in string context, returns the name of the director or backend, respectively.</p>
<p>bereq.between_bytes_timeout</p> <p>Type: DURATION</p><p>Readable from: backend</p>
<p>Writable from: backend</p>
<p>Unsettable from: vcl_pipe, backend</p>
<p>Default: <b>.between_bytes_timeout</b> attribute from the <i>backend_definition</i>, which defaults to the <b>between_bytes_timeout</b> parameter, see <i><a href="/docs/linux/man/1-varnishd/">varnishd</a>(1)</i>.</p>
<p>The time in seconds to wait between each received byte from the backend. Not available in pipe mode.</p>
<p>bereq.body</p> <p>Type: BODY</p><p>Unsettable from: vcl_backend_fetch</p>
<p>The request body.</p>
<p>Unset will also remove bereq.http.content-length.</p>
<p>bereq.connect_timeout</p> <p>Type: DURATION</p><p>Readable from: vcl_pipe, backend</p>
<p>Writable from: vcl_pipe, backend</p>
<p>Unsettable from: vcl_pipe, backend</p>
<p>Default: <b>.connect_timeout</b> attribute from the <i>backend_definition</i>, which defaults to the <b>connect_timeout</b> parameter, see <i><a href="/docs/linux/man/1-varnishd/">varnishd</a>(1)</i>.</p>
<p>The time in seconds to wait for a backend connection to be established.</p>
<p>bereq.filters</p> <p>Type: STRING</p><p>Readable from: vcl_backend_fetch</p>
<p>Writable from: vcl_backend_fetch</p>
<p>List of VDP filters the bereq.body will be pushed through when sending the body to the backend.</p>
<p>bereq.first_byte_timeout</p> <p>Type: DURATION</p><p>Readable from: backend</p>
<p>Writable from: backend</p>
<p>Unsettable from: vcl_pipe, backend</p>
<p>Default: <b>.first_byte_timeout</b> attribute from the <i>backend_definition</i>, which defaults to the <b>first_byte_timeout</b> parameter, see <i><a href="/docs/linux/man/1-varnishd/">varnishd</a>(1)</i>.</p>
<p>The time in seconds to wait getting the first byte back from the backend. Not available in pipe mode.</p>
<p>bereq.hash</p> <p>Type: BLOB</p><p>Readable from: vcl_pipe, backend</p>
<p>The hash key of this request, a copy of <b>req.hash</b>.</p>
<p>bereq.http.*</p> <p>Type: HEADER</p><p>Readable from: vcl_pipe, backend</p>
<p>Writable from: vcl_pipe, backend</p>
<p>Unsettable from: vcl_pipe, backend</p>
<p>The headers to be sent to the backend.</p>
<p>See req.http for general notes.</p>
<p>bereq.http.content-length</p> <p>Type: HEADER</p><p>Readable from: backend</p>
<p>The content-length header field is protected, see protected_headers.</p>
<p>bereq.http.transfer-encoding</p> <p>Type: HEADER</p><p>Readable from: backend</p>
<p>The transfer-encoding header field is protected, see protected_headers.</p>
<p>bereq.is_bgfetch</p> <p>Type: BOOL</p><p>Readable from: backend</p>
<p>True for fetches where the client got a hit on an object in grace, and this fetch was kicked of in the background to get a fresh copy.</p>
<p>bereq.is_hitmiss</p> <p>Type: BOOL</p><p>Readable from: backend</p>
<p>If this backend request was caused by a hitmiss.</p>
<p>bereq.is_hitpass</p> <p>Type: BOOL</p><p>Readable from: backend</p>
<p>If this backend request was caused by a hitpass.</p>
<p>bereq.method</p> <p>Type: STRING</p><p>Readable from: vcl_pipe, backend</p>
<p>Writable from: vcl_pipe, backend</p>
<p>The request type (e.g. &quot;GET&quot;, &quot;HEAD&quot;).</p>
<p>Regular (non-pipe, non-pass) fetches are always &quot;GET&quot;</p>
<p>bereq.proto <b>VCL &lt;= 4.0</b></p> <p>Type: STRING</p><p>Readable from: vcl_pipe, backend</p>
<p>Writable from: vcl_pipe, backend</p>
<p>The HTTP protocol version, &quot;HTTP/1.1&quot; unless a pass or pipe request has &quot;HTTP/1.0&quot; in <b>req.proto</b></p>
<p>bereq.proto <b>VCL &gt;= 4.1</b></p> <p>Type: STRING</p><p>Readable from: vcl_pipe, backend</p>
<p>The HTTP protocol version, &quot;HTTP/1.1&quot; unless a pass or pipe request has &quot;HTTP/1.0&quot; in <b>req.proto</b></p>
<p>bereq.retries</p> <p>Type: INT</p><p>Readable from: backend</p>
<p>A count of how many times this request has been retried.</p>
<p>bereq.task_deadline</p> <p>Type: DURATION</p><p>Readable from: vcl_pipe</p>
<p>Writable from: vcl_pipe</p>
<p>Unsettable from: vcl_pipe</p>
<p>Deadline for pipe sessions, defaults <b>0s</b>, which falls back to the <b>pipe_task_deadline</b> parameter, see <i><a href="/docs/linux/man/1-varnishd/">varnishd</a>(1)</i></p>
<p>bereq.time</p> <p>Type: TIME</p><p>Readable from: vcl_pipe, backend</p>
<p>The time when we started preparing the first backend request, remains constant across retries.</p>
<p>bereq.trace</p> <p>Type: BOOL</p><p>Readable from: backend</p>
<p>Writable from: backend</p>
<p>Controls if <b>VCL_trace</b> VSL records are emitted for the current request, see <i><a href="/docs/linux/man/7-vsl/">vsl</a>(7)</i>.</p>
<p>Inherits the value of <b>req.trace</b> when the backend request is created. Does not get reset by a rollback.</p>
<p>bereq.uncacheable</p> <p>Type: BOOL</p><p>Readable from: backend</p>
<p>Indicates whether this request is uncacheable due to a <i>pass</i> in the client side or a hit on an hit-for-pass object.</p>
<p>bereq.url</p> <p>Type: STRING</p><p>Readable from: vcl_pipe, backend</p>
<p>Writable from: vcl_pipe, backend</p>
<p>The requested URL, copied from <b>req.url</b></p>
<p>bereq.xid</p> <p>Type: INT</p><p>Readable from: vcl_pipe, backend</p>
<p>Unique ID of this request.</p>
<h3>beresp</h3>
<p>The response received from the backend, one cache misses, the store object is built from <b>beresp</b>.</p>
<p>beresp</p> <p>Type: HTTP</p><p>Readable from: vcl_backend_response, vcl_backend_error</p>
<p>The entire backend response HTTP data structure, useful as argument to VMOD functions.</p>
<p>beresp.age</p> <p>Type: DURATION</p><p>Readable from: vcl_backend_response, vcl_backend_error</p>
<p>Default: Age header, or zero.</p>
<p>The age of the object.</p>
<p>beresp.backend</p> <p>Type: BACKEND</p><p>Readable from: vcl_backend_response, vcl_backend_error</p>
<p>This is the backend we fetched from. If bereq.backend was set to a director, this will be the backend selected by the director. When used in string context, returns its name.</p>
<p>beresp.backend.ip <b>VCL &lt;= 4.0</b></p> <p>Type: IP</p><p>Readable from: vcl_backend_response</p>
<p>IP of the backend this response was fetched from.</p>
<p>beresp.backend.name</p> <p>Type: STRING</p><p>Readable from: vcl_backend_response, vcl_backend_error</p>
<p>Name of the backend this response was fetched from. Same as beresp.backend.</p>
<p>beresp.body</p> <p>Type: BODY</p><p>Writable from: vcl_backend_error</p>
<p>For producing a synthetic body.</p>
<p>beresp.do_esi</p> <p>Type: BOOL</p><p>Readable from: vcl_backend_response, vcl_backend_error</p>
<p>Writable from: vcl_backend_response, vcl_backend_error</p>
<p>Default: <b>false</b>.</p>
<p>Set it to true to parse the object for ESI directives. This is necessary for later ESI processing on the client side. If beresp.do_esi is false when an object enters the cache, client side ESI processing will not be possible (obj.can_esi will be false).</p>
<p>It is a VCL error to use beresp.do_esi after setting beresp.filters.</p>
<p>beresp.do_gunzip</p> <p>Type: BOOL</p><p>Readable from: vcl_backend_response, vcl_backend_error</p>
<p>Writable from: vcl_backend_response, vcl_backend_error</p>
<p>Default: <b>false</b>.</p>
<p>Set to <b>true</b> to gunzip the object while storing it in the cache.</p>
<p>If <b>http_gzip_support</b> is disabled, setting this variable has no effect.</p>
<p>It is a VCL error to use beresp.do_gunzip after setting beresp.filters.</p>
<p>beresp.do_gzip</p> <p>Type: BOOL</p><p>Readable from: vcl_backend_response, vcl_backend_error</p>
<p>Writable from: vcl_backend_response, vcl_backend_error</p>
<p>Default: <b>false</b>.</p>
<p>Set to <b>true</b> to gzip the object while storing it.</p>
<p>If <b>http_gzip_support</b> is disabled, setting this variable has no effect.</p>
<p>It is a VCL error to use beresp.do_gzip after setting beresp.filters.</p>
<p>beresp.do_stream</p> <p>Type: BOOL</p><p>Readable from: vcl_backend_response, vcl_backend_error</p>
<p>Writable from: vcl_backend_response, vcl_backend_error</p>
<p>Default: <b>true</b>.</p>
<p>Deliver the object to the client while fetching the whole object into varnish.</p>
<p>For uncacheable objects, storage for parts of the body which have been sent to the client may get freed early, depending on the storage engine used.</p>
<p>This variable has no effect if beresp.do_esi is true or when the response body is empty.</p>
<p>beresp.filters</p> <p>Type: STRING</p><p>Readable from: vcl_backend_response</p>
<p>Writable from: vcl_backend_response</p>
<p>List of Varnish Fetch Processor (VFP) filters the beresp.body will be pulled through. The order left to right signifies processing from backend to cache, iow the leftmost filter is run first on the body as received from the backend after decoding of any transfer encodings.</p>
<p>VFP Filters change the body before going into the cache and/or being handed to the client side, where it may get processed again by resp.filters.</p>
<p>The following VFP filters exist in varnish-cache:</p> <ul> <li><b>gzip</b>: compress a body using gzip</li> <li><b>testgunzip</b>: Test if a body is valid gzip and refuse it otherwise</li> <li><b>gunzip</b>: Uncompress gzip content</li> <li><b>esi</b>: ESI-process plain text content</li> <li><b>esi_gzip</b>: Save gzipped snippets for efficient ESI-processing <p>This filter enables stitching together ESI from individually gzipped fragments, saving processing power for re-compression on the client side at the expense of some compression efficiency.</p> </li>
</ul>
<p>Additional VFP filters are available from VMODs.</p>
<p>By default, beresp.filters is constructed as follows:</p> <ul> <li><b>gunzip</b> gets added for gzipped content if <b>beresp.do_gunzip</b> or <b>beresp.do_esi</b> are true.</li> <li><b>esi_gzip</b> gets added if <b>beresp.do_esi</b> is true together with <b>beresp.do_gzip</b> or content is already compressed.</li> <li><b>esi</b> gets added if <b>beresp.do_esi</b> is true</li> <li><b>gzip</b> gets added for uncompressed content if <b>beresp.do_gzip</b> is true</li> <li><b>testgunzip</b> gets added for compressed content if <b>beresp.do_gunzip</b> is false.</li>
</ul>
<p>After beresp.filters is set, using any of the beforementioned <b>beresp.do_*</b> switches is a VCL error.</p>
<p>beresp.grace</p> <p>Type: DURATION</p><p>Readable from: vcl_backend_response, vcl_backend_error</p>
<p>Writable from: vcl_backend_response, vcl_backend_error</p>
<p>Default: Cache-Control <b>stale-while-revalidate</b> directive, or <b>default_grace</b> parameter.</p>
<p>Set to a period to enable grace.</p>
<p>beresp.http.*</p> <p>Type: HEADER</p><p>Readable from: vcl_backend_response, vcl_backend_error</p>
<p>Writable from: vcl_backend_response, vcl_backend_error</p>
<p>Unsettable from: vcl_backend_response, vcl_backend_error</p>
<p>The HTTP headers returned from the server.</p>
<p>See req.http for general notes.</p>
<p>beresp.http.content-length</p> <p>Type: HEADER</p><p>Readable from: vcl_backend_response, vcl_backend_error</p>
<p>The content-length header field is protected, see protected_headers.</p>
<p>beresp.http.transfer-encoding</p> <p>Type: HEADER</p><p>Readable from: vcl_backend_response, vcl_backend_error</p>
<p>The transfer-encoding header field is protected, see protected_headers.</p>
<p>beresp.keep</p> <p>Type: DURATION</p><p>Readable from: vcl_backend_response, vcl_backend_error</p>
<p>Writable from: vcl_backend_response, vcl_backend_error</p>
<p>Default: <b>default_keep</b> parameter.</p>
<p>Set to a period to enable conditional backend requests.</p>
<p>The keep time is cache lifetime in addition to the ttl.</p>
<p>Objects with ttl expired but with keep time left may be used to issue conditional (If-Modified-Since / If-None-Match) requests to the backend to refresh them.</p>
<p>beresp.proto <b>VCL &lt;= 4.0</b></p> <p>Type: STRING</p><p>Readable from: vcl_backend_response, vcl_backend_error</p>
<p>Writable from: vcl_backend_response, vcl_backend_error</p>
<p>The HTTP protocol version the backend replied with.</p>
<p>beresp.proto <b>VCL &gt;= 4.1</b></p> <p>Type: STRING</p><p>Readable from: vcl_backend_response, vcl_backend_error</p>
<p>The HTTP protocol version the backend replied with.</p>
<p>beresp.reason</p> <p>Type: STRING</p><p>Readable from: vcl_backend_response, vcl_backend_error</p>
<p>Writable from: vcl_backend_response, vcl_backend_error</p>
<p>The HTTP status message returned by the server.</p>
<p>beresp.status</p> <p>Type: INT</p><p>Readable from: vcl_backend_response, vcl_backend_error</p>
<p>Writable from: vcl_backend_response, vcl_backend_error</p>
<p>The HTTP status code returned by the server.</p>
<p>More information in the HTTP response status section.</p>
<p>beresp.storage</p> <p>Type: STEVEDORE</p><p>Readable from: vcl_backend_response, vcl_backend_error</p>
<p>Writable from: vcl_backend_response, vcl_backend_error</p>
<p>The storage backend to use to save this object. If none is set, Varnish will pick a storage backend in a round-robin fashion, or the <i>Transient</i> backend if the object is short-lived.</p>
<p>beresp.storage_hint <b>VCL &lt;= 4.0</b></p> <p>Type: STRING</p><p>Readable from: vcl_backend_response, vcl_backend_error</p>
<p>Writable from: vcl_backend_response, vcl_backend_error</p>
<p>Deprecated since varnish 5.1 and discontinued since VCL 4.1 (varnish 6.0). Use beresp.storage instead.</p>
<p>Hint to Varnish that you want to save this object to a particular storage backend.</p>
<p>beresp.time</p> <p>Type: TIME</p><p>Readable from: vcl_backend_response, vcl_backend_error</p>
<p>When the backend headers were fully received just before <b>vcl_backend_response {}</b> was entered, or when <b>vcl_backend_error {}</b> was entered.</p>
<p>beresp.transit_buffer</p> <p>Type: BYTES</p><p>Readable from: vcl_backend_response</p>
<p>Writable from: vcl_backend_response</p>
<p>Default: <b>transit_buffer</b> parameter, see <i><a href="/docs/linux/man/1-varnishd/">varnishd</a>(1)</i>.</p>
<p>The maximum number of bytes the client can be ahead of the backend during a streaming pass if <b>beresp</b> is uncacheable. See also <b>transit_buffer</b> parameter documentation in <i><a href="/docs/linux/man/1-varnishd/">varnishd</a>(1)</i>.</p>
<p>beresp.ttl</p> <p>Type: DURATION</p><p>Readable from: vcl_backend_response, vcl_backend_error</p>
<p>Writable from: vcl_backend_response, vcl_backend_error</p>
<p>Default: Cache-Control <b>s-maxage</b> or <b>max-age</b> directives, or a value computed from the Expires header's deadline, or the <b>default_ttl</b> parameter.</p>
<p>The object's remaining time to live, in seconds.</p>
<p>beresp.uncacheable</p> <p>Type: BOOL</p><p>Readable from: vcl_backend_response, vcl_backend_error</p>
<p>Writable from: vcl_backend_response, vcl_backend_error</p>
<p>Inherited from bereq.uncacheable, see there.</p>
<p>Setting this variable makes the object uncacheable.</p>
<p>This may produce a hit-for-miss object in the cache.</p>
<p>Clearing the variable has no effect and will log the warning &quot;Ignoring attempt to reset beresp.uncacheable&quot;.</p>
<p>beresp.was_304</p> <p>Type: BOOL</p><p>Readable from: vcl_backend_response, vcl_backend_error</p>
<p>When <b>true</b> this indicates that we got a 304 response to our conditional fetch from the backend and turned that into <b>beresp.status = 200</b></p>
<h3>obj</h3>
<p>This is the object we found in cache. It cannot be modified.</p>
<p>obj.age</p> <p>Type: DURATION</p><p>Readable from: vcl_hit, vcl_deliver</p>
<p>The age of the object.</p>
<p>obj.can_esi</p> <p>Type: BOOL</p><p>Readable from: vcl_hit, vcl_deliver</p>
<p>If the object can be ESI processed, that is if setting <b>resp.do_esi</b> or adding <b>esi</b> to <b>resp.filters</b> in <b>vcl_deliver {}</b> would cause the response body to be ESI processed.</p>
<p>obj.grace</p> <p>Type: DURATION</p><p>Readable from: vcl_hit, vcl_deliver</p>
<p>The object's grace period in seconds.</p>
<p>obj.hits</p> <p>Type: INT</p><p>Readable from: vcl_hit, vcl_deliver</p>
<p>The count of cache-hits on this object.</p>
<p>In <i>vcl_deliver</i> a value of 0 indicates a cache miss.</p>
<p>obj.http.*</p> <p>Type: HEADER</p><p>Readable from: vcl_hit</p>
<p>The HTTP headers stored in the object.</p>
<p>See req.http for general notes.</p>
<p>obj.keep</p> <p>Type: DURATION</p><p>Readable from: vcl_hit, vcl_deliver</p>
<p>The object's keep period in seconds.</p>
<p>obj.proto</p> <p>Type: STRING</p><p>Readable from: vcl_hit</p>
<p>The HTTP protocol version stored in the object.</p>
<p>obj.reason</p> <p>Type: STRING</p><p>Readable from: vcl_hit</p>
<p>The HTTP reason phrase stored in the object.</p>
<p>obj.status</p> <p>Type: INT</p><p>Readable from: vcl_hit</p>
<p>The HTTP status code stored in the object.</p>
<p>More information in the HTTP response status section.</p>
<p>obj.storage</p> <p>Type: STEVEDORE</p><p>Readable from: vcl_hit, vcl_deliver</p>
<p>The storage backend where this object is stored.</p>
<p>obj.time</p> <p>Type: TIME</p><p>Readable from: vcl_hit, vcl_deliver</p>
<p>The time the object was created from the perspective of the server which generated it. This will roughly be equivalent to <b>now</b> - <b>obj.age</b>.</p>
<p>obj.ttl</p> <p>Type: DURATION</p><p>Readable from: vcl_hit, vcl_deliver</p>
<p>The object's remaining time to live, in seconds.</p>
<p>obj.uncacheable</p> <p>Type: BOOL</p><p>Readable from: vcl_deliver</p>
<p>Whether the object is uncacheable (pass, hit-for-pass or hit-for-miss).</p>
<h3>resp</h3>
<p>This is the response we send to the client, it is built from either <b>beresp</b> (pass/miss), <b>obj</b> (hits) or created from whole cloth (synth).</p>
<p>With the exception of <b>resp.body</b> all <b>resp.*</b> variables available in both <b>vcl_deliver{}</b> and <b>vcl_synth{}</b> as a matter of symmetry.</p>
<p>resp</p> <p>Type: HTTP</p><p>Readable from: vcl_deliver, vcl_synth</p>
<p>The entire response HTTP data structure, useful as argument to VMODs.</p>
<p>resp.body</p> <p>Type: BODY</p><p>Writable from: vcl_synth</p>
<p>To produce a synthetic response body, for instance for errors.</p>
<p>resp.do_esi <b>VCL &gt;= 4.1</b></p> <p>Type: BOOL</p><p>Readable from: vcl_deliver, vcl_synth</p>
<p>Writable from: vcl_deliver, vcl_synth</p>
<p>Default: obj.can_esi</p>
<p>This can be used to selectively disable ESI processing, even though ESI parsing happened during fetch (see beresp.do_esi). This is useful when Varnish caches peer with each other.</p>
<p>It is a VCL error to use resp.do_esi after setting resp.filters.</p>
<p>resp.filters</p> <p>Type: STRING</p><p>Readable from: vcl_deliver, vcl_synth</p>
<p>Writable from: vcl_deliver, vcl_synth</p>
<p>List of VDP filters the resp.body will be pushed through.</p>
<p>Before resp.filters is set, the value read will be the default filter list as determined by varnish based on resp.do_esi and request headers.</p>
<p>After resp.filters is set, changing any of the conditions which otherwise determine the filter selection will have no effect. Using resp.do_esi is an error once resp.filters is set.</p>
<p>resp.http.*</p> <p>Type: HEADER</p><p>Readable from: vcl_deliver, vcl_synth</p>
<p>Writable from: vcl_deliver, vcl_synth</p>
<p>Unsettable from: vcl_deliver, vcl_synth</p>
<p>The HTTP headers that will be returned.</p>
<p>See req.http for general notes.</p>
<p>resp.http.content-length</p> <p>Type: HEADER</p><p>Readable from: vcl_deliver, vcl_synth</p>
<p>The content-length header field is protected, see protected_headers.</p>
<p>resp.http.transfer-encoding</p> <p>Type: HEADER</p><p>Readable from: vcl_deliver, vcl_synth</p>
<p>The transfer-encoding header field is protected, see protected_headers.</p>
<p>resp.is_streaming</p> <p>Type: BOOL</p><p>Readable from: vcl_deliver, vcl_synth</p>
<p>Returns true when the response will be streamed while being fetched from the backend.</p>
<p>resp.proto <b>VCL &lt;= 4.0</b></p> <p>Type: STRING</p><p>Readable from: vcl_deliver, vcl_synth</p>
<p>Writable from: vcl_deliver, vcl_synth</p>
<p>The HTTP protocol version to use for the response.</p>
<p>resp.proto <b>VCL &gt;= 4.1</b></p> <p>Type: STRING</p><p>Readable from: vcl_deliver, vcl_synth</p>
<p>The HTTP protocol version to use for the response.</p>
<p>resp.reason</p> <p>Type: STRING</p><p>Readable from: vcl_deliver, vcl_synth</p>
<p>Writable from: vcl_deliver, vcl_synth</p>
<p>The HTTP status message that will be returned.</p>
<p>resp.status</p> <p>Type: INT</p><p>Readable from: vcl_deliver, vcl_synth</p>
<p>Writable from: vcl_deliver, vcl_synth</p>
<p>The HTTP status code that will be returned.</p>
<p>More information in the HTTP response status section.</p>
<p>resp.status 200 will get changed into 304 by core code after a return(deliver) from vcl_deliver for conditional requests to cached content if validation succeeds.</p>
<p>For the validation, first <b>req.http.If-None-Match</b> is compared against <b>resp.http.Etag</b>. If they compare equal according to the rules for weak validation (see RFC7232), a 304 is sent.</p>
<p>Secondly, <b>req.http.If-Modified-Since</b> is compared against <b>resp.http.Last-Modified</b> or, if it is unset or weak, against the point in time when the object was last modified based on the <b>Date</b> and <b>Age</b> headers received with the backend response which created the object. If the object has not been modified based on that comparison, a 304 is sent.</p>
<p>resp.time</p> <p>Type: TIME</p><p>Readable from: vcl_deliver, vcl_synth</p>
<p>The time when we started preparing the response, just before entering <b>vcl_synth {}</b> or <b>vcl_deliver {}</b>.</p>
<h3>Special variables</h3>
<p>now</p> <p>Type: TIME</p><p>Readable from: all</p>
<p>The current time, in seconds since the UNIX epoch.</p>
<p>When converted to STRING in expressions it returns a formatted timestamp like <b>Tue, 20 Feb 2018 09:30:31 GMT</b></p>
<p><b>now</b> remains stable for the duration of any built-in VCL subroutine to make time-based calculations predictable and avoid edge cases.</p>
<p>In other words, even if considerable amounts of time are spent in VCL, <b>now</b> will always represent the point in time when the respective built-in VCL subroutine was entered. <b>now</b> is thus not suitable for any kind of time measurements. See <i>std.timestamp()</i>, <i>std.now()</i> and <i>std.timed_call()</i> in <i><a href="/docs/linux/man/3-vmod_std/">vmod_std</a>(3)</i>.</p>
<h3>sess</h3>
<p>A session corresponds to the &quot;conversation&quot; that Varnish has with a single client connection, over which one or more request/response transactions may take place. It may comprise the traffic over an HTTP/1 keep-alive connection, or the multiplexed traffic over an HTTP/2 connection.</p>
<p>sess.idle_send_timeout</p> <p>Type: DURATION</p><p>Readable from: client</p>
<p>Writable from: client</p>
<p>Unsettable from: client</p>
<p>Send timeout for individual pieces of data on client connections, defaults to the <b>idle_send_timeout</b> parameter, see <i><a href="/docs/linux/man/1-varnishd/">varnishd</a>(1)</i></p>
<p>sess.send_timeout</p> <p>Type: DURATION</p><p>Readable from: client</p>
<p>Writable from: client</p>
<p>Unsettable from: client</p>
<p>Total timeout for ordinary HTTP1 responses, defaults to the <b>send_timeout</b> parameter, see <i><a href="/docs/linux/man/1-varnishd/">varnishd</a>(1)</i></p>
<p>sess.timeout_idle</p> <p>Type: DURATION</p><p>Readable from: client</p>
<p>Writable from: client</p>
<p>Unsettable from: client</p>
<p>Idle timeout for this session, defaults to the <b>timeout_idle</b> parameter, see <i><a href="/docs/linux/man/1-varnishd/">varnishd</a>(1)</i></p>
<p>sess.timeout_linger</p> <p>Type: DURATION</p><p>Readable from: client</p>
<p>Writable from: client</p>
<p>Unsettable from: client</p>
<p>Linger timeout for this session, defaults to the <b>timeout_linger</b> parameter, see <i><a href="/docs/linux/man/1-varnishd/">varnishd</a>(1)</i></p>
<p>sess.xid <b>VCL &gt;= 4.1</b></p> <p>Type: INT</p><p>Readable from: client, backend</p>
<p>Unique ID of this session.</p>
<h3>storage</h3>
<p>storage.&lt;name&gt;.free_space</p> <p>Type: BYTES</p><p>Readable from: client, backend</p>
<p>Default: 0</p>
<p>Free space available in the named stevedore. Only available for the malloc stevedore.</p>
<p>storage.&lt;name&gt;.happy</p> <p>Type: BOOL</p><p>Readable from: client, backend</p>
<p>Default: true</p>
<p>Health status for the named stevedore. Not available in any of the current stevedores.</p>
<p>storage.&lt;name&gt;.used_space</p> <p>Type: BYTES</p><p>Readable from: client, backend</p>
<p>Default: 0</p>
<p>Used space in the named stevedore. Only available for the malloc stevedore.</p>
<h3>Protected header fields</h3>
<p>The <b>content-length</b> and <b>transfer-encoding</b> headers are read-only. They must be preserved to ensure HTTP/1 framing remains consistent and maintain a proper request and response synchronization with both clients and backends.</p>
<p>VMODs can still update these headers, when there is a reason to change the framing, such as a transformation of a request or response body.</p> <h3>HTTP response status</h3>
<p>A HTTP status code has 3 digits XYZ where X must be between 1 and 5 included. Since it is not uncommon to see HTTP clients or servers relying on non-standard or even invalid status codes, Varnish can work with any status between 100 and 999.</p>
<p>Within VCL code it is even possible to use status codes in the form VWXYZ as long as the overall value is lower than 65536, but only the XYZ part will be sent to the client, by which time the X must also have become non-zero.</p>
<p>The VWXYZ form of status codes can be communicate extra information in <b>resp.status</b> and <b>beresp.status</b> to <b>return(synth(...))</b> and <b>return(error(...))</b>, to indicate which synthetic content to produce:</p> 
<pre>sub vcl_recv {
    if ([...]) {
        return synth(12404);
    }
}
sub vcl_synth {
    if (resp.status == 12404) {
        [...]       // this specific 404
    } else if (resp.status % 1000 == 404) {
        [...]       // all other 404's
    }
}
</pre>
<p>The <b>obj.status</b> variable will inherit the VWXYZ form, but in a ban expression only the XYZ part will be available. The VWXYZ form is strictly limited to VCL execution.</p>
<p>Assigning an HTTP standardized code to <b>resp.status</b> or <b>beresp.status</b> will also set <b>resp.reason</b> or <b>beresp.reason</b> to the corresponding status message.</p> <h3>304 handling</h3>
<p>For a 304 response, Varnish core code amends <b>beresp</b> before calling <i>vcl_backend_response</i>:</p> <ul> <li>If the gzip status changed, <b>Content-Encoding</b> is unset and any <b>Etag</b> is weakened</li> <li>Any headers not present in the 304 response are copied from the existing cache object. <b>Content-Length</b> is copied if present in the existing cache object and discarded otherwise.</li> <li>The status gets set to 200.</li>
</ul><p><i>beresp.was_304</i> marks that this conditional response processing has happened.</p>
<p>Note: Backend conditional requests are independent of client conditional requests, so clients may receive 304 responses no matter if a backend request was conditional.</p> <h3>beresp.ttl / beresp.grace / beresp.keep</h3>
<p>Before calling <i>vcl_backend_response</i>, core code sets <b>beresp.ttl</b> based on the response status and the response headers <b>Age</b>, <b>Cache-Control</b> or <b>Expires</b> and <b>Date</b> as follows:</p> <ul> <li>If present and valid, the value of the <b>Age</b> header is effectively deduced from all ttl calculations.</li> <li>For status codes 200, 203, 204, 300, 301, 304, 404, 410 and 414:</li>
</ul> <ul> <li>If <b>Cache-Control</b> contains an <b>s-maxage</b> or <b>max-age</b> field (in that order of preference), the ttl is set to the respective non-negative value or 0 if negative.</li> <li>Otherwise, if no <b>Expires</b> header exists, the default ttl is used.</li> <li>Otherwise, if <b>Expires</b> contains a time stamp before <b>Date</b>, the ttl is set to 0.</li> <li>Otherwise, if no <b>Date</b> header is present or the <b>Date</b> header timestamp differs from the local clock by no more than the <i>clock_skew</i> parameter, the ttl is set to</li>
</ul> <ul> <li>0 if <b>Expires</b> denotes a past timestamp or</li> <li>the difference between the local clock and the <b>Expires</b> header otherwise.</li>
</ul>
<dl> 
<dt>•</dt> 
<dd>Otherwise, the ttl is set to the difference between <b>Expires</b> and <b>Date</b></dd>
</dl>
<ul> <li>For status codes 302 and 307, the calculation is identical except that the default ttl is not used and -1 is returned if neither <b>Cache-Control</b> nor <b>Expires</b> exists.</li> <li>For all other status codes, ttl -1 is returned.</li>
</ul><p><b>beresp.grace</b> defaults to the <i>default_grace</i> parameter.</p>
<p>For a non-negative ttl, if <b>Cache-Control</b> contains a <b>stale-while-revalidate</b> field value, <b>beresp.grace</b> is set to that value if non-negative or 0 otherwise.</p>
<p><b>beresp.keep</b> defaults to the <i>default_keep</i> parameter.</p> <h2>SEE ALSO</h2> <ul> <li><i><a href="/docs/linux/man/1-varnishd/">varnishd</a>(1)</i></li> <li><i><a href="/docs/linux/man/7-vcl/">vcl</a>(7)</i></li>
</ul><h2>HISTORY</h2>
<p>VCL was developed by Poul-Henning Kamp in cooperation with Verdens Gang AS, Redpill Linpro and Varnish Software. This manual page is written by Per Buer, Poul-Henning Kamp, Martin Blix Grydeland, Kristian Lyngstøl, Lasse Karstensen and others.</p> <h2>COPYRIGHT</h2>
<p>This document is licensed under the same license as Varnish itself. See LICENSE for details.</p> <ul> <li>Copyright (c) 2006 Verdens Gang AS</li> <li>Copyright (c) 2006-2021 Varnish Software AS</li>
</ul>
