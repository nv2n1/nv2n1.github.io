---
title: "Perlbal::Manual::Internals(3)"
name: "perlbal-manual-internals"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perlbal-manual-internals/"
description: "Perlbal::Manual::Internals – Perlbal's architecture at a glance"
---

<p>Perlbal::Manual::Internals – Perlbal's architecture at a glance</p> <h3>VERSION</h3>
<p>Perlbal 1.78.</p> <h3>DESCRIPTION</h3>
<p>Connections come in from wherever and get to the TCPListener. It uses Service objects to determine what kind of Client* to spawn. The Client classes then handle crafting the response for the user.</p>

<pre>                            {{ INTERNET }}
                                  |
                                  v
              [Service]&lt;===&gt;[TCPListener]
                          ___/    |    \___
                         v        v        v
             [ClientManage]  [ClientHTTP] [ClientProxy]
                                                ^
                                                |
                                                v
                                          [BackendHTTP]
</pre>
<p>Perlbal decides what backend to send a request to randomly (only presently supported method). If that service has idle backend connections available, configured by &quot;backend_persist&quot; and &quot;connect_ahead&quot;, it will reuse those connections and greatly reduce latency. See more detail in Perlbal::Manual::LoadBalancer.</p>
<p>Perlbal also specializes in &quot;spoonfeeding&quot; data to slow clients. This allows backends to continue serving requests while Perlbal transfers responses back as fast as the client can read.</p> <h3>Classes</h3>
<p>The following is a brief introduction/overview to the main Perlbal's classes:</p>
<p><i>Perlbal::Socket</i></p>
<p>Descends from Danga::Socket.</p>
<p>Adds on to the base class to provide some functionality specifically useful for creating HTTP sockets.</p>
<p>Fields</p>
<dl> 
<dt>headers_string</dt> 
<dd>Headers as they're being read.</dd> 
<dt>req_headers</dt> 
<dd>The final Perlbal::HTTPHeaders object inbound.</dd> 
<dt>res_headers</dt> 
<dd>Response headers outbound (Perlbal::HTTPHeaders object).</dd> 
<dt>create_time</dt> 
<dd>Creation time.</dd> 
<dt>alive_time</dt> 
<dd>Last time noted alive.</dd> 
<dt>state</dt> 
<dd>General purpose state; used by descendants.</dd> 
<dt>do_die</dt> 
<dd>If on, die and do no further requests.</dd> 
<dt>read_buf</dt> 
<dd>Arrayref of scalarref read from client.</dd> 
<dt>read_ahead</dt> 
<dd>Bytes sitting in read_buf.</dd> 
<dt>read_size</dt> 
<dd>Total bytes read from client, ever.</dd> 
<dt>ditch_leading_rn</dt> 
<dd>If true, the next header parsing will ignore a leading \r\n.</dd> 
<dt>observed_ip_string</dt> 
<dd>If defined, contains the observed IP string of the peer we're serving. This is intended for holding the value of the X-Forwarded-For and using it to govern ACLs.</dd>
</dl>
<p><i>Perlbal::TCPListener</i></p>
<p>Descends from Perlbal::Socket.</p>
<p>Very lightweight and fast connection accept class. Takes incoming connections as fast as possible and passes them off, instantiating one of the various Client* classes to handle it.</p>
<p>Fields</p>
<dl> 
<dt>service</dt> 
<dd>Perlbal::Service.</dd> 
<dt>hostport</dt> 
<dd>Scalar IP port of where this service is listening for new connections.</dd> 
<dt>sslopts</dt> 
<dd>The SSL Options.  <pre>    use Data::Dumper;
    warn Dumper( $tcp_listener-&gt;{'sslopts'} );
    </pre> <p>The above lines would print something like the following:</p>  <pre>    $VAR1 = {
              'ssl' =&gt; {
                         'SSL_cipher_list' =&gt; '...',
                         'SSL_cert_file' =&gt; '...',
                         'SSL_key_file' =&gt; ',,,',
                         'SSL_ca_path' =&gt; '...',
                         'SSL_verify_mode' =&gt; '...'
                       }
            };
    </pre> </dd> 
