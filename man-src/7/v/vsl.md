---
title: "vsl(7)"
name: "vsl"
section: "7"
letter: "v"
url: "/docs/linux/man/7-vsl/"
description: "VSL – Varnish Shared Memory Logging"
---

<p>VSL - Varnish Shared Memory Logging</p> <h2>OVERVIEW</h2>
<p>This document describes the format and content of all the Varnish shared memory logging tags. These tags are used by the <a href="/docs/linux/man/1-varnishlog/">varnishlog</a>(1), <a href="/docs/linux/man/1-varnishtop/">varnishtop</a>(1), etc. logging tools supplied with Varnish.</p> <h3>VSL tags</h3> <dl> 
<dt><b>BackendClose - Backend connection closed</b></dt> 
<dd>Logged when a backend connection is closed. <p>The format is:</p> </dd>
</dl> 
<pre>%d %s %s [ %s ]
|  |  |    |
|  |  |    +- Optional reason, see SessClose for explanation
|  |  +------ &quot;close&quot; or &quot;recycle&quot;
|  +--------- Backend display name
+------------ Connection file descriptor
</pre>
<dl> 
<dt><b>BackendOpen - Backend connection opened</b></dt> 
<dd>Logged when a new backend connection is opened. <p>The format is:</p> </dd>
</dl> 
<pre>%d %s %s %s %s %s %s
|  |  |  |  |  |  |
|  |  |  |  |  |  +- &quot;connect&quot; or &quot;reuse&quot;
|  |  |  |  |  +---- Local port
|  |  |  |  +------- Local address
|  |  |  +---------- Remote port
|  |  +------------- Remote address
|  +---------------- Backend display name
+------------------- Connection file descriptor
</pre>
<dl> 
<dt><b>Backend_health - Backend health check</b></dt> 
<dd>The result of a backend health probe. <p>The format is:</p> </dd>
</dl> 
<pre>%s %s %s %s %u %u %u %f %f %s
|  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  +- Probe HTTP response / error information
|  |  |  |  |  |  |  |  +---- Average response time
|  |  |  |  |  |  |  +------- Response time
|  |  |  |  |  |  +---------- Probe window size
|  |  |  |  |  +------------- Probe threshold level
|  |  |  |  +---------------- Number of good probes in window
|  |  |  +------------------- Probe window bits
|  |  +---------------------- &quot;healthy&quot; or &quot;sick&quot;
|  +------------------------- &quot;Back&quot;, &quot;Still&quot; or &quot;Went&quot;
+---------------------------- Backend name
</pre>
<p>Probe window bits are:</p> 
<pre>'-': Could not connect
'4': Good IPv4
'6': Good IPv6
'U': Good UNIX
'x': Error Xmit
'X': Good Xmit
'r': Error Recv
'R': Good Recv
'H': Happy
</pre>
<p>When the backend is just created, the window bits for health check slots that haven't run yet appear as '-' like failures to connect.</p>
<dl> 
<dt><b>Begin - Marks the start of a VXID</b></dt> 
<dd>The first record of a VXID transaction. <p>The format is:</p> </dd>
</dl> 
<pre>%s %d %s [%u]
|  |  |   |
|  |  |   +- Task sub-level
|  |  +----- Reason
|  +-------- Parent vxid
+----------- Type (&quot;sess&quot;, &quot;req&quot; or &quot;bereq&quot;)
</pre>
<dl> 
<dt><b>BereqAcct - Backend request accounting</b></dt> 
<dd>Contains byte counters from backend request processing. <p>The format is:</p> </dd>
</dl> 
<pre>%d %d %d %d %d %d
|  |  |  |  |  |
|  |  |  |  |  +- Total bytes received
|  |  |  |  +---- Body bytes received
|  |  |  +------- Header bytes received
|  |  +---------- Total bytes transmitted
|  +------------- Body bytes transmitted
+---------------- Header bytes transmitted
</pre>
<dl> 
<dt><b>BereqHeader - Backend request header</b></dt> 
<dd>HTTP header contents. <p>The format is:</p> </dd>
</dl> 
<pre>%s: %s
|   |
|   +- Header value
+----- Header name
</pre>
<p>NOTE: HTTP header fields are free form records and not strictly made of 2 fields. Accessing a specific header with the prefix notation helps treating the header value as a single string.</p>
<dl> 
<dt><b>BereqMethod - Backend request method</b></dt> 
<dd>The HTTP request method used.</dd> 
<dt><b>BereqProtocol - Backend request protocol</b></dt> 
<dd>The HTTP protocol version information.</dd> 
<dt><b>BereqURL - Backend request URL</b></dt> 
<dd>The HTTP request URL.</dd> 
<dt><b>BereqUnset - Backend request unset header</b></dt> 
<dd>HTTP header contents. <p>The format is:</p> </dd>
</dl> 
<pre>%s: %s
|   |
|   +- Header value
+----- Header name
</pre>
<p>NOTE: HTTP header fields are free form records and not strictly made of 2 fields. Accessing a specific header with the prefix notation helps treating the header value as a single string.</p>
<dl> 
<dt><b>BerespHeader - Backend response header</b></dt> 
<dd>HTTP header contents. <p>The format is:</p> </dd>
</dl> 
<pre>%s: %s
|   |
|   +- Header value
+----- Header name
</pre>
<p>NOTE: HTTP header fields are free form records and not strictly made of 2 fields. Accessing a specific header with the prefix notation helps treating the header value as a single string.</p>
<dl> 
<dt><b>BerespProtocol - Backend response protocol</b></dt> 
<dd>The HTTP protocol version information.</dd> 
<dt><b>BerespReason - Backend response reason</b></dt> 
<dd>The HTTP response reason string.</dd> 
<dt><b>BerespStatus - Backend response status</b></dt> 
<dd>The HTTP response status code.</dd> 
<dt><b>BerespUnset - Backend response unset header</b></dt> 
<dd>HTTP header contents. <p>The format is:</p> </dd>
</dl> 
<pre>%s: %s
|   |
|   +- Header value
+----- Header name
</pre>
<p>NOTE: HTTP header fields are free form records and not strictly made of 2 fields. Accessing a specific header with the prefix notation helps treating the header value as a single string.</p>
<dl> 
<dt><b>BogoHeader - Bogus HTTP received</b></dt> 
<dd>Contains the first 20 characters of received HTTP headers we could not make sense of. Applies to both req.http and beresp.http.</dd> 
<dt><b>CLI - CLI communication</b></dt> 
<dd>CLI communication between varnishd master and child process.</dd> 
<dt><b>Debug - Debug messages</b></dt> 
<dd>Debug messages can normally be ignored, but are sometimes helpful during trouble-shooting. Most debug messages must be explicitly enabled with parameters. <p>Debug messages may be added, changed or removed without prior notice and shouldn't be considered stable.</p> <p>NB: This log record is masked by default.</p> </dd> 
<dt><b>ESI_xmlerror - ESI parser error or warning message</b></dt> 
<dd>An error or warning was generated during parsing of an ESI object. The log record describes the problem encountered.</dd> 
<dt><b>End - Marks the end of a VXID</b></dt> 
<dd>The last record of a VXID transaction.</dd> 
<dt><b>Error - Error messages</b></dt> 
<dd>Error messages are stuff you probably want to know.</dd> 
<dt><b>ExpBan - Object evicted due to ban</b></dt> 
<dd>Logs the VXID when an object is banned.</dd> 
<dt><b>ExpKill - Object expiry event</b></dt> 
<dd>Logs events related to object expiry. The events are:</dd>
</dl> <dl> 
<dt><b>EXP_Rearm</b></dt> 
<dd>Logged when the expiry time of an object changes.</dd> 
<dt><b>EXP_Inbox</b></dt> 
<dd>Logged when the expiry thread picks an object from the inbox for processing.</dd> 
<dt><b>EXP_Kill</b></dt> 
<dd>Logged when the expiry thread kills an object from the inbox.</dd> 
<dt><b>EXP_When</b></dt> 
<dd>Logged when the expiry thread moves an object on the binheap.</dd> 
<dt><b>EXP_Inspect</b></dt> 
<dd>Logged when the expiry thread inspects the next object scheduled to expire.</dd> 
<dt><b>EXP_Expired</b></dt> 
<dd>Logged when the expiry thread expires an object.</dd> 
<dt><b>EXP_Removed</b></dt> 
<dd>Logged when the expiry thread removes an object before expiry.</dd> 
<dt><b>VBF_Superseded</b></dt> 
<dd>Logged when an object supersedes another.</dd> 
<dt><b>LRU_Cand</b></dt> 
<dd>Logged when an object is evaluated for LRU force expiry.</dd> 
<dt><b>LRU</b></dt> 
<dd>Logged when an object is force expired due to LRU.</dd> 
<dt><b>LRU_Fail</b></dt> 
<dd>Logged when no suitable candidate object is found for LRU force expiry.</dd>
</dl>
<p>The format is:</p> 
<pre>EXP_Rearm p=%p E=%f e=%f f=0x%x
EXP_Inbox p=%p e=%f f=0x%x
EXP_Kill p=%p e=%f f=0x%x
EXP_When p=%p e=%f f=0x%x
EXP_Inspect p=%p e=%f f=0x%x
EXP_Expired x=%u t=%f h=%u
EXP_Removed x=%u t=%f h=%u
VBF_Superseded x=%u n=%u
LRU_Cand p=%p f=0x%x r=%d
LRU x=%u
LRU_Fail
Legend:
p=%p         Objcore pointer
t=%f         Remaining TTL (s)
e=%f         Expiry time (unix epoch)
E=%f         Old expiry time (unix epoch)
f=0x%x       Objcore flags
r=%d         Objcore refcount
x=%u         Object VXID
n=%u         New object VXID
h=%u         Objcore hits
</pre>
<dl> 
<dt><b>FetchError - Error while fetching object</b></dt> 
<dd>Logs the error message of a failed fetch operation.</dd> 
<dt><b>Fetch_Body - Body fetched from backend</b></dt> 
<dd>Ready to fetch body from backend. <p>The format is:</p> </dd>
</dl> 
<pre>%d %s %s
|  |  |
|  |  +---- 'stream' or '-'
|  +------- Text description of body fetch mode
+---------- Body fetch mode
</pre>
<dl> 
<dt><b>Filters - Body filters</b></dt> 
<dd>List of filters applied to the body</dd> 
<dt><b>Gzip - G(un)zip performed on object</b></dt> 
<dd>A Gzip record is emitted for each instance of gzip or gunzip work performed. Worst case, an ESI transaction stored in gzipped objects but delivered gunzipped, will run into many of these. <p>The format is:</p> </dd>
</dl> 
<pre>%c %c %c %d %d %d %d %d
|  |  |  |  |  |  |  |
|  |  |  |  |  |  |  +- Bit length of compressed data
|  |  |  |  |  |  +---- Bit location of 'last' bit
|  |  |  |  |  +------- Bit location of first deflate block
|  |  |  |  +---------- Bytes output
|  |  |  +------------- Bytes input
|  |  +---------------- 'E': ESI, '-': Plain object
|  +------------------- 'F': Fetch, 'D': Deliver
+---------------------- 'G': Gzip, 'U': Gunzip, 'u': Gunzip-test
</pre>
<p>Examples:</p> 
<pre>U F E 182 159 80 80 1392
G F E 159 173 80 1304 1314
</pre>
<dl> 
<dt><b>H2RxBody - Received HTTP2 frame body</b></dt> 
<dd>Binary data</dd> 
<dt><b>H2RxHdr - Received HTTP2 frame header</b></dt> 
<dd>Binary data</dd> 
<dt><b>H2TxBody - Transmitted HTTP2 frame body</b></dt> 
<dd>Binary data</dd> 
<dt><b>H2TxHdr - Transmitted HTTP2 frame header</b></dt> 
<dd>Binary data</dd> 
<dt><b>Hash - Value added to hash</b></dt> 
<dd>This value was added to the object lookup hash. <p>NB: This log record is masked by default.</p> </dd> 
<dt><b>Hit - Hit object in cache</b></dt> 
<dd>Object looked up in cache. <p>The format is:</p> </dd>
</dl> 
<pre>%u %f %f %f [%u [%u]]
|  |  |  |   |   |
|  |  |  |   |   +- Content length
|  |  |  |   +----- Fetched so far
|  |  |  +--------- Keep period
|  |  +------------ Grace period
|  +--------------- Remaining TTL
+------------------ VXID of the object
</pre>
<dl> 
<dt><b>HitMiss - Hit for miss object in cache.</b></dt> 
<dd>Hit-for-miss object looked up in cache. <p>The format is:</p> </dd>
</dl> 
<pre>%u %f
|  |
|  +- Remaining TTL
+---- VXID of the object
</pre>
<dl> 
<dt><b>HitPass - Hit for pass object in cache.</b></dt> 
<dd>Hit-for-pass object looked up in cache. <p>The format is:</p> </dd>
</dl> 
<pre>%u %f
|  |
|  +- Remaining TTL
+---- VXID of the object
</pre>
<dl> 
<dt><b>HttpGarbage - Unparseable HTTP request</b></dt> 
<dd>Logs the content of unparseable HTTP requests.</dd> 
<dt><b>Length - Size of object body</b></dt> 
<dd>Logs the size of a fetch object body.</dd> 
<dt><b>Link - Links to a child VXID</b></dt> 
<dd>Links this VXID to any child VXID it initiates. <p>The format is:</p> </dd>
</dl> 
<pre>%s %d %s [%u]
|  |  |   |
|  |  |   +- Child task sub-level
|  |  +----- Reason
|  +-------- Child vxid
+----------- Child type (&quot;sess&quot;, &quot;req&quot; or &quot;bereq&quot;)
</pre>
<dl> 
<dt><b>LostHeader - Failed attempt to set HTTP header</b></dt> 
<dd>Logs the header name of a failed HTTP header operation due to resource exhaustion or configured limits.</dd> 
<dt><b>Notice - Informational messages about request handling</b></dt> 
<dd>Informational log messages on events occurred during request handling. <p>The format is:</p> </dd>
</dl> 
<pre>%s: %s
|   |
|   +- Short description of the notice message
+----- Manual page containing the detailed description
</pre>
<p>See the NOTICE MESSAGES section below or the individual VMOD manual pages for detailed information of notice messages.</p>
<dl> 
<dt><b>ObjHeader - Object header</b></dt> 
<dd>HTTP header contents. <p>The format is:</p> </dd>
</dl> 
<pre>%s: %s
|   |
|   +- Header value
+----- Header name
</pre>
<p>NOTE: HTTP header fields are free form records and not strictly made of 2 fields. Accessing a specific header with the prefix notation helps treating the header value as a single string.</p>
<dl> 
<dt><b>ObjProtocol - Object protocol</b></dt> 
<dd>The HTTP protocol version information.</dd> 
<dt><b>ObjReason - Object reason</b></dt> 
<dd>The HTTP response reason string.</dd> 
<dt><b>ObjStatus - Object status</b></dt> 
<dd>The HTTP response status code.</dd> 
<dt><b>ObjUnset - Object unset header</b></dt> 
<dd>HTTP header contents. <p>The format is:</p> </dd>
</dl> 
<pre>%s: %s
|   |
|   +- Header value
+----- Header name
</pre>
<p>NOTE: HTTP header fields are free form records and not strictly made of 2 fields. Accessing a specific header with the prefix notation helps treating the header value as a single string.</p>
<dl> 
<dt><b>PipeAcct - Pipe byte counts</b></dt> 
<dd>Contains byte counters for pipe sessions. <p>The format is:</p> </dd>
</dl> 
<pre>%d %d %d %d
|  |  |  |
|  |  |  +------- Piped bytes to client
|  |  +---------- Piped bytes from client
|  +------------- Backend request headers
+---------------- Client request headers
</pre>
<dl> 
<dt><b>Proxy - PROXY protocol information</b></dt> 
<dd>PROXY protocol information. <p>The format is:</p> </dd>
</dl> 
<pre>%d %s %d %s %d
|  |  |  |  |
|  |  |  |  +- server port
|  |  |  +---- server ip
|  |  +------- client port
|  +---------- client ip
+------------- PROXY protocol version
All fields are &quot;local&quot; for PROXY local connections (command 0x0)
</pre>
<dl> 
<dt><b>ProxyGarbage - Unparseable PROXY request</b></dt> 
<dd>A PROXY protocol header was unparseable.</dd> 
<dt><b>ReqAcct - Request handling byte counts</b></dt> 
<dd>Contains byte counts for the request handling. The body bytes count includes transmission overhead (ie: chunked encoding). ESI sub-requests show the body bytes this ESI fragment including any subfragments contributed to the top level request. The format is:</dd>
</dl> 
<pre>%d %d %d %d %d %d
|  |  |  |  |  |
|  |  |  |  |  +- Total bytes transmitted
|  |  |  |  +---- Body bytes transmitted
|  |  |  +------- Header bytes transmitted
|  |  +---------- Total bytes received
|  +------------- Body bytes received
+---------------- Header bytes received
</pre>
<dl> 
<dt><b>ReqHeader - Client request header</b></dt> 
<dd>HTTP header contents. <p>The format is:</p> </dd>
</dl> 
<pre>%s: %s
|   |
|   +- Header value
+----- Header name
</pre>
<p>NOTE: HTTP header fields are free form records and not strictly made of 2 fields. Accessing a specific header with the prefix notation helps treating the header value as a single string.</p>
<dl> 
<dt><b>ReqMethod - Client request method</b></dt> 
<dd>The HTTP request method used.</dd> 
<dt><b>ReqProtocol - Client request protocol</b></dt> 
<dd>The HTTP protocol version information.</dd> 
<dt><b>ReqStart - Client request start</b></dt> 
<dd>Start of request processing. Logs the client address, port number and listener endpoint name (from the -a command-line argument). <p>The format is:</p> </dd>
</dl> 
<pre>%s %s %s
|  |  |
|  |  +-- Listener name (from -a)
|  +----- Client Port number (0 for Unix domain sockets)
+-------- Client IP4/6 address (0.0.0.0 for UDS)
</pre>
<dl> 
<dt><b>ReqURL - Client request URL</b></dt> 
<dd>The HTTP request URL.</dd> 
<dt><b>ReqUnset - Client request unset header</b></dt> 
<dd>HTTP header contents. <p>The format is:</p> </dd>
</dl> 
<pre>%s: %s
|   |
|   +- Header value
+----- Header name
</pre>
<p>NOTE: HTTP header fields are free form records and not strictly made of 2 fields. Accessing a specific header with the prefix notation helps treating the header value as a single string.</p>
<dl> 
<dt><b>RespHeader - Client response header</b></dt> 
<dd>HTTP header contents. <p>The format is:</p> </dd>
</dl> 
<pre>%s: %s
|   |
|   +- Header value
+----- Header name
</pre>
<p>NOTE: HTTP header fields are free form records and not strictly made of 2 fields. Accessing a specific header with the prefix notation helps treating the header value as a single string.</p>
<dl> 
<dt><b>RespProtocol - Client response protocol</b></dt> 
<dd>The HTTP protocol version information.</dd> 
<dt><b>RespReason - Client response reason</b></dt> 
<dd>The HTTP response reason string.</dd> 
<dt><b>RespStatus - Client response status</b></dt> 
<dd>The HTTP response status code.</dd> 
<dt><b>RespUnset - Client response unset header</b></dt> 
<dd>HTTP header contents. <p>The format is:</p> </dd>
</dl> 
<pre>%s: %s
|   |
|   +- Header value
+----- Header name
</pre>
<p>NOTE: HTTP header fields are free form records and not strictly made of 2 fields. Accessing a specific header with the prefix notation helps treating the header value as a single string.</p>
<dl> 
<dt><b>SessClose - Client connection closed</b></dt> 
<dd>SessClose is the last record for any client connection. <p>The format is:</p> </dd>
</dl> 
<pre>%s %f
|  |
|  +- How long the session was open
+---- Why the connection closed
</pre>

