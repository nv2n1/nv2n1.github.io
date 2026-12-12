---
title: "vsl(7)"
name: "vsl"
section: "7"
letter: "v"
url: "/docs/linux/man/7-vsl/"
description: "VSL – Shared Memory Logging"
---

<p>VSL &#8211; Shared Memory Logging</p>
<h2>Overview</h2>
<p>This document describes the format and content of all the Varnish shared memory logging tags. These tags are used by the <a href="/docs/linux/man/1-varnishlog/">varnishlog</a>(1), <a href="/docs/linux/man/1-varnishtop/">varnishtop</a>(1), etc. logging tools supplied with Varnish.</p>
<h3>VSL tags</h3>
<dl>
<dt><code>Backend -- Backend selected</code></dt>
<dd>Logged when a connection is selected for handling a backend request. </dd>
<p> The format is: </p>
<pre>%d %s %s
| | |
| | +- Backend display name
| +---- VCL name
+------- Connection file descriptor</pre>
<dt><code>BackendClose -- Backend connection closed</code></dt>
<dd>Logged when a backend connection is closed. </dd>
<p> The format is: </p>
<pre>%d %s [ %s ]
| | |
| | +- Optional reason
| +------ Backend display name
+--------- Connection file descriptor</pre>
<dt><code>BackendOpen -- Backend connection opened</code></dt>
<dd>Logged when a new backend connection is opened. </dd>
<p> The format is: </p>
<pre>%d %s %s %s
| | | |
| | | +- Remote port
| | +---- Remote address
| +------- Backend display name
+---------- Connection file descriptor</pre>
<dt><code>BackendReuse -- Backend connection put up for reuse</code></dt>
<dd>Logged when a backend connection is put up for reuse by a later connection. </dd>
<p> The format is: </p>
<pre>%d %s
| |
| +- Backend display name
+---- Connection file descriptor</pre>
<dt><code>Backend_health -- Backend health check</code></dt>
<dd>The result of a backend health probe. </dd>
<p> The format is: </p>
<pre>%s %s %s %u %u %u %f %f %s
| | | | | | | | |
| | | | | | | | +- Probe HTTP response
| | | | | | | +---- Average response time
| | | | | | +------- Response time
| | | | | +---------- Probe window size
| | | | +------------- Probe threshold level
| | | +---------------- Number of good probes in window
| | +------------------- Probe window bits
| +---------------------- Status message
+------------------------- Backend name</pre>
<dt><code>Begin -- Marks the start of a VXID</code></dt>
<dd>The first record of a VXID transaction. </dd>
<p> The format is: </p>
<pre>%s %d %s
| | |
| | +- Reason
| +---- Parent vxid
+------- Type (&quot;sess&quot;, &quot;req&quot; or &quot;bereq&quot;)</pre>
<dt><code>BereqAcct -- Backend request accounting</code></dt>
<dd>Contains byte counters from backend request processing. </dd>
<p> The format is: </p>
<pre>%d %d %d %d %d %d
| | | | | |
| | | | | +- Total bytes received
| | | | +---- Body bytes received
| | | +------- Header bytes received
| | +---------- Total bytes transmitted
| +------------- Body bytes transmitted
+---------------- Header bytes transmitted</pre>
<dt><code>BereqHeader -- Backend request header</code></dt>
<dd>HTTP header contents. </dd>
<p> The format is: </p>
<pre>%s: %s
| |
| +- Header value
+----- Header name</pre>
<dt><code>BereqMethod -- Backend request method</code></dt>
<dd>The HTTP request method used.</dd>
<dt><code>BereqProtocol -- Backend request protocol</code></dt>
<dd>The HTTP protocol version information.</dd>
<dt><code>BereqURL -- Backend request URL</code></dt>
<dd>The HTTP request URL.</dd>
<dt><code>BerespHeader -- Backend response header</code></dt>
<dd>HTTP header contents. </dd>
<p> The format is: </p>
<pre>%s: %s
| |
| +- Header value
+----- Header name</pre>
<dt><code>BerespProtocol -- Backend response protocol</code></dt>
<dd>The HTTP protocol version information.</dd>
<dt><code>BerespReason -- Backend response response</code></dt>
<dd>The HTTP response string received.</dd>
<dt><code>BerespStatus -- Backend response status</code></dt>
<dd>The HTTP status code received.</dd>
<dt><code>BogoHeader -- Bogus HTTP received</code></dt>
<dd>Contains the first 20 characters of received HTTP headers we could not make sense of. Applies to both req.http and beresp.http.</dd>
<dt><code>CLI -- CLI communication</code></dt>
<dd>CLI communication between varnishd master and child process.</dd>
<dt><code>Debug -- Debug messages</code></dt>
<dd>Debug messages can normally be ignored, but are sometimes helpful during trouble-shooting. Most debug messages must be explicitly enabled with parameters.</dd>
<dt><code>ESI_BodyBytes -- ESI body fragment byte counter</code></dt>
<dd>Contains the body byte count for this ESI body fragment. This number does not include any transfer encoding overhead. </dd>
<p> The format is: </p>
<pre>%d
|
+- Body bytes</pre>
<dt><code>ESI_xmlerror -- ESI parser error or warning message</code></dt>
<dd>An error or warning was generated during parsing of an ESI object. The log record describes the problem encountered.</dd>
<dt><code>End -- Marks the end of a VXID</code></dt>
<dd>The last record of a VXID transaction.</dd>
<dt><code>Error -- Error messages</code></dt>
<dd>Error messages are stuff you probably want to know.</dd>
<dt><code>ExpBan -- Object evicted due to ban</code></dt>
<dd>Logs the VXID when an object is banned.</dd>
<dt><code>ExpKill -- Object expiry event</code></dt>
<dd>Logs events related to object expiry. The events are:</dd>
<dt><code>EXP_Rearm</code></dt>
<dd>Logged when the expiry time of an object changes.</dd>
<dt><code>EXP_Inbox</code></dt>
<dd>Logged when the expiry thread picks an object from the inbox for processing.</dd>
<dt><code>EXP_Kill</code></dt>
<dd>Logged when the expiry thread kills an object from the inbox.</dd>
<dt><code>EXP_When</code></dt>
<dd>Logged when the expiry thread moves an object on the binheap.</dd>
<dt><code>EXP_Expired</code></dt>
<dd>Logged when the expiry thread expires an object.</dd>
<dt><code>LRU_Cand</code></dt>
<dd>Logged when an object is evaluated for LRU force expiry.</dd>
<dt><code>LRU</code></dt>
<dd>Logged when an object is force expired due to LRU.</dd>
<dt><code>LRU_Fail</code></dt>
<dd>Logged when no suitable candidate object is found for LRU force expiry. </dd>
<p> The format is: </p>
<pre>EXP_Rearm p=%p E=%f e=%f f=0x%x
EXP_Inbox p=%p e=%f f=0x%x
EXP_Kill p=%p e=%f f=0x%x
EXP_When p=%p e=%f f=0x%x
EXP_Expired x=%u t=%f
LRU_Cand p=%p f=0x%x r=%d
LRU x=%u
LRU_Fail
Legend:
p=%p Objcore pointer
t=%f Remaining TTL (s)
e=%f Expiry time (unix epoch)
E=%f Old expiry time (unix epoch)
f=0x%x Objcore flags
r=%d Objcore refcount
x=%u Object VXID</pre>
<dt><code>FetchError -- Error while fetching object</code></dt>
<dd>Logs the error message of a failed fetch operation.</dd>
<dt><code>Fetch_Body -- Body fetched from backend</code></dt>
<dd>Ready to fetch body from backend. </dd>
<p> The format is: </p>
<pre>%d (%s) %s
| | |
| | +---- 'stream' or '-'
| +--------- Text description of body fetch mode
+------------- Body fetch mode</pre>
<dt><code>Gzip -- G(un)zip performed on object</code></dt>
<dd>A Gzip record is emitted for each instance of gzip or gunzip work performed. Worst case, an ESI transaction stored in gzip&#8217;ed objects but delivered gunziped, will run into many of these. </dd>
<p> The format is: </p>
<pre>%c %c %c %d %d %d %d %d
| | | | | | | |
| | | | | | | +- Bit length of compressed data
| | | | | | +---- Bit location of 'last' bit
| | | | | +------- Bit location of first deflate block
| | | | +---------- Bytes output
| | | +------------- Bytes input
| | +---------------- 'E': ESI, '-': Plain object
| +------------------- 'F': Fetch, 'D': Deliver
+---------------------- 'G': Gzip, 'U': Gunzip, 'u': Gunzip-test</pre>
<p>Examples: </p>
<pre>U F E 182 159 80 80 1392
G F E 159 173 80 1304 1314</pre>
<dt><code>Hash -- Value added to hash</code></dt>
<dd>This value was added to the object lookup hash. </dd>
<p> NB: This log record is masked by default.</p>
<dt><code>Hit -- Hit object in cache</code></dt>
<dd>Object looked up in cache. Shows the VXID of the object.</dd>
<dt><code>HitPass -- Hit for pass object in cache.</code></dt>
<dd>Hit-for-pass object looked up in cache. Shows the VXID of the hit-for-pass object.</dd>
<dt><code>HttpGarbage -- Unparseable HTTP request</code></dt>
<dd>Logs the content of unparseable HTTP requests.</dd>
<dt><code>Length -- Size of object body</code></dt>
<dd>Logs the size of a fetch object body.</dd>
<dt><code>Link -- Links to a child VXID</code></dt>
<dd>Links this VXID to any child VXID it initiates. </dd>
<p> The format is: </p>
<pre>%s %d %s
| | |
| | +- Reason
| +---- Child vxid
+------- Child type (&quot;req&quot; or &quot;bereq&quot;)</pre>
<dt><code>LostHeader -- Failed attempt to set HTTP header</code></dt>
<dd>Logs the header name of a failed HTTP header operation due to resource exhaustion or configured limits.</dd>
<dt><code>ObjHeader -- Object header</code></dt>
<dd>HTTP header contents. </dd>
<p> The format is: </p>
<pre>%s: %s
| |
| +- Header value
+----- Header name</pre>
<dt><code>ObjProtocol -- Object protocol</code></dt>
<dd>The HTTP protocol version information.</dd>
<dt><code>ObjReason -- Object response</code></dt>
<dd>The HTTP response string received.</dd>
<dt><code>ObjStatus -- Object status</code></dt>
<dd>The HTTP status code received.</dd>
<dt><code>PipeAcct -- Pipe byte counts</code></dt>
<dd>Contains byte counters for pipe sessions. </dd>
<p> The format is: </p>
<pre>%d %d %d %d
| | | |
| | | +------- Piped bytes to client
| | +---------- Piped bytes from client
| +------------- Backend request headers
+---------------- Client request headers</pre>
<dt><code>ReqAcct -- Request handling byte counts</code></dt>
<dd>Contains byte counts for the request handling. This record is not logged for ESI sub-requests, but the sub-requests&#8217; response body count is added to the main request. </dd>
<p> The format is: </p>
<pre>%d %d %d %d %d %d
| | | | | |
| | | | | +- Total bytes transmitted
| | | | +---- Body bytes transmitted
| | | +------- Header bytes transmitted
| | +---------- Total bytes received
| +------------- Body bytes received
+---------------- Header bytes received</pre>
<dt><code>ReqHeader -- Client request header</code></dt>
<dd>HTTP header contents. </dd>
<p> The format is: </p>
<pre>%s: %s
| |
| +- Header value
+----- Header name</pre>
<dt><code>ReqMethod -- Client request method</code></dt>
<dd>The HTTP request method used.</dd>
<dt><code>ReqProtocol -- Client request protocol</code></dt>
<dd>The HTTP protocol version information.</dd>
<dt><code>ReqStart -- Client request start</code></dt>
<dd>Start of request processing. Logs the client IP address and port number. </dd>
<p> The format is: </p>
<pre>%s %s
| |
| +- Port number
+---- IP address</pre>
<dt><code>ReqURL -- Client request URL</code></dt>
<dd>The HTTP request URL.</dd>
<dt><code>RespHeader -- Client response header</code></dt>
<dd>HTTP header contents. </dd>
<p> The format is: </p>
<pre>%s: %s
| |
| +- Header value
+----- Header name</pre>
<dt><code>RespProtocol -- Client response protocol</code></dt>
<dd>The HTTP protocol version information.</dd>
<dt><code>RespReason -- Client response response</code></dt>
<dd>The HTTP response string received.</dd>
<dt><code>RespStatus -- Client response status</code></dt>
<dd>The HTTP status code received.</dd>
<dt><code>SessClose -- Client connection closed</code></dt>
<dd>SessionClose is the last record for any client connection. </dd>
<p> The format is: </p>
<pre>%s %f
| |
| +- How long the session was open
+---- Why the connection closed</pre>
<dt><code>SessOpen -- Client connection opened</code></dt>
<dd>The first record for a client connection, with the socket-endpoints of the connection. </dd>
<p> The format is: </p>
<pre>%s %d %s %s %s %d
| | | | | |
| | | | | +- File descriptor number
| | | | +---- Local TCP port ('-' if !$log_local_addr)
| | | +------- Local IPv4/6 address ('-' if !$log_local_addr)
| | +---------- Listen socket
| +------------- Client TCP socket
+---------------- Client IPv4/6 address</pre>
<dt><code>Storage -- Where object is stored</code></dt>
<dd>Type and name of the storage backend the object is stored in. </dd>
<p> The format is: </p>
<pre>%s %s
| |
| +- Name of storage backend
+---- Type (&quot;malloc&quot;, &quot;file&quot;, &quot;persistent&quot; etc.)</pre>
<dt><code>TTL -- TTL set on object</code></dt>
<dd>A TTL record is emitted whenever the ttl, grace or keep values for an object is set. </dd>
<p> The format is: </p>
<pre>%s %d %d %d %d [ %d %d %u %u ]
| | | | | | | | |
| | | | | | | | +- Max-Age from Cache-Control header
| | | | | | | +---- Expires header
| | | | | | +------- Date header
| | | | | +---------- Age (incl Age: header value)
| | | | +--------------- Reference time for TTL
| | | +------------------ Keep
| | +--------------------- Grace
| +------------------------ TTL
+--------------------------- &quot;RFC&quot; or &quot;VCL&quot;</pre>
<p>The last four fields are only present in &quot;RFC&quot; headers. </p>
<p> Examples: </p>
<pre>RFC 60 -1 -1 1312966109 1312966109 1312966109 0 60
VCL 120 10 0 1312966111</pre>
<dt><code>Timestamp -- Timing information</code></dt>
<dd>Contains timing information for the Varnish worker threads. </dd>
<p> Time stamps are issued by Varnish on certain events, and show the absolute time of the event, the time spent since the start of the work unit, and the time spent since the last timestamp was logged. See <a href="/docs/linux/man/7-vsl/">vsl</a>(7) for information about the individual timestamps. </p>
<p> The format is: </p>
<pre>%s: %f %f %f
| | | |
| | | +- Time since last timestamp
| | +---- Time since start of work unit
| +------- Absolute time of event
+----------- Event label</pre>
<dt><code>VCL_Error -- VCL execution error message</code></dt>
<dd>Logs error messages generated during VCL execution.</dd>
<dt><code>VCL_Log -- Log statement from VCL</code></dt>
<dd>User generated log messages insert from VCL through std.log()</dd>
<dt><code>VCL_acl -- VSL ACL check results</code></dt>
<dd>Logs VCL ACL evaluation results.</dd>
<dt><code>VCL_call -- VCL method called</code></dt>
<dd>Logs the VCL method name when a VCL method is called.</dd>
<dt><code>VCL_return -- VCL method return value</code></dt>
<dd>Logs the VCL method terminating statement.</dd>
<dt><code>VCL_trace -- VCL trace data</code></dt>
<dd>Logs VCL execution trace data. </dd>
<p> The format is: </p>
<pre>%u %u.%u
| | |
| | +- VCL program line position
| +---- VCL program line number
+------- VCL trace point index</pre>
<p>NB: This log record is masked by default.</p>
<dt><code>VSL -- VSL API warnings and error message</code></dt>
<dd>Warnings and error messages genererated by the VSL API while reading the shared memory log.</dd>
<dt><code>WorkThread -- Logs thread start/stop events</code></dt>
<dd>Logs worker thread creation and termination events. </dd>
<p> The format is: </p>
<pre>%p %s
| |
| +- [start|end]
+---- Worker struct pointer</pre>
<p>NB: This log record is masked by default.</dl>
<h2>Timestamps</h2>
<p>Timestamps are inserted in the log on completing certain events during the worker thread&#8217;s task handling. The timestamps has a label showing which event was completed. The reported fields show the absolute time of the event, the time spent since the start of the task and the time spent since the last timestamp was logged. </p>
<p> The timestamps logged automatically by Varnish are inserted after completing events that are expected to have delays (e.g. network IO or spending time on a waitinglist). Timestamps can also be inserted from VCL using the std.timestamp() method. If one is doing time consuming tasks in the VCL configuration, it&#8217;s a good idea to log a timestamp after completing that task. This keeps the timing information in subsequent timestamps from including the time spent on the VCL event.</p>
<h3>Request handling timestamps</h3>
<dl>
<dt><code>Start</code></dt>
<dd>The start of request processing (first byte received or restart).</dd>
<dt><code>Req</code></dt>
<dd>Complete client request received.</dd>
<dt><code>ReqBody</code></dt>
<dd>Client request body processed (discarded, cached or passed to the backend).</dd>
<dt><code>Waitinglist</code></dt>
<dd>Came off waitinglist.</dd>
<dt><code>Fetch</code></dt>
<dd>Fetch processing finished (completely fetched or ready for streaming).</dd>
<dt><code>Process</code></dt>
<dd>Processing finished, ready to deliver the client response.</dd>
<dt><code>Resp</code></dt>
<dd>Delivery of response to the client finished.</dd>
<dt><code>Restart</code></dt>
<dd>Client request is being restarted.</dd></dl>
<h3>Pipe handling timestamps</h3>
<dl>
<dt><code>Pipe</code></dt>
<dd>Opened a pipe to the backend and forwarded the request.</dd>
<dt><code>PipeSess</code></dt>
<dd>The pipe session has finished.</dd></dl>
<h3>Backend fetch timestamps</h3>
<dl>
<dt><code>Start</code></dt>
<dd>Start of the backend fetch processing.</dd>
<dt><code>Bereq</code></dt>
<dd>Backend request sent.</dd>
<dt><code>Beresp</code></dt>
<dd>Backend response headers received.</dd>
<dt><code>BerespBody</code></dt>
<dd>Backend response body received.</dd>
<dt><code>Retry</code></dt>
<dd>Backend request is being retried.</dd>
<dt><code>Error</code></dt>
<dd>Backend request failed to vcl_backend_error.</dd></dl>
<h2>History</h2>
<p>This document was initially written by Poul-Henning Kamp, and later updated by Martin Blix Grydeland.</p>
<h2>See Also</h2>
<dl>
<dt>&bull;</dt>
<dd><a href="/docs/linux/man/1-varnishlog/">varnishlog</a>(1)</dd>
<dt>&bull;</dt>
<dd><a href="/docs/linux/man/1-varnishhist/">varnishhist</a>(1)</dd>
<dt>&bull;</dt>
<dd><a href="/docs/linux/man/1-varnishncsa/">varnishncsa</a>(1)</dd>
<dt>&bull;</dt>
<dd><a href="/docs/linux/man/1-varnishtop/">varnishtop</a>(1) </dd>
</dl>