<dt>v6</dt> 
<dd>Boolean value stating whether the installation of Perlbal supports IPv6 (which basically boils down to Danga::Socket v1.6.1 and IO::Socket::INET6 being available).</dd>
</dl>
<p><i>Perlbal::BackendHTTP</i></p>
<p>Descends from Perlbal::Socket.</p>
<p>This class handles connections to the backend web nodes for getting data back to the user. This class is used by other classes such as Perlbal::ClientProxy to send a request to an internal node.</p>
<p>Fields</p>
<dl> 
<dt>client</dt> 
<dd>Perlbal::ClientProxy connection, or undef.</dd> 
<dt>service</dt> 
<dd>Perlbal::Service.</dd> 
<dt>pool</dt> 
<dd>Perlbal::Pool; whatever pool we spawned from.</dd> 
<dt>ip</dt> 
<dd>IP scalar.</dd> 
<dt>port</dt> 
<dd>Port scalar.</dd> 
<dt>ipport</dt> 
<dd>&quot;$ip:$port&quot;.</dd> 
<dt>reportto</dt> 
<dd>Object; must implement reporter interface.</dd> 
<dt>has_attention</dt> 
<dd>Has been accepted by a webserver and we know for sure we're not just talking to the TCP stack.</dd> 
<dt>waiting_options</dt> 
<dd>If true, we're waiting for an OPTIONS * response to determine when we have attention.</dd> 
<dt>disconnect_at</dt> 
<dd>Time this connection will be disconnected, if it's kept-alive and backend told us; otherwise &quot;undef&quot; for unknown.</dd> 
<dt>content_length</dt> 
<dd>Length of document being transferred. Only applies when the backend server sends a content-length header.</dd> 
<dt>content_length_remain</dt> 
<dd>Bytes remaining to be read. Only applies when the backend server sends a content-length header.</dd> 
<dt>use_count</dt> 
<dd>Number of requests this backend's been used for.</dd> 
<dt>generation</dt> 
<dd>Int; counts what generation we were spawned in.</dd> 
<dt>buffered_upload_mode</dt> 
<dd>Boolean. If on, we're doing a buffered upload transmit.</dd> 
<dt>scratch</dt> 
<dd>Extra storage; plugins can use it if they want.</dd>
</dl>
<p><i>Perlbal::HTTPHeaders</i></p>
<p>Header management. Parses headers (request and response) and stores data for further user. Also manages validation of the request line so that it conforms to HTTP specifications.</p>
<p>Fields</p>
<dl> 
<dt>headers</dt> 
<dd>href; lowercase header -&gt; comma-sep list of values.</dd> 
<dt>origcase</dt> 
<dd>Href; lowercase header -&gt; provided case.</dd> 
<dt>hdorder</dt> 
<dd>Aref; order headers were received (canonical order).</dd> 
<dt>method</dt> 
<dd>Scalar; request method (if GET request).</dd> 
<dt>uri</dt> 
<dd>Scalar; request URI (if GET request).</dd> 
<dt>type</dt> 
<dd>&quot;res&quot; or &quot;req&quot;.</dd> 
<dt>code</dt> 
<dd>HTTP response status code.</dd> 
<dt>codetext</dt> 
<dd>Status text that for response code.</dd> 
<dt>ver</dt> 
<dd>Version (string) &quot;1.1&quot;.</dd> 
<dt>vernum</dt> 
<dd>Version (number: major*1000+minor): &quot;1.1&quot; =&gt; 1001.</dd> 
<dt>responseLine</dt> 
<dd>First line of HTTP response (if response).</dd> 
<dt>requestLine</dt> 
<dd>First line of HTTP request (if request).</dd>
</dl>
<p><i>Perlbal::ClientHTTPBase</i></p>
<p>Descends from Perlbal::Socket.</p>
<p>Provides base functionality to Perlbal::ClientHTTP and Perlbal::ClientProxy. Notably, the ability to efficiently send files to the remote user. Also handles most of the state logic for statistics and such. Is also used for services of type &quot;selector&quot;. Perlbal::ClientHTTPBase then reads in the request headers, and asks the service to re-bless the client instance to a more specific type, for either a Perlbal::ClientProxy or Perlbal::ClientHTTP (depending on selector's mapping).</p>
<p>Fields</p>
<dl> 
<dt>service</dt> 
<dd>Perlbal::Service object.</dd> 
<dt>replacement_uri</dt> 
<dd>URI to send instead of the one requested; this is used to instruct &quot;_serve_request&quot; to send an index file instead of trying to serve a directory and failing.</dd> 
<dt>scratch</dt> 
<dd>Extra storage; plugins can use it if they want.</dd> 
<dt>reproxy_file</dt> 
<dd>Filename the backend told us to start opening.</dd> 
<dt>reproxy_file_size</dt> 
<dd>Size of file, once we stat() it.</dd> 
<dt>reproxy_fh</dt> 
<dd>If needed, IO::Handle of fd.</dd> 
<dt>reproxy_file_offset</dt> 
<dd>How much we've sent from the file.</dd> 
<dt>post_sendfile_cb</dt> 
<dd>Subref to run after we're done sendfile'ing the current file.</dd> 
<dt>requests</dt> 
<dd>Number of requests this object has performed for the user.</dd> 
<dt>selector_svc</dt> 
<dd>The original service from which we came.</dd> 
<dt>is_ssl</dt> 
<dd>Whether the socket was SSL attached (restricted operations).</dd>
</dl>
<p><i>Perlbal::ClientHTTP</i></p>
<p>Descends from Perlbal::ClientHTTPBase.</p>
<p>Very simple and lightweight class. Handles sending files to the user without much overhead. Most of the functionality is contained in the parent class, and this class doesn't implement much new stuff.</p>
<p>Fields</p>
<dl> 
<dt>put_in_progress</dt> 
<dd>1 when we're currently waiting for an async job to return.</dd> 
<dt>put_fh</dt> 
<dd>File handle to use for writing data.</dd> 
<dt>put_fh_filename</dt> 
<dd>Filename of put_fh.</dd> 
<dt>put_pos</dt> 
<dd>File offset to write next data at.</dd> 
<dt>content_length</dt> 
<dd>Length of document being transferred.</dd> 
<dt>content_length_remain</dt> 
<dd>Bytes remaining to be read.</dd> 
<dt>chunked_upload_state</dt> 
<dd>Boolean/obj: if processing a chunked upload, Perlbal::ChunkedUploadState object, else undef.</dd>
</dl>
<p><i>Perlbal::ClientProxy</i></p>
<p>Descends from Perlbal::ClientHTTPBase.</p>
<p>Takes an incoming connection from a user and connects to a backend node (&quot;Perlbal::BackendHTTP&quot;) and relays the request. The backend can then either tell the proxy to reproxy and load a file from disk, or return a file directly, or just return a status message.</p>
<p>Fields</p>
<dl> 
<dt>backend</dt> 
<dd>Perlbal::BackendHTTP object (or &quot;undef&quot; if disconnected).</dd> 
<dt>backend_requested</dt> 
<dd>True if we've requested a backend for this request.</dd> 
<dt>reconnect_count</dt> 
<dd>Number of times we've tried to reconnect to backend.</dd> 
<dt>high_priority</dt> 
<dd>Boolean; 1 if we are or were in the high priority queue.</dd> 
<dt>low_priority</dt> 
<dd>Boolean; 1 if we are or were in the low priority queue.</dd> 
<dt>reproxy_uris</dt> 
<dd>Arrayref; URIs to reproxy to, in order.</dd> 
<dt>reproxy_expected_size</dt> 
<dd>Int: size of response we expect to get back for reproxy.</dd> 
<dt>currently_reproxying</dt> 
<dd>Arrayref; the host info and URI we're reproxying right now.</dd> 
<dt>content_length_remain</dt> 
<dd>Int: amount of data we're still waiting for.</dd> 
<dt>responded</dt> 
<dd>Bool: whether we've already sent a response to the user or not.</dd> 
<dt>last_request_time</dt> 
<dd>Int: time that we last received a request.</dd> 
<dt>primary_res_hdrs</dt> 
<dd>If defined, we are doing a transparent reproxy-URI and the headers we get back aren't necessarily the ones we want. Instead, get most headers from the provided &quot;res&quot; headers object here.</dd> 
<dt>is_buffering</dt> 
<dd>Bool; if we're buffering some/all of a request to memory/disk.</dd> 
<dt>is_writing</dt> 
<dd>Bool; if on, we currently have an &quot;aio_write&quot; out.</dd> 
<dt>start_time</dt> 
<dd>Hi-res time when we started getting data to upload.</dd> 
<dt>bufh</dt> 
<dd>Buffered upload filehandle object.</dd> 
<dt>bufilename</dt> 
<dd>String; buffered upload filename.</dd> 
<dt>bureason</dt> 
<dd>String; if defined, the reason we're buffering to disk.</dd> 
<dt>buoutpos</dt> 
<dd>Int; buffered output position.</dd> 
<dt>backend_stalled</dt> 
<dd>Boolean: if backend has shut off its reads because we're too slow.</dd> 
<dt>unread_data_waiting</dt> 
<dd>Boolean: if we shut off reads while we know data is yet to be read from client.</dd> 
<dt>chunked_upload_state</dt> 
<dd>Bool/obj: if processing a chunked upload, Perlbal::ChunkedUploadState object, else undef.</dd> 
<dt>request_body_length</dt> 
<dd>Integer: request's body length, either as-declared, or calculated after chunked upload is complete.</dd> 
<dt>last_upload_packet</dt> 
<dd>Unixtime we last sent a UDP upload packet. For perlbal sending out UDP packets related to upload status (for xmlhttprequest upload bar).</dd> 
<dt>upload_session</dt> 
<dd>Client's self-generated upload session. For perlbal sending out UDP packets related to upload status (for xmlhttprequest upload bar).</dd> 
<dt>retry_count</dt> 
<dd>Number of times we've retried this request so far after getting 500 errors.</dd>
</dl>
<p><i>Perlbal::ClientManage</i></p>
<p>Descends from Perlbal::Socket.</p>
<p>Simple interface that provides a way for users to use the management interface of Perlbal. You can connect to the management port (as defined in the config file) with a web browser or regular telnet (see Perlbal::Manual::Management for more information on this).</p>
<p>Fields</p>
<dl> 
<dt>service</dt> 
<dd>Perlbal::Service.</dd> 
<dt>buf</dt> 
<dd>Read buffer.</dd> 
<dt>is_http</dt> 
<dd>Boolean stating whether the request is HTTP.</dd> 
<dt>ctx</dt> 
<dd>Perlbal::CommandContext.</dd>
</dl>
<p><i>Perlbal::Service</i></p>
<p>A service is a particular item that Perlbal is doing. Services can have a role which defines how they behave. Each service can also have a bunch of parameters set to further adjust its behavior. By itself, the Service class handles maintaining pools of backend connections and managing statistics about itself.</p>
<p>Fields</p>
<dl> 
<dt>name</dt> 
<dd>Name of the service.</dd> 
<dt>role</dt> 
<dd>Role type (&quot;web_server&quot;, &quot;reverse_proxy&quot;, etc).</dd> 
<dt>enabled</dt> 
<dd>Boolean; whether we're enabled or not (enabled = listening).</dd> 
<dt>pool</dt> 
<dd>Perlbal::Pool that we're using to allocate nodes if we're in proxy mode.</dd> 
<dt>listener</dt> 
<dd>Perlbal::TCPListener object, when enabled.</dd> 
<dt>reproxy_cache</dt> 
<dd>Perlbal::Cache object, when enabled.</dd>
</dl>
<p>End-user tunables</p>
<dl> 
<dt>listen</dt> 
<dd>&quot;IP:port&quot; of where we're listening for new connections.</dd> 
<dt>docroot</dt> 
<dd>Document root for &quot;web_server&quot; role.</dd> 
<dt>dirindexing</dt> 
<dd>Boolean; directory indexing (for &quot;web_server&quot; role). Not async.</dd> 
<dt>index_files</dt> 
<dd>Arrayref of filenames to try for index files.</dd> 
<dt>enable_concatenate_get</dt> 
<dd>Boolean; if user can request concatenated files.</dd> 
<dt>enable_put</dt> 
<dd>Boolean; whether PUT is supported.</dd> 
<dt>max_put_size</dt> 
<dd>Max size in bytes of a put file.</dd> 
<dt>max_chunked_request_size</dt> 
<dd>Max size in bytes of a chunked request (to be written to disk first).</dd> 
<dt>min_put_directory</dt> 
<dd>Number of directories required to exist at beginning of URIs in put.</dd> 
<dt>enable_delete</dt> 
<dd>Boolean; whether DELETE is supported.</dd> 
<dt>high_priority_cookie</dt> 
<dd>Cookie name to check if the client's requests should be considered high priority. <p>See also &quot;high_priority_cookie_contents&quot;.</p> </dd> 
<dt>high_priority_cookie_contents</dt> 
<dd>Aforementioned cookie value must contain this substring.</dd> 
<dt>backend_persist_cache</dt> 
<dd>Max number of persistent backends to hold onto while no clients.</dd> 
<dt>persist_client</dt> 
<dd>Boolean; persistent connections for clients.</dd> 
<dt>persist_backend</dt> 
<dd>Boolean; persistent connections for backends.</dd> 
<dt>verify_backend</dt> 
<dd>Boolean; get attention of backend before giving it clients (using OPTIONS).</dd> 
<dt>verify_backend_path</dt> 
<dd>Path to check with the OPTIONS request (default is &quot;*&quot;).</dd> 
<dt>max_backend_uses</dt> 
<dd>Max requests to send per kept-alive backend (default 0 = unlimited).</dd> 
<dt>connect_ahead</dt> 
<dd>Number of spare backends to connect to in advance all the time.</dd> 
<dt>buffer_size</dt> 
<dd>How much data a Perlbal::ClientProxy object should buffer from a backend.</dd> 
<dt>buffer_size_reproxy_url</dt> 
<dd>Same as above but for backends that are reproxying for us.</dd> 
<dt>queue_relief_size</dt> 
<dd>Number of outstanding standard priority connections to activate pressure relief at.</dd> 
<dt>queue_relief_chance</dt> 
<dd>Int, 0-100; % chance to take a standard priority request when we're in pressure relief mode.</dd> 
<dt>trusted_upstream_proxies</dt> 
<dd>Array of Net::Netmask objects containing netmasks for trusted upstreams.</dd> 
<dt>always_trusted</dt> 
<dd>Boolean; if true, always trust upstreams.</dd> 
<dt>blind_proxy</dt> 
<dd>Boolean; if true, do not modify &quot;X-Forwarded-For&quot;, &quot;X-Host&quot;, or &quot;X-Forwarded-Host&quot; headers.</dd> 
<dt>enable_reproxy</dt> 
<dd>Boolean; if true, advertise that server will reproxy files and/or URLs.</dd> 
<dt>reproxy_cache_maxsize</dt> 
<dd>Maximum number of reproxy results to be cached. (0 is disabled and default).</dd> 
<dt>client_sndbuf_size</dt> 
<dd>Bytes for &quot;SO_SNDBUF&quot;.</dd> 
<dt>server_process</dt> 
<dd>Path to server process (executable).</dd> 
<dt>persist_client_idle_timeout</dt> 
<dd>Keep-alive timeout in seconds for clients (default is 30).</dd> 
<dt>idle_timeout</dt> 
<dd>Idle timeout outside of keep-alive time (default is 30).</dd>
</dl>
<p>Internal state</p>
<dl> 
<dt>waiting_clients</dt> 
<dd>Arrayref of clients waiting for backendhttp connections.</dd> 
<dt>waiting_clients_highpri</dt> 
<dd>Arrayref of high-priority clients waiting for backendhttp connections.</dd> 
<dt>waiting_clients_lowpri</dt> 
<dd>Arrayref of low-priority clients waiting for backendhttp connections.</dd> 
<dt>waiting_client_count</dt> 
<dd>Number of clients waiting for backends.</dd> 
<dt>waiting_client_map</dt> 
<dd>Map of clientproxy fd -&gt; 1 (if they're waiting for a connection).</dd> 
<dt>pending_connects</dt> 
<dd>Hashref of &quot;ip:port&quot; -&gt; $time (only one pending connect to backend at a time).</dd> 
<dt>pending_connect_count</dt> 
<dd>Number of outstanding backend connects.</dd> 
<dt>bored_backends</dt> 
<dd>Arrayref of backends we've already connected to, but haven't got clients.</dd> 
<dt>hooks</dt> 
<dd>Hashref: hookname =&gt; [ [ plugin, ref ], [ plugin, ref ], ... ].</dd> 
<dt>plugins</dt> 
<dd>Hashref: name =&gt; 1.</dd> 
<dt>plugin_order</dt> 
<dd>Arrayref: name, name, name...</dd> 
<dt>plugin_setters</dt> 
<dd>Hashref: { plugin_name =&gt; { key_name =&gt; coderef } }.</dd> 
<dt>extra_config</dt> 
<dd>Hashref with extra config options; name =&gt; values.</dd> 
<dt>spawn_lock</dt> 
<dd>Boolean; if true, we're currently in &quot;spawn_backends&quot;.</dd> 
<dt>extra_headers</dt> 
<dd>{ insert =&gt; [ [ header, value ], ... ], remove =&gt; [ header, header, ... ], set =&gt; [ [ header, value ], ... ] }. <p>Used in header management interface.</p> </dd> 
<dt>generation</dt> 
<dd>Int; generation count so we can slough off backends from old pools.</dd> 
<dt>backend_no_spawn</dt> 
<dd>{ &quot;ip:port&quot; =&gt; 1 }. <p>If on, &quot;spawn_backends&quot; will ignore this &quot;ip:port&quot; combo.</p> </dd> 
<dt>buffer_backend_connect</dt> 
<dd>0 if off; otherwise, number of bytes to buffer before we ask for a backend.</dd> 
<dt>selector</dt> 
<dd>CODE ref, or undef, for role &quot;selector&quot; services.</dd> 
<dt>default_service</dt> 
<dd>Name of a service a selector should default to.</dd> 
<dt>buffer_uploads</dt> 
<dd>Boolean; enable/disable the buffered uploads to disk system.</dd> 
<dt>buffer_uploads_path</dt> 
<dd>Path to store buffered upload files.</dd> 
<dt>buffer_upload_threshold_time</dt> 
<dd>Int; buffer uploads estimated to take longer than this.</dd> 
<dt>buffer_upload_threshold_size</dt> 
<dd>Int; buffer uploads greater than this size (in bytes).</dd> 
<dt>buffer_upload_threshold_rate</dt> 
<dd>Int; buffer uploads uploading at less than this rate (in bytes/sec).</dd> 
<dt>upload_status_listeners</dt> 
<dd>Comma separated list of &quot;ip:port&quot; of UDP upload status receivers.</dd> 
<dt>upload_status_listeners_sockaddr</dt> 
<dd>Arrayref of sockaddrs (packed ip/port).</dd> 
<dt>enable_ssl</dt> 
<dd>Boolean; whether this service speaks SSL to the client.</dd> 
<dt>ssl_key_file</dt> 
<dd>File path to key pem file.</dd> 
<dt>ssl_cert_file</dt> 
<dd>File to path to cert pem file.</dd> 
<dt>ssl_cipher_list</dt> 
<dd>OpenSSL cipher list string.</dd> 
<dt>ssl_ca_path</dt> 
<dd>Path to certificates directory.</dd> 
<dt>ssl_verify_mode</dt> 
<dd>Int; verification mode, see IO::Socket::SSL.</dd> 
<dt>enable_error_retries</dt> 
<dd>Boolean; whether we should retry requests after errors.</dd> 
<dt>error_retry_schedule</dt> 
<dd>Comma-separated seconds (full or partial) to delay between retries.</dd> 
<dt>latency</dt> 
<dd>Milliseconds of latency to add to request.</dd> 
<dt>server_tokens</dt> 
<dd>Boolean; whether to provide a &quot;Server&quot; header.</dd> 
<dt>_stat_requests</dt> 
<dd>Total requests to this service.</dd> 
<dt>_stat_cache_hits</dt> 
<dd>Total requests to this service that were served via the reproxy-url cache.</dd>
</dl>