<dl> 
<dt><b>Explanation of reasons (first column):</b></dt> 

</dl> <ul> <li><b>REM_CLOSE</b>: Client Closed</li> <li><b>REQ_CLOSE</b>: Client requested close</li> <li><b>REQ_HTTP10</b>: Proto &lt; HTTP/1.1</li> <li><b>RX_BAD</b>: Received bad req/resp</li> <li><b>RX_BODY</b>: Failure receiving body</li> <li><b>RX_JUNK</b>: Received junk data</li> <li><b>RX_OVERFLOW</b>: Received buffer overflow</li> <li><b>RX_TIMEOUT</b>: Receive timeout</li> <li><b>RX_CLOSE_IDLE</b>: timeout_idle reached</li> <li><b>TX_PIPE</b>: Piped transaction</li> <li><b>TX_ERROR</b>: Error transaction</li> <li><b>TX_EOF</b>: EOF transmission</li> <li><b>RESP_CLOSE</b>: Backend/VCL requested close</li> <li><b>OVERLOAD</b>: Out of some resource</li> <li><b>PIPE_OVERFLOW</b>: Session pipe overflow</li> <li><b>RANGE_SHORT</b>: Insufficient data for range</li> <li><b>REQ_HTTP20</b>: HTTP2 not accepted</li> <li><b>VCL_FAILURE</b>: VCL failure</li> <li><b>RAPID_RESET</b>: HTTP2 rapid reset</li>
</ul>
<dl> 
<dt><b>SessError - Client connection accept failed</b></dt> 
<dd>Accepting a client connection has failed. <p>The format is:</p> </dd>
</dl> 
<pre>%s %s %s %d %d %s
|  |  |  |  |  |
|  |  |  |  |  +- Detailed error message
|  |  |  |  +---- Error Number (errno) from accept(2)
|  |  |  +------- File descriptor number
|  |  +---------- Local TCP port / 0 for UDS
|  +------------- Local IPv4/6 address / 0.0.0.0 for UDS
+---------------- Socket name (from -a argument)
</pre>
<dl> 
<dt><b>SessOpen - Client connection opened</b></dt> 
<dd>The first record for a client connection, with the socket-endpoints of the connection. <p>The format is:</p> </dd>
</dl> 
<pre>%s %d %s %s %s %f %d
|  |  |  |  |  |  |
|  |  |  |  |  |  +- File descriptor number
|  |  |  |  |  +---- Session start time (unix epoch)
|  |  |  |  +------- Local TCP port / 0 for UDS
|  |  |  +---------- Local IPv4/6 address / 0.0.0.0 for UDS
|  |  +------------- Socket name (from -a argument)
|  +---------------- Remote TCP port / 0 for UDS
+------------------- Remote IPv4/6 address / 0.0.0.0 for UDS
</pre>
<dl> 
<dt><b>Storage - Where object is stored</b></dt> 
<dd>Type and name of the storage backend the object is stored in. <p>The format is:</p> </dd>
</dl> 
<pre>%s %s
|  |
|  +- Name of storage backend
+---- Type (&quot;malloc&quot;, &quot;file&quot;, &quot;persistent&quot; etc.)
</pre>
<dl> 
<dt><b>TTL - TTL set on object</b></dt> 
<dd>A TTL record is emitted whenever the ttl, grace or keep values for an object is set as well as whether the object is cacheable or not. <p>The format is:</p> </dd>
</dl> 
<pre>%s %d %d %d %d [ %d %d %u %u ] %s
|  |  |  |  |    |  |  |  |    |
|  |  |  |  |    |  |  |  |    +- &quot;cacheable&quot; or &quot;uncacheable&quot;
|  |  |  |  |    |  |  |  +------ Max-Age from Cache-Control header
|  |  |  |  |    |  |  +--------- Expires header
|  |  |  |  |    |  +------------ Date header
|  |  |  |  |    +--------------- Age (incl Age: header value)
|  |  |  |  +-------------------- Reference time for TTL
|  |  |  +----------------------- Keep
|  |  +-------------------------- Grace
|  +----------------------------- TTL
+-------------------------------- &quot;RFC&quot;, &quot;VCL&quot; or &quot;HFP&quot;
</pre>
<p>The four optional fields are only present in &quot;RFC&quot; headers.</p>
<p>Examples:</p> 
<pre>RFC 60 10 -1 1312966109 1312966109 1312966109 0 60 cacheable
VCL 120 10 0 1312966111 uncacheable
HFP 2 0 0 1312966113 uncacheable
</pre>
<dl> 
<dt><b>Timestamp - Timing information</b></dt> 
<dd>Contains timing information for the Varnish worker threads. <p>Time stamps are issued by Varnish on certain events, and show the absolute time of the event, the time spent since the start of the work unit, and the time spent since the last timestamp was logged. See the TIMESTAMPS section below for information about the individual time stamps.</p> <p>The format is:</p> </dd>
</dl> 
<pre>%s: %f %f %f
|   |  |  |
|   |  |  +- Time since last timestamp
|   |  +---- Time since start of work unit
|   +------- Absolute time of event
+----------- Event label
</pre>
<dl> 
<dt><b>VCL_Error - VCL execution error message</b></dt> 
<dd>Logs error messages generated during VCL execution.</dd> 
<dt><b>VCL_Log - Log statement from VCL</b></dt> 
<dd>User generated log messages insert from VCL through std.log()</dd> 
<dt><b>VCL_acl - VCL ACL check results</b></dt> 
<dd>ACLs with the <i>+log</i> flag emits this record with the result. <p>The format is:</p> </dd>
</dl> 
<pre>%s [%s [%s [fixed: %s]]]
|   |   |          |
|   |   |          +- Fix info (see below)
|   |   +------------ Matching entry (only for MATCH)
|   +---------------- Name of the ACL for MATCH or NO_MATCH
+-------------------- MATCH, NO_MATCH or NO_FAM
</pre>

<ul> <li>Fix info: either contains network/mask for non-canonical entries (see acl +pedantic flag) or <b>folded</b> for entries which were the result of a fold operation (see acl +fold flag).</li> <li><b>MATCH</b> denotes an ACL match</li> <li><b>NO_MATCH</b> denotes that a checked ACL has not matched</li> <li><b>NO_FAM</b> denotes a missing address family and should not occur.</li>
</ul>
<dl> 
<dt><b>VCL_call - VCL method called</b></dt> 
<dd>Logs the VCL method name when a VCL method is called.</dd> 
<dt><b>VCL_return - VCL method return value</b></dt> 
<dd>Logs the VCL method terminating statement.</dd> 
<dt><b>VCL_trace - VCL trace data</b></dt> 
<dd>Logs VCL execution trace data. <p>The format is:</p> </dd>
</dl> 
<pre>%s %u %u.%u.%u
|  |  |  |  |
|  |  |  |  +- VCL program line position
|  |  |  +---- VCL program line number
|  |  +------- VCL program source index
|  +---------- VCL trace point index
+------------- VCL configname
</pre>
<p>NB: This log record is masked by default.</p>
<dl> 
<dt><b>VCL_use - VCL in use</b></dt> 
<dd>Records the name of the VCL being used. <p>The format is:</p> </dd>
</dl> 
<pre>%s [ %s %s ]
|    |  |
|    |  +- Name of label used to find it
|    +---- &quot;via&quot;
+--------- Name of VCL put in use
</pre>
<dl> 
<dt><b>VSL - VSL API warnings and error message</b></dt> 
<dd>Warnings and error messages generated by the VSL API while reading the shared memory log.</dd> 
<dt><b>VdpAcct - Deliver filter accounting</b></dt> 
<dd>Contains name of VDP and statistics. <p>The format is:</p> </dd>
</dl> 
<pre>%s %d %d
|  |  |
|  |  +- Total bytes produced
|  +---- Number of calls made
+------- Name of filter
</pre>
<p>NB: This log record is masked by default.</p>
<dl> 
<dt><b>VfpAcct - Fetch filter accounting</b></dt> 
<dd>Contains name of VFP and statistics. <p>The format is:</p> </dd>
</dl> 
<pre>%s %d %d
|  |  |
|  |  +- Total bytes produced
|  +---- Number of calls made
+------- Name of filter
</pre>
<p>NB: This log record is masked by default.</p>
<dl> 
<dt><b>Witness - Lock order witness records</b></dt> 
<dd>Diagnostic recording of locking order.</dd> 
<dt><b>WorkThread - Logs thread start/stop events</b></dt> 
<dd>Logs worker thread creation and termination events. <p>The format is:</p> </dd>
</dl> 
<pre>%p %s
|  |
|  +- [start|end]
+---- Worker struct pointer
</pre>
<p>NB: This log record is masked by default.</p><h2>TIMESTAMPS</h2>
<p>Timestamps are inserted in the log on completing certain events during the worker thread's task handling. The timestamps has a label showing which event was completed. The reported fields show the absolute time of the event, the time spent since the start of the task and the time spent since the last timestamp was logged.</p>
<p>The timestamps logged automatically by Varnish are inserted after completing events that are expected to have delays (e.g. network IO or spending time on a waitinglist). Timestamps can also be inserted from VCL using the std.timestamp() function. If one is doing time consuming tasks in the VCL configuration, it's a good idea to log a timestamp after completing that task. This keeps the timing information in subsequent timestamps from including the time spent on the VCL event.</p> <h3>Request handling timestamps</h3> <dl> 
<dt><b>Start</b></dt> 
<dd>The start of request processing (first byte received or restart).</dd> 
<dt><b>Req</b></dt> 
<dd>Complete client request received.</dd> 
<dt><b>ReqBody</b></dt> 
<dd>Client request body processed (discarded, cached or passed to the backend).</dd> 
<dt><b>Waitinglist</b></dt> 
<dd>Came off waitinglist.</dd> 
<dt><b>Fetch</b></dt> 
<dd>Fetch processing finished (completely fetched or ready for streaming).</dd> 
<dt><b>Process</b></dt> 
<dd>Processing finished, ready to deliver the client response.</dd> 
<dt><b>Resp</b></dt> 
<dd>Delivery of response to the client finished.</dd> 
<dt><b>Restart</b></dt> 
<dd>Client request is being restarted.</dd> 
<dt><b>Reset</b></dt> 
<dd>The client closed its connection, reset its stream or caused a stream error that forced Varnish to reset the stream. Request processing is interrupted and considered failed, with a 408 &quot;Request Timeout&quot; status code.</dd>
</dl><h3>Pipe handling timestamps</h3>
<p>The following timestamps are client timestamps specific to pipe transactions:</p> <dl> 
<dt><b>Pipe</b></dt> 
<dd>Opened a pipe to the backend and forwarded the request.</dd> 
<dt><b>PipeSess</b></dt> 
<dd>The pipe session has finished.</dd>
</dl><p>The following timestamps change meaning in a pipe transaction:</p> <dl> 
<dt><b>Process</b></dt> 
<dd>Processing finished, ready to begin the pipe delivery.</dd>
</dl><h3>Backend fetch timestamps</h3> <dl> 
<dt><b>Start</b></dt> 
<dd>Start of the backend fetch processing.</dd> 
<dt><b>Fetch</b></dt> 
<dd>Came off vcl_backend_fetch ready to send the backend request.</dd> 
<dt><b>Connected</b></dt> 
<dd>Successfully established a backend connection, or selected a recycled connection from the pool.</dd> 
<dt><b>Bereq</b></dt> 
<dd>Backend request sent.</dd> 
<dt><b>Beresp</b></dt> 
<dd>Backend response headers received.</dd> 
<dt><b>Process</b></dt> 
<dd>Processing finished, ready to fetch the response body.</dd> 
<dt><b>BerespBody</b></dt> 
<dd>Backend response body received.</dd> 
<dt><b>Retry</b></dt> 
<dd>Backend request is being retried.</dd> 
<dt><b>Error</b></dt> 
<dd>Backend request failed to vcl_backend_error.</dd>
</dl><h2>NOTICE MESSAGES</h2>
<p>Notice messages contain informational messages about the handling of a request. These can be exceptional circumstances encountered that causes deviation from the normal handling. The messages are prefixed with <b>vsl:</b> for core Varnish generated messages, and VMOD authors are encouraged to use <b>vmod_&lt;name&gt;:</b> for their own notice messages. This matches the name of the manual page where detailed descriptions of notice messages are expected.</p>
<p>The core messages are described below.</p> <h3>Conditional fetch wait for streaming object</h3>
<p>The backend answered 304 Not Modified on a conditional fetch using an object that has not yet been fully fetched as the stale template object. This can only happen when the TTL of the object is less than the time it takes to fetch it. The fetch is halted until the stale object is fully fetched, upon which the new object is created as normal. While waiting, any grace time on the stale object will be in effect.</p> <h3>High number of variants</h3>
<p>Objects are primarily looked up from an index using the hash key computed from the <b>hash_data()</b> VCL function. When variants are involved, that is to say when a backend response was stored with a <b>Vary</b> header, a secondary lookup is performed but it is not indexed. As the number of variants for a given key increases, this can slow cache lookups down, and since this happens under a lock, this can greatly increase lock contention, even more so for frequently requested objects. Variants should therefore be used sparingly on cacheable responses, but since they can originate from either VCL or origin servers, this notice should help identify problematic resources.</p> <h2>HISTORY</h2>
<p>This document was initially written by Poul-Henning Kamp, and later updated by Martin Blix Grydeland.</p> <h2>SEE ALSO</h2> <ul> <li><i><a href="/docs/linux/man/1-varnishhist/">varnishhist</a>(1)</i></li> <li><i><a href="/docs/linux/man/1-varnishlog/">varnishlog</a>(1)</i></li> <li><i><a href="/docs/linux/man/1-varnishncsa/">varnishncsa</a>(1)</i></li> <li><i><a href="/docs/linux/man/1-varnishtop/">varnishtop</a>(1)</i></li>
</ul><h2>COPYRIGHT</h2>
<p>This document is licensed under the same licence as Varnish itself. See LICENCE for details.</p> <ul> <li>Copyright (c) 2006 Verdens Gang AS</li> <li>Copyright (c) 2006-2015 Varnish Software AS</li>
</ul>
