---
title: "NBD(3)"
name: "nbd"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd/"
description: "NBD – OCaml bindings for libnbd."
---

<p>NBD – OCaml bindings for libnbd.</p> <h2>Module</h2>
<p>Module NBD</p> <h2>Documentation</h2>
<p>Module <b>NBD</b> <br/> : <b>sig end</b></p>

<p>OCaml bindings for libnbd.</p>
<p>For full documentation see libnbd-ocaml(3) and libnbd(3).</p>
<p>For examples written in OCaml see the libnbd source code <b>ocaml/examples</b> subdirectory.</p>

<p><i>exception Error</i> <b>of</b> <b>string * Unix.error option</b></p>

<p>Exception thrown when an API call fails.</p>
<p>The string is the error message, and the int is the <b>Unix.error</b> (if available).</p>

<p><i>exception Closed</i> <b>of</b> <b>string</b></p>

<p>Exception thrown if you call a closed handle.</p>

<p><i>type cookie</i> = <b>int64</b></p>

<p><i>type extent</i> = <b>int64 * int64</b></p>

<p>Length and flags of an extent in <b>NBD.block_status_64</b> callback.</p>

<p><i>module TLS :</i> <b>sig end</b></p>

<p><i>module SIZE :</i> <b>sig end</b></p>

<p><i>module CMD_FLAG :</i> <b>sig end</b></p>

<p><i>module HANDSHAKE_FLAG :</i> <b>sig end</b></p>

<p><i>module STRICT :</i> <b>sig end</b></p>

<p><i>module ALLOW_TRANSPORT :</i> <b>sig end</b></p>

<p><i>module SHUTDOWN :</i> <b>sig end</b></p>

<p><i>val aio_direction_read</i> : <b>int32</b></p>

<p><i>val aio_direction_write</i> : <b>int32</b></p>

<p><i>val aio_direction_both</i> : <b>int32</b></p>

<p><i>val read_data</i> : <b>int32</b></p>

<p><i>val read_hole</i> : <b>int32</b></p>

<p><i>val read_error</i> : <b>int32</b></p>

<p><i>val namespace_base</i> : <b>string</b></p>

<p><i>val context_base_allocation</i> : <b>string</b></p>

<p><i>val state_hole</i> : <b>int32</b></p>

<p><i>val state_zero</i> : <b>int32</b></p>

<p><i>val namespace_qemu</i> : <b>string</b></p>

<p><i>val context_qemu_dirty_bitmap</i> : <b>string</b></p>

<p><i>val state_dirty</i> : <b>int32</b></p>

<p><i>val context_qemu_allocation_depth</i> : <b>string</b></p>

<p><i>module Buffer :</i> <b>sig end</b></p>

<p>Persistent buffer used in AIO calls.</p>

<p><i>val errno_of_unix_error</i> : <b>Unix.error -&gt; int</b></p>
<p>Return the raw C errno corresponding to a <b>Unix.error</b> . This can be used in callbacks to update the <b>int ref</b> parameter.</p>

<p><i>type t</i></p>

<p>The libnbd handle, equivalent to the C type <b>struct nbd_handle *</b> .</p>

<p><i>val create</i> : <b>unit -&gt; t</b></p>
<p>Create a new libnbd handle.</p>

<p><i>val close</i> : <b>t -&gt; unit</b></p>
<p>Close a handle.</p>
<p>Handles can also be closed by the garbage collector when they become unreachable. This call is used only if you want to force the handle to close now and reclaim resources immediately.</p>

<p><i>val with_handle</i> : <b>(t -&gt; 'a) -&gt; 'a</b></p>
<p>Wrapper around <b>NBD.create</b> . It calls the function parameter with a newly created handle, and ensures that <b>NBD.close</b> is always called even if the function throws an exception.</p>
<p>Use this when it is essential that the handle is closed in order to free up external resources in a timely manner; for example if running the server as a subprocess and you want to ensure that the subprocess is always killed; or if you need to disconnect from the server before continuing with another operation.</p>

<p><i>val set_debug</i> : <b>t -&gt; bool -&gt; unit</b></p>

<p><b>NBD.set_debug t debug</b></p>
<p>set or clear the debug flag</p>
<p>Set or clear the debug flag. When debugging is enabled, debugging messages from the library are printed to stderr, unless a debugging callback has been defined too (see nbd_set_debug_callback(3)) in which case they are sent to that function. This flag defaults to false on newly created handles, except if &quot;LIBNBD_DEBUG=1&quot; is set in the environment in which case it defaults to true.</p>

<p><i>val get_debug</i> : <b>t -&gt; bool</b></p>

<p><b>NBD.get_debug t</b></p>
<p>return the state of the debug flag</p>
<p>Return the state of the debug flag on this handle.</p>

<p><i>val set_debug_callback</i> : <b>t -&gt; (string -&gt; string -&gt; int) -&gt; unit</b></p>

<p><b>NBD.set_debug_callback t debug</b></p>
<p>set the debug callback</p>
<p>Set the debug callback. This function is called when the library emits debug messages, when debugging is enabled on a handle. The callback parameters are &quot;user_data&quot; passed to this function, the name of the libnbd function emitting the debug message (&quot;context&quot;), and the message itself (&quot;msg&quot;). If no debug callback is set on a handle then messages are printed on &quot;stderr&quot;.</p>
<p>The callback should not call &quot;nbd_*&quot; APIs on the same handle since it can be called while holding the handle lock and will cause a deadlock.</p>

<p><i>val clear_debug_callback</i> : <b>t -&gt; unit</b></p>

<p><b>NBD.clear_debug_callback t</b></p>
<p>clear the debug callback</p>
<p>Remove the debug callback if one was previously associated with the handle (with nbd_set_debug_callback(3)). If no callback was associated this does nothing.</p>

<p><i>val stats_bytes_sent</i> : <b>t -&gt; int64</b></p>

<p><b>NBD.stats_bytes_sent t</b></p>
<p>statistics of bytes sent over connection so far</p>
<p>Return the number of bytes that the client has sent to the server.</p>
<p>This tracks the plaintext bytes utilized by the NBD protocol; it may differ from the number of bytes actually sent over the connection, particularly when TLS is in use.</p>

<p><i>val stats_chunks_sent</i> : <b>t -&gt; int64</b></p>

<p><b>NBD.stats_chunks_sent t</b></p>
<p>statistics of chunks sent over connection so far</p>
<p>Return the number of chunks that the client has sent to the server, where a chunk is a group of bytes delineated by a magic number that cannot be further subdivided without breaking the protocol.</p>
<p>This number does not necessarily relate to the number of API calls made, nor to the number of TCP packets sent over the connection.</p>

<p><i>val stats_bytes_received</i> : <b>t -&gt; int64</b></p>

<p><b>NBD.stats_bytes_received t</b></p>
<p>statistics of bytes received over connection so far</p>
<p>Return the number of bytes that the client has received from the server.</p>
<p>This tracks the plaintext bytes utilized by the NBD protocol; it may differ from the number of bytes actually received over the connection, particularly when TLS is in use.</p>

<p><i>val stats_chunks_received</i> : <b>t -&gt; int64</b></p>

<p><b>NBD.stats_chunks_received t</b></p>
<p>statistics of chunks received over connection so far</p>
<p>Return the number of chunks that the client has received from the server, where a chunk is a group of bytes delineated by a magic number that cannot be further subdivided without breaking the protocol.</p>
<p>This number does not necessarily relate to the number of API calls made, nor to the number of TCP packets received over the connection.</p>

<p><i>val set_handle_name</i> : <b>t -&gt; string -&gt; unit</b></p>

<p><b>NBD.set_handle_name t handle_name</b></p>
<p>set the handle name</p>
<p>Handles have a name which is unique within the current process. The handle name is used in debug output.</p>
<p>Handle names are normally generated automatically and have the form &quot;nbd1&quot;, &quot;nbd2&quot;, etc., but you can optionally use this call to give the handles a name which is meaningful for your application to make debugging output easier to understand.</p>

<p><i>val get_handle_name</i> : <b>t -&gt; string</b></p>

<p><b>NBD.get_handle_name t</b></p>
<p>get the handle name</p>
<p>Get the name of the handle. If it was previously set by calling nbd_set_handle_name(3) then this returns the name that was set. Otherwise it will return a generic name like &quot;nbd1&quot;, &quot;nbd2&quot;, etc.</p>

<p><i>val set_private_data</i> : <b>t -&gt; int -&gt; int</b></p>

<p><b>NBD.set_private_data t private_data</b></p>
<p>set the per-handle private data</p>
<p>Handles contain a private data field for applications to use for any purpose. This function sets the value of this field and returns the old value (or 0 if it was not previously set).</p>
<p>When calling libnbd from C, the type of this field is &quot;uintptr_t&quot; so it can be used to store an unsigned integer or a pointer.</p>
<p>In non-C bindings it can be used to store an unsigned integer.</p>
<p>Libnbd does not use or interpret the value at all (except to return it when you call nbd_get_private_data(3)). In particular, if the value is a pointer then it is not freed when the handle is closed.</p>

<p><i>val get_private_data</i> : <b>t -&gt; int</b></p>

<p><b>NBD.get_private_data t</b></p>
<p>get the per-handle private data</p>
<p>Return the value of the private data field set previously by a call to nbd_set_private_data(3) (or 0 if it was not previously set).</p>

<p><i>val get_handle_size</i> : <b>t -&gt; int</b></p>

<p><b>NBD.get_handle_size t</b></p>
<p>return an estimate of the memory allocated for the handle</p>
<p>Return an estimate of the number of bytes allocated for the handle. The main use for this is with compacting garbage collectors which can make a more informed decision about when to free the handle with this information.</p>

<p><i>val set_export_name</i> : <b>t -&gt; string -&gt; unit</b></p>

<p><b>NBD.set_export_name t export_name</b></p>
<p>set the export name</p>
<p>Some NBD servers can serve multiple disk images (&quot;exports&quot;). The export is picked by the client, by requesting an export name during the negotiation phase. The default export is the empty string &quot;&quot;.</p>
<p>Some NBD servers ignore this and serve the same content regardless. This is only relevant when connecting to servers using the newstyle protocol as the oldstyle protocol did not support export names.</p>
<p>The NBD protocol limits export names to 4096 bytes, but servers may not support the full length. The encoding of export names is always UTF-8.</p>
<p>When option mode is not in use, the export name must be set before beginning a connection. However, when nbd_set_opt_mode(3) has enabled option mode, it is possible to change the export name prior to nbd_opt_go(3). In particular, the use of nbd_opt_list(3) during negotiation can be used to determine a name the server is likely to accept, and nbd_opt_info(3) can be used to learn details about an export before connecting.</p>
<p>This call may be skipped if using nbd_connect_uri(3) to connect to a URI that includes an export name.</p>

<p><i>val get_export_name</i> : <b>t -&gt; string</b></p>

<p><b>NBD.get_export_name t</b></p>
<p>get the export name</p>
<p>Get the export name associated with the handle. This is the name that libnbd requests; see nbd_get_canonical_export_name(3) for determining if the server has a different canonical name for the given export (most common when requesting the default export name of an empty string &quot;&quot;)</p>

<p><i>val set_request_block_size</i> : <b>t -&gt; bool -&gt; unit</b></p>

<p><b>NBD.set_request_block_size t request</b></p>
<p>control whether NBD_OPT_GO requests block size</p>
<p>By default, when connecting to an export, libnbd requests that the server report any block size restrictions. The NBD protocol states that a server may supply block sizes regardless of whether the client requests them, and libnbd will report those block sizes (see nbd_get_block_size(3)); conversely, if a client does not request block sizes, the server may reject the connection instead of dealing with a client sending unaligned requests. This function makes it possible to test server behavior by emulating older clients.</p>
<p>Note that even when block size is requested, the server is not obligated to provide any. Furthermore, if block sizes are provided (whether or not the client requested them), libnbd enforces alignment to those sizes unless nbd_set_strict_mode(3) is used to bypass client-side safety checks.</p>

<p><i>val get_request_block_size</i> : <b>t -&gt; bool</b></p>

<p><b>NBD.get_request_block_size t</b></p>
<p>see if NBD_OPT_GO requests block size</p>
<p>Return the state of the block size request flag on this handle.</p>

<p><i>val set_full_info</i> : <b>t -&gt; bool -&gt; unit</b></p>

<p><b>NBD.set_full_info t request</b></p>
<p>control whether NBD_OPT_GO requests extra details</p>
<p>By default, when connecting to an export, libnbd only requests the details it needs to service data operations. The NBD protocol says that a server can supply optional information, such as a canonical name of the export (see nbd_get_canonical_export_name(3)) or a description of the export (see nbd_get_export_description(3)), but that a hint from the client makes it more likely for this extra information to be provided. This function controls whether libnbd will provide that hint.</p>
<p>Note that even when full info is requested, the server is not obligated to reply with all information that libnbd requested. Similarly, libnbd will ignore any optional server information that libnbd has not yet been taught to recognize. Furthermore, the hint to request block sizes is independently controlled via nbd_set_request_block_size(3).</p>

<p><i>val get_full_info</i> : <b>t -&gt; bool</b></p>

<p><b>NBD.get_full_info t</b></p>
<p>see if NBD_OPT_GO requests extra details</p>
<p>Return the state of the full info request flag on this handle.</p>

<p><i>val get_canonical_export_name</i> : <b>t -&gt; string</b></p>

<p><b>NBD.get_canonical_export_name t</b></p>
<p>return the canonical export name, if the server has one</p>
<p>The NBD protocol permits a server to report an optional canonical export name, which may differ from the client's request (as set by nbd_set_export_name(3) or nbd_connect_uri(3)). This function accesses any name returned by the server; it may be the same as the client request, but is more likely to differ when the client requested a connection to the default export name (an empty string &quot;&quot;).</p>
<p>Some servers are unlikely to report a canonical name unless the client specifically hinted about wanting it, via nbd_set_full_info(3).</p>

<p><i>val get_export_description</i> : <b>t -&gt; string</b></p>

<p><b>NBD.get_export_description t</b></p>
<p>return the export description, if the server has one</p>
<p>The NBD protocol permits a server to report an optional export description. This function reports any description returned by the server.</p>
<p>Some servers are unlikely to report a description unless the client specifically hinted about wanting it, via nbd_set_full_info(3). For <a href="/docs/linux/man/8-qemu-nbd/">qemu-nbd</a>(8), a description is set with *-D*.</p>

<p><i>val set_tls</i> : <b>t -&gt; TLS.t -&gt; unit</b></p>

<p><b>NBD.set_tls t tls</b></p>
<p>enable or require TLS (authentication and encryption)</p>
<p>Enable or require TLS (authenticated and encrypted connections) to the NBD server. The possible settings are:</p>
<p>&quot;LIBNBD_TLS_DISABLE&quot; Disable TLS. (The default setting, unless using nbd_connect_uri(3) with a URI that requires TLS).</p>
<p>This setting is also necessary if you use nbd_set_opt_mode(3) and want to interact in plaintext with a server that implements the NBD protocol's &quot;SELECTIVETLS&quot; mode, prior to enabling TLS with nbd_opt_starttls(3). Most NBD servers with TLS support prefer the NBD protocol's &quot;FORCEDTLS&quot; mode, so this sort of manual interaction tends to be useful mainly during integration testing.</p>
<p>&quot;LIBNBD_TLS_ALLOW&quot; Enable TLS if possible.</p>
<p>This option is insecure (or best effort) in that in some cases it will fall back to an unencrypted and/or unauthenticated connection if TLS could not be established. Use &quot;LIBNBD_TLS_REQUIRE&quot; below if the connection must be encrypted.</p>
<p>Some servers will drop the connection if TLS fails so fallback may not be possible.</p>
<p>&quot;LIBNBD_TLS_REQUIRE&quot; Require an encrypted and authenticated TLS connection. Always fail to connect if the connection is not encrypted and authenticated.</p>
<p>As well as calling this you may also need to supply the path to the certificates directory (nbd_set_tls_certificates(3)), the username (nbd_set_tls_username(3)) and/or the Pre-Shared Keys (PSK) file (nbd_set_tls_psk_file(3)). For now, when using nbd_connect_uri(3), any URI query parameters related to TLS are not handled automatically. Setting the level higher than zero will fail if libnbd was not compiled against gnutls; you can test whether this is the case with nbd_supports_tls(3).</p>

<p><i>val get_tls</i> : <b>t -&gt; TLS.t</b></p>

<p><b>NBD.get_tls t</b></p>
<p>get the TLS request setting</p>
<p>Get the TLS request setting.</p>
<p>Note: If you want to find out if TLS was actually negotiated on a particular connection use nbd_get_tls_negotiated(3) instead.</p>

<p><i>val get_tls_negotiated</i> : <b>t -&gt; bool</b></p>

<p><b>NBD.get_tls_negotiated t</b></p>
<p>find out if TLS was negotiated on a connection</p>
<p>After connecting you may call this to find out if the connection is using TLS.</p>
<p>This is normally useful only if you set the TLS request mode to &quot;LIBNBD_TLS_ALLOW&quot; (see nbd_set_tls(3)), because in this mode we try to use TLS but fall back to unencrypted if it was not available. This function will tell you if TLS was negotiated or not.</p>
<p>In &quot;LIBNBD_TLS_REQUIRE&quot; mode (the most secure) the connection would have failed if TLS could not be negotiated. With &quot;LIBNBD_TLS_DISABLE&quot; mode, TLS is not tried automatically; but if the NBD server uses the less-common &quot;SELECTIVETLS&quot; mode, this function reports whether a manual nbd_opt_starttls(3) enabled TLS or if the connection is still plaintext.</p>

<p><i>val set_tls_certificates</i> : <b>t -&gt; string -&gt; unit</b></p>

<p><b>NBD.set_tls_certificates t dir</b></p>
<p>set the path to the TLS certificates directory</p>
<p>Set the path to the TLS certificates directory. If not set and TLS is used then a compiled in default is used. For root this is &quot;/etc/pki/libnbd/&quot;. For non-root this is &quot;$HOME/.pki/libnbd&quot; and &quot;$HOME/.config/pki/libnbd&quot;. If none of these directories can be found then the system trusted CAs are used.</p>
<p>This function may be called regardless of whether TLS is supported, but will have no effect unless nbd_set_tls(3) is also used to request or require TLS.</p>

<p><i>val set_tls_verify_peer</i> : <b>t -&gt; bool -&gt; unit</b></p>

<p><b>NBD.set_tls_verify_peer t verify</b></p>
<p>set whether we verify the identity of the server</p>
<p>Set this flag to control whether libnbd will verify the identity of the server from the server's certificate and the certificate authority. This defaults to true when connecting to TCP servers using TLS certificate authentication, and false otherwise.</p>
<p>This function may be called regardless of whether TLS is supported, but will have no effect unless nbd_set_tls(3) is also used to request or require TLS.</p>

<p><i>val get_tls_verify_peer</i> : <b>t -&gt; bool</b></p>

<p><b>NBD.get_tls_verify_peer t</b></p>
<p>get whether we verify the identity of the server</p>
<p>Get the verify peer flag.</p>

<p><i>val set_tls_username</i> : <b>t -&gt; string -&gt; unit</b></p>

<p><b>NBD.set_tls_username t username</b></p>
<p>set the TLS username</p>
<p>Set the TLS client username. This is used if authenticating with PSK over TLS is enabled. If not set then the local username is used.</p>
<p>This function may be called regardless of whether TLS is supported, but will have no effect unless nbd_set_tls(3) is also used to request or require TLS.</p>

<p><i>val get_tls_username</i> : <b>t -&gt; string</b></p>

<p><b>NBD.get_tls_username t</b></p>
<p>get the current TLS username</p>
<p>Get the current TLS username.</p>

<p><i>val set_tls_hostname</i> : <b>t -&gt; string -&gt; unit</b></p>

<p><b>NBD.set_tls_hostname t hostname</b></p>
<p>set the TLS hostname</p>
<p>Set the TLS server hostname. This is used in preference to the hostname supplied when connecting (eg. through nbd_connect_tcp(3)), or when there is no explicit hostname at all (nbd_connect_unix(3)). It can be useful when you are connecting to a proxy which is forwarding the data to the final server, to specify the name of the final server so that the server's certificate can be checked.</p>
<p>This function may be called regardless of whether TLS is supported, but will have no effect unless nbd_set_tls(3) is also used to request or require TLS.</p>

<p><i>val get_tls_hostname</i> : <b>t -&gt; string</b></p>

<p><b>NBD.get_tls_hostname t</b></p>
<p>get the effective TLS hostname</p>
<p>Get the TLS server hostname in effect. If not set, this returns the empty string (not an error).</p>

<p><i>val set_tls_psk_file</i> : <b>t -&gt; string -&gt; unit</b></p>

<p><b>NBD.set_tls_psk_file t filename</b></p>
<p>set the TLS Pre-Shared Keys (PSK) filename</p>
<p>Set the TLS Pre-Shared Keys (PSK) filename. This is used if trying to authenticate to the server using with a pre-shared key. There is no default so if this is not set then PSK authentication cannot be used to connect to the server.</p>
<p>This function may be called regardless of whether TLS is supported, but will have no effect unless nbd_set_tls(3) is also used to request or require TLS.</p>

<p><i>val set_tls_priority</i> : <b>t -&gt; string -&gt; unit</b></p>

<p><b>NBD.set_tls_priority t priority</b></p>
<p>set the TLS priority string</p>
<p>Set the TLS priority string. This controls which ciphers, key exchange methods and MACs are used and in what order. See &quot;Priority strings&quot; in the GnuTLS manual &lt;https://gnutls.org/manual/html_node/Priority-Strings.ht ml&gt;</p>
<p>The default is picked at compile time, either using &quot;./configure --with-tls-priority=PRIORITY&quot; or if that was not set then &quot;NORMAL&quot;.</p>
<p>It is not recommended to change this unless you know what you are doing. It may be dangerous to set this from an untrusted source, since it may allow you to read some local configuration files, and possibly downgrade TLS security.</p>
<p>This function may be called regardless of whether TLS is supported, but will have no effect unless nbd_set_tls(3) is also used to request or require TLS.</p>

<p><i>val get_tls_priority</i> : <b>t -&gt; string</b></p>

<p><b>NBD.get_tls_priority t</b></p>
<p>get the current TLS priority</p>
<p>Get the current TLS priority.</p>
<p>If nbd_set_tls_priority(3) was not called previously, then this returns the compile time default TLS priority.</p>

<p><i>val set_request_extended_headers</i> : <b>t -&gt; bool -&gt; unit</b></p>

<p><b>NBD.set_request_extended_headers t request</b></p>
<p>control use of extended headers</p>
<p>By default, libnbd tries to negotiate extended headers with the server, as this protocol extension permits the use of 64-bit zero, trim, and block status actions. However, for integration testing, it can be useful to clear this flag rather than find a way to alter the server to fail the negotiation request.</p>
<p>For backwards compatibility, the setting of this knob is ignored if nbd_set_request_structured_replies(3) is also set to false, since the use of extended headers implies structured replies.</p>

<p><i>val get_request_extended_headers</i> : <b>t -&gt; bool</b></p>

<p><b>NBD.get_request_extended_headers t</b></p>
<p>see if extended headers are attempted</p>
<p>Return the state of the request extended headers flag on this handle.</p>
<p>Note: If you want to find out if extended headers were actually negotiated on a particular connection use nbd_get_extended_headers_negotiated(3) instead.</p>

<p><i>val get_extended_headers_negotiated</i> : <b>t -&gt; bool</b></p>

<p><b>NBD.get_extended_headers_negotiated t</b></p>
<p>see if extended headers are in use</p>
<p>After connecting you may call this to find out if the connection is using extended headers. Note that this setting is sticky; this can return true even after a second nbd_opt_extended_headers(3) returns false because the server detected a duplicate request.</p>
<p>When extended headers are not in use, commands are limited to a 32-bit length, even when the libnbd API uses a 64-bit parameter to express the length. But even when extended headers are supported, the server may enforce other limits, visible through nbd_get_block_size(3).</p>
<p>Note that when extended headers are negotiated, you should prefer the use of nbd_block_status_64(3) instead of nbd_block_status(3) if any of the meta contexts you requested via nbd_add_meta_context(3) might return 64-bit status values; however, all of the well-known meta contexts covered by current &quot;LIBNBD_CONTEXT_*&quot; constants only return 32-bit status.</p>

<p><i>val set_request_structured_replies</i> : <b>t -&gt; bool -&gt; unit</b></p>

<p><b>NBD.set_request_structured_replies t request</b></p>
<p>control use of structured replies</p>
<p>By default, libnbd tries to negotiate structured replies with the server, as this protocol extension must be in use before nbd_can_meta_context(3) or nbd_can_df(3) can return true. However, for integration testing, it can be useful to clear this flag rather than find a way to alter the server to fail the negotiation request. It is also useful to set this to false prior to using nbd_set_opt_mode(3) if it is desired to control when to send nbd_opt_structured_reply(3) during negotiation.</p>
<p>Note that setting this knob to false also disables any automatic request for extended headers.</p>

<p><i>val get_request_structured_replies</i> : <b>t -&gt; bool</b></p>

<p><b>NBD.get_request_structured_replies t</b></p>
<p>see if structured replies are attempted</p>
<p>Return the state of the request structured replies flag on this handle.</p>
<p>Note: If you want to find out if structured replies were actually negotiated on a particular connection use nbd_get_structured_replies_negotiated(3) instead.</p>

<p><i>val get_structured_replies_negotiated</i> : <b>t -&gt; bool</b></p>

<p><b>NBD.get_structured_replies_negotiated t</b></p>
<p>see if structured replies are in use</p>
<p>After connecting you may call this to find out if the connection is using structured replies. Note that this setting is sticky; this can return true even after a second nbd_opt_structured_reply(3) returns false because the server detected a duplicate request.</p>
<p>Note that if the connection negotiates extended headers, this function returns true (as extended headers imply structured replies) even if no explicit request for structured replies was attempted.</p>

<p><i>val set_request_meta_context</i> : <b>t -&gt; bool -&gt; unit</b></p>

<p><b>NBD.set_request_meta_context t request</b></p>
<p>control whether connect automatically requests meta contexts</p>
<p>This function controls whether the act of connecting to an export (all &quot;nbd_connect_*&quot; calls when nbd_set_opt_mode(3) is false, or nbd_opt_go(3) and nbd_opt_info(3) when option mode is enabled) will also try to issue NBD_OPT_SET_META_CONTEXT when the server supports structured replies or extended headers and any contexts were registered by nbd_add_meta_context(3). The default setting is true; however the extra step of negotiating meta contexts is not always desirable: performing both info and go on the same export works without needing to re-negotiate contexts on the second call; integration testing of other servers may benefit from manual invocation of nbd_opt_set_meta_context(3) at other times in the negotiation sequence; and even when using just nbd_opt_info(3), it can be faster to collect the server's results by relying on the callback function passed to nbd_opt_list_meta_context(3) than a series of post-process calls to nbd_can_meta_context(3).</p>
<p>Note that this control has no effect if the server does not negotiate structured replies or extended headers, or if the client did not request any contexts via nbd_add_meta_context(3). Setting this control to false may cause nbd_block_status(3) to fail.</p>

<p><i>val get_request_meta_context</i> : <b>t -&gt; bool</b></p>

<p><b>NBD.get_request_meta_context t</b></p>
<p>see if connect automatically requests meta contexts</p>
<p>Return the state of the automatic meta context request flag on this handle.</p>

<p><i>val set_handshake_flags</i> : <b>t -&gt; HANDSHAKE_FLAG.t list -&gt; unit</b></p>

<p><b>NBD.set_handshake_flags t flags</b></p>
<p>control use of handshake flags</p>
<p>By default, libnbd tries to negotiate all possible handshake flags that are also supported by the server, since omitting a handshake flag can prevent the use of other functionality such as TLS encryption or structured replies. However, for integration testing, it can be useful to reduce the set of flags supported by the client to test that a particular server can handle various clients that were compliant to older versions of the NBD specification.</p>
<p>The &quot;flags&quot; argument is a bitmask, including zero or more of the following handshake flags:</p>
<p>&quot;LIBNBD_HANDSHAKE_FLAG_FIXED_NEWSTYLE&quot; = 1 The server gracefully handles unknown option requests from the client, rather than disconnecting. Without this flag, a client cannot safely request to use extensions such as TLS encryption or structured replies, as the request may cause an older server to drop the connection.</p>
<p>&quot;LIBNBD_HANDSHAKE_FLAG_NO_ZEROES&quot; = 2 If the client is forced to use &quot;NBD_OPT_EXPORT_NAME&quot; instead of the preferred &quot;NBD_OPT_GO&quot;, this flag allows the server to send fewer all-zero padding bytes over the connection.</p>
<p>For convenience, the constant &quot;LIBNBD_HANDSHAKE_FLAG_MASK&quot; is available to describe all flags supported by this build of libnbd. Future NBD extensions may add further flags, which in turn may be enabled by default in newer libnbd. As such, when attempting to disable only one specific bit, it is wiser to first call nbd_get_handshake_flags(3) and modify that value, rather than blindly setting a constant value.</p>

<p><i>val get_handshake_flags</i> : <b>t -&gt; HANDSHAKE_FLAG.t list</b></p>

<p><b>NBD.get_handshake_flags t</b></p>
<p>see which handshake flags are supported</p>
<p>Return the state of the handshake flags on this handle. When the handle has not yet completed a connection (see nbd_aio_is_created(3)), this returns the flags that the client is willing to use, provided the server also advertises those flags. After the connection is ready (see nbd_aio_is_ready(3)), this returns the flags that were actually agreed on between the server and client. If the NBD protocol defines new handshake flags, then the return value from a newer library version may include bits that were undefined at the time of compilation.</p>

<p><i>val set_pread_initialize</i> : <b>t -&gt; bool -&gt; unit</b></p>

<p><b>NBD.set_pread_initialize t request</b></p>
<p>control whether libnbd pre-initializes read buffers</p>
<p>By default, libnbd will pre-initialize the contents of a buffer passed to calls such as nbd_pread(3) to all zeroes prior to checking for any other errors, so that even if a client application passed in an uninitialized buffer but fails to check for errors, it will not result in a potential security risk caused by an accidental leak of prior heap contents (see CVE-2022-0485 in libnbd-security(3) for an example of a security hole in an application built against an earlier version of libnbd that lacked consistent pre-initialization). However, for a client application that has audited that an uninitialized buffer is never dereferenced, or which performs its own pre-initialization, libnbd's sanitization efforts merely pessimize performance (although the time spent in pre-initialization may pale in comparison to time spent waiting on network packets).</p>
<p>Calling this function with &quot;request&quot; set to false tells libnbd to skip the buffer initialization step in read commands.</p>

<p><i>val get_pread_initialize</i> : <b>t -&gt; bool</b></p>

<p><b>NBD.get_pread_initialize t</b></p>
<p>see whether libnbd pre-initializes read buffers</p>
<p>Return whether libnbd performs a pre-initialization of a buffer passed to nbd_pread(3) and similar to all zeroes, as set by nbd_set_pread_initialize(3).</p>

<p><i>val set_strict_mode</i> : <b>t -&gt; STRICT.t list -&gt; unit</b></p>

<p><b>NBD.set_strict_mode t flags</b></p>
<p>control how strictly to follow NBD protocol</p>
<p>By default, libnbd tries to detect requests that would trigger undefined behavior in the NBD protocol, and rejects them client side without causing any network traffic, rather than risking undefined server behavior. However, for integration testing, it can be handy to relax the strictness of libnbd, to coerce it into sending such requests over the network for testing the robustness of the server in dealing with such traffic.</p>
<p>The &quot;flags&quot; argument is a bitmask, including zero or more of the following strictness flags:</p>
<p>&quot;LIBNBD_STRICT_COMMANDS&quot; = 0x1 If set, this flag rejects client requests that do not comply with the set of advertised server flags (for example, attempting a write on a read-only server, or attempting to use &quot;LIBNBD_CMD_FLAG_FUA&quot; when nbd_can_fua(3) returned false). If clear, this flag relies on the server to reject unexpected commands.</p>
<p>&quot;LIBNBD_STRICT_FLAGS&quot; = 0x2 If set, this flag rejects client requests that attempt to set a command flag not recognized by libnbd (those outside of &quot;LIBNBD_CMD_FLAG_MASK&quot;), or a flag not normally associated with a command (such as using &quot;LIBNBD_CMD_FLAG_FUA&quot; on a read command). If clear, all flags are sent on to the server, even if sending such a flag may cause the server to change its reply in a manner that confuses libnbd, perhaps causing deadlock or ending the connection.</p>
<p>Flags that are known by libnbd as associated with a given command (such as &quot;LIBNBD_CMD_FLAG_DF&quot; for nbd_pread_structured(3) gated by nbd_can_df(3)) are controlled by &quot;LIBNBD_STRICT_COMMANDS&quot; instead; and &quot;LIBNBD_CMD_FLAG_PAYLOAD_LEN&quot; is managed automatically by libnbd unless &quot;LIBNBD_STRICT_AUTO_FLAG&quot; is disabled.</p>
<p>Note that the NBD protocol only supports 16 bits of command flags, even though the libnbd API uses &quot;uint32_t&quot;; bits outside of the range permitted by the protocol are always a client-side error.</p>
<p>&quot;LIBNBD_STRICT_BOUNDS&quot; = 0x4 If set, this flag rejects client requests that would exceed the export bounds without sending any traffic to the server. If clear, this flag relies on the server to detect out-of-bounds requests.</p>
<p>&quot;LIBNBD_STRICT_ZERO_SIZE&quot; = 0x8 If set, this flag rejects client requests with length 0. If clear, this permits zero-length requests to the server, which may produce undefined results.</p>
<p>&quot;LIBNBD_STRICT_ALIGN&quot; = 0x10 If set, and the server provided minimum block sizes (see &quot;LIBNBD_SIZE_MINIMUM&quot; for nbd_get_block_size(3)), this flag rejects client requests that do not have length and offset aligned to the server's minimum requirements, except for an unaligned length that extends to the end of an image with an overall unaligned size. If clear, all unaligned requests are sent to the server, where it is up to the server whether to honor or reject the request.</p>
<p>&quot;LIBNBD_STRICT_PAYLOAD&quot; = 0x20 If set, the client refuses to send a command to the server with more than libnbd's outgoing payload maximum (see &quot;LIBNBD_SIZE_PAYLOAD&quot; for nbd_get_block_size(3)), whether or not the server advertised a block size maximum. If clear, oversize requests up to 64MiB may be attempted, although requests larger than 32MiB are liable to cause some servers to disconnect.</p>
<p>&quot;LIBNBD_STRICT_AUTO_FLAG&quot; = 0x40 If set, commands that accept the &quot;LIBNBD_CMD_FLAG_PAYLOAD_LEN&quot; flag (such as nbd_pwrite(3) and nbd_block_status_filter(3)) ignore the presence or absence of that flag from the caller, instead sending the value over the wire that matches the server's expectations based on whether extended headers were negotiated when the connection was made. If clear, the caller takes on the responsibility for whether the payload length flag is set or clear during the affected command, which can be useful during integration testing but is more likely to lead to undefined behavior.</p>
<p>For convenience, the constant &quot;LIBNBD_STRICT_MASK&quot; is available to describe all strictness flags supported by this build of libnbd. Future versions of libnbd may add further flags, which are likely to be enabled by default for additional client-side filtering. As such, when attempting to relax only one specific bit while keeping remaining checks at the client side, it is wiser to first call nbd_get_strict_mode(3) and modify that value, rather than blindly setting a constant value.</p>

<p><i>val get_strict_mode</i> : <b>t -&gt; STRICT.t list</b></p>

<p><b>NBD.get_strict_mode t</b></p>
<p>see which strictness flags are in effect</p>
<p>Return flags indicating which protocol strictness items are being enforced locally by libnbd rather than the server. The return value from a newer library version may include bits that were undefined at the time of compilation.</p>

<p><i>val set_opt_mode</i> : <b>t -&gt; bool -&gt; unit</b></p>

<p><b>NBD.set_opt_mode t enable</b></p>
<p>control option mode, for pausing during option negotiation</p>
<p>Set this flag to true in order to request that a connection command &quot;nbd_connect_*&quot; will pause for negotiation options rather than proceeding all the way to the ready state, when communicating with a newstyle server. This setting has no effect when connecting to an oldstyle server.</p>
<p>Note that libnbd defaults to attempting &quot;NBD_OPT_STARTTLS&quot;, &quot;NBD_OPT_EXTENDED_HEADERS&quot;, and &quot;NBD_OPT_STRUCTURED_REPLY&quot; before letting you control remaining negotiation steps; if you need control over these steps as well, first set nbd_set_tls(3) to &quot;LIBNBD_TLS_DISABLE&quot;, and nbd_set_request_extended_headers(3) or nbd_set_request_structured_replies(3) to false, before starting the connection attempt.</p>
<p>When option mode is enabled, you have fine-grained control over which options are negotiated, compared to the default of the server negotiating everything on your behalf using settings made before starting the connection. To leave the mode and proceed on to the ready state, you must use nbd_opt_go(3) successfully; a failed nbd_opt_go(3) returns to the negotiating state to allow a change of export name before trying again. You may also use nbd_opt_abort(3) or nbd_shutdown(3) to end the connection without finishing negotiation.</p>

<p><i>val get_opt_mode</i> : <b>t -&gt; bool</b></p>

<p><b>NBD.get_opt_mode t</b></p>
<p>return whether option mode was enabled</p>
<p>Return true if option negotiation mode was enabled on this handle.</p>

<p><i>val opt_go</i> : <b>t -&gt; unit</b></p>

<p><b>NBD.opt_go t</b></p>
<p>end negotiation and move on to using an export</p>
<p>Request that the server finish negotiation and move on to serving the export previously specified by the most recent nbd_set_export_name(3) or nbd_connect_uri(3). This can only be used if nbd_set_opt_mode(3) enabled option mode.</p>
<p>By default, libnbd will automatically request all meta contexts registered by nbd_add_meta_context(3) as part of this call; but this can be suppressed with nbd_set_request_meta_context(3), particularly if nbd_opt_set_meta_context(3) was used earlier in the negotiation sequence.</p>
<p>If this fails, the server may still be in negotiation, where it is possible to attempt another option such as a different export name; although older servers will instead have killed the connection.</p>

<p><i>val opt_abort</i> : <b>t -&gt; unit</b></p>

<p><b>NBD.opt_abort t</b></p>
<p>end negotiation and close the connection</p>
<p>Request that the server finish negotiation, gracefully if possible, then close the connection. This can only be used if nbd_set_opt_mode(3) enabled option mode.</p>

<p><i>val opt_starttls</i> : <b>t -&gt; bool</b></p>

<p><b>NBD.opt_starttls t</b></p>
<p>request the server to initiate TLS</p>
<p>Request that the server initiate a secure TLS connection, by sending &quot;NBD_OPT_STARTTLS&quot;. This can only be used if nbd_set_opt_mode(3) enabled option mode; furthermore, if you use nbd_set_tls(3) to request anything other than the default of &quot;LIBNBD_TLS_DISABLE&quot;, then libnbd will have already attempted a TLS connection prior to allowing you control over option negotiation. This command is disabled if nbd_supports_tls(3) reports false.</p>
<p>This function is mainly useful for integration testing of corner cases in server handling; in particular, misuse of this function when coupled with a server that is not careful about resetting stateful commands such as nbd_opt_structured_reply(3) could result in a security hole (see CVE-2021-3716 against nbdkit, for example). Thus, when security is a concern, you should instead prefer to use nbd_set_tls(3) with &quot;LIBNBD_TLS_REQUIRE&quot; and let libnbd negotiate TLS automatically.</p>
<p>This function returns true if the server replies with success, false if the server replies with an error, and fails only if the server does not reply (such as for a loss of connection, which can include when the server rejects credentials supplied during the TLS handshake). Note that the NBD protocol documents that requesting TLS after it is already enabled is a client error; most servers will gracefully fail a second request, but that does not downgrade a TLS session that has already been established, as reported by nbd_get_tls_negotiated(3).</p>

<p><i>val opt_extended_headers</i> : <b>t -&gt; bool</b></p>

<p><b>NBD.opt_extended_headers t</b></p>
<p>request the server to enable extended headers</p>
<p>Request that the server use extended headers, by sending &quot;NBD_OPT_EXTENDED_HEADERS&quot;. This can only be used if nbd_set_opt_mode(3) enabled option mode; furthermore, libnbd defaults to automatically requesting this unless you use nbd_set_request_extended_headers(3) or nbd_set_request_structured_replies(3) prior to connecting. This function is mainly useful for integration testing of corner cases in server handling.</p>
<p>This function returns true if the server replies with success, false if the server replies with an error, and fails only if the server does not reply (such as for a loss of connection). Note that some servers fail a second request as redundant; libnbd assumes that once one request has succeeded, then extended headers are supported (as visible by nbd_get_extended_headers_negotiated(3)) regardless if later calls to this function return false. If this function returns true, the use of structured replies is implied.</p>

<p><i>val opt_structured_reply</i> : <b>t -&gt; bool</b></p>

<p><b>NBD.opt_structured_reply t</b></p>
<p>request the server to enable structured replies</p>
<p>Request that the server use structured replies, by sending &quot;NBD_OPT_STRUCTURED_REPLY&quot;. This can only be used if nbd_set_opt_mode(3) enabled option mode; furthermore, libnbd defaults to automatically requesting this unless you use nbd_set_request_structured_replies(3) prior to connecting. This function is mainly useful for integration testing of corner cases in server handling.</p>
<p>This function returns true if the server replies with success, false if the server replies with an error, and fails only if the server does not reply (such as for a loss of connection). Note that some servers fail a second request as redundant; libnbd assumes that once one request has succeeded, then structured replies are supported (as visible by nbd_get_structured_replies_negotiated(3)) regardless if later calls to this function return false. Similarly, a server may fail this request if extended headers are already negotiated, since extended headers take priority.</p>

<p><i>val opt_list</i> : <b>t -&gt; (string -&gt; string -&gt; int) -&gt; int</b></p>

<p><b>NBD.opt_list t list</b></p>
<p>request the server to list all exports during negotiation</p>
<p>Request that the server list all exports that it supports. This can only be used if nbd_set_opt_mode(3) enabled option mode.</p>
<p>The &quot;list&quot; function is called once per advertised export, with any &quot;user_data&quot; passed to this function, and with &quot;name&quot; and &quot;description&quot; supplied by the server. Many servers omit descriptions, in which case &quot;description&quot; will be an empty string. Remember that it is not safe to call nbd_set_export_name(3) from within the context of the callback function; rather, your code must copy any &quot;name&quot; needed for later use after this function completes. At present, the return value of the callback is ignored, although a return of -1 should be avoided.</p>
<p>For convenience, when this function succeeds, it returns the number of exports that were advertised by the server.</p>
<p>Not all servers understand this request, and even when it is understood, the server might intentionally send an empty list to avoid being an information leak, may encounter a failure after delivering partial results, or may refuse to answer more than one query per connection in the interest of avoiding negotiation that does not resolve. Thus, this function may succeed even when no exports are reported, or may fail but have a non-empty list. Likewise, the NBD protocol does not specify an upper bound for the number of exports that might be advertised, so client code should be aware that a server may send a lengthy list.</p>
<p>For <a href="/docs/linux/man/1-nbd-server/">nbd-server</a>(1) you will need to allow clients to make list requests by adding &quot;allowlist=true&quot; to the &quot; <b>generic</b> &quot; section of /etc/nbd-server/config. For <a href="/docs/linux/man/8-qemu-nbd/">qemu-nbd</a>(8), a description is set with *-D*.</p>

<p><i>val opt_info</i> : <b>t -&gt; unit</b></p>

<p><b>NBD.opt_info t</b></p>
<p>request the server for information about an export</p>
<p>Request that the server supply information about the export name previously specified by the most recent nbd_set_export_name(3) or nbd_connect_uri(3). This can only be used if nbd_set_opt_mode(3) enabled option mode.</p>
<p>If successful, functions like nbd_is_read_only(3) and nbd_get_size(3) will report details about that export. If nbd_set_request_meta_context(3) is set (the default) and structured replies or extended headers were negotiated, it is also valid to use nbd_can_meta_context(3) after this call. However, it may be more efficient to clear that setting and manually utilize nbd_opt_list_meta_context(3) with its callback approach, for learning which contexts an export supports. In general, if nbd_opt_go(3) is called next, that call will likely succeed with the details remaining the same, although this is not guaranteed by all servers.</p>
<p>Not all servers understand this request, and even when it is understood, the server might fail the request even when a corresponding nbd_opt_go(3) would succeed.</p>

<p><i>val opt_list_meta_context</i> : <b>t -&gt; (string -&gt; int) -&gt; int</b></p>

<p><b>NBD.opt_list_meta_context t context</b></p>
<p>list available meta contexts, using implicit query list</p>
<p>Request that the server list available meta contexts associated with the export previously specified by the most recent nbd_set_export_name(3) or nbd_connect_uri(3), and with a list of queries from prior calls to nbd_add_meta_context(3) (see nbd_opt_list_meta_context_queries(3) if you want to supply an explicit query list instead). This can only be used if nbd_set_opt_mode(3) enabled option mode.</p>
<p>The NBD protocol allows a client to decide how many queries to ask the server. Rather than taking that list of queries as a parameter to this function, libnbd reuses the current list of requested meta contexts as set by nbd_add_meta_context(3); you can use nbd_clear_meta_contexts(3) to set up a different list of queries. When the list is empty, a server will typically reply with all contexts that it supports; when the list is non-empty, the server will reply only with supported contexts that match the client's request. Note that a reply by the server might be encoded to represent several feasible contexts within one string, rather than multiple strings per actual context name that would actually succeed during nbd_opt_go(3); so it is still necessary to use nbd_can_meta_context(3) after connecting to see which contexts are actually supported.</p>
<p>The &quot;context&quot; function is called once per server reply, with any &quot;user_data&quot; passed to this function, and with &quot;name&quot; supplied by the server. Remember that it is not safe to call nbd_add_meta_context(3) from within the context of the callback function; rather, your code must copy any &quot;name&quot; needed for later use after this function completes. At present, the return value of the callback is ignored, although a return of -1 should be avoided.</p>
<p>For convenience, when this function succeeds, it returns the number of replies returned by the server.</p>
<p>Not all servers understand this request, and even when it is understood, the server might intentionally send an empty list because it does not support the requested context, or may encounter a failure after delivering partial results. Thus, this function may succeed even when no contexts are reported, or may fail but have a non-empty list. Likewise, the NBD protocol does not specify an upper bound for the number of replies that might be advertised, so client code should be aware that a server may send a lengthy list.</p>

<p><i>val opt_list_meta_context_queries</i> : <b>t -&gt; string list -&gt; (string -&gt; int) -&gt; int</b></p>

<p><b>NBD.opt_list_meta_context_queries t queries context</b></p>
<p>list available meta contexts, using explicit query list</p>
<p>Request that the server list available meta contexts associated with the export previously specified by the most recent nbd_set_export_name(3) or nbd_connect_uri(3), and with an explicit list of queries provided as a parameter (see nbd_opt_list_meta_context(3) if you want to reuse an implicit query list instead). This can only be used if nbd_set_opt_mode(3) enabled option mode.</p>
<p>The NBD protocol allows a client to decide how many queries to ask the server. For this function, the list is explicit in the &quot;queries&quot; parameter. When the list is empty, a server will typically reply with all contexts that it supports; when the list is non-empty, the server will reply only with supported contexts that match the client's request. Note that a reply by the server might be encoded to represent several feasible contexts within one string, rather than multiple strings per actual context name that would actually succeed during nbd_opt_go(3); so it is still necessary to use nbd_can_meta_context(3) after connecting to see which contexts are actually supported.</p>
<p>The &quot;context&quot; function is called once per server reply, with any &quot;user_data&quot; passed to this function, and with &quot;name&quot; supplied by the server. Remember that it is not safe to call nbd_add_meta_context(3) from within the context of the callback function; rather, your code must copy any &quot;name&quot; needed for later use after this function completes. At present, the return value of the callback is ignored, although a return of -1 should be avoided.</p>
<p>For convenience, when this function succeeds, it returns the number of replies returned by the server.</p>
<p>Not all servers understand this request, and even when it is understood, the server might intentionally send an empty list because it does not support the requested context, or may encounter a failure after delivering partial results. Thus, this function may succeed even when no contexts are reported, or may fail but have a non-empty list. Likewise, the NBD protocol does not specify an upper bound for the number of replies that might be advertised, so client code should be aware that a server may send a lengthy list.</p>

<p><i>val opt_set_meta_context</i> : <b>t -&gt; (string -&gt; int) -&gt; int</b></p>

<p><b>NBD.opt_set_meta_context t context</b></p>
<p>select specific meta contexts, using implicit query list</p>
<p>Request that the server supply all recognized meta contexts registered through prior calls to nbd_add_meta_context(3), in conjunction with the export previously specified by the most recent nbd_set_export_name(3) or nbd_connect_uri(3). This can only be used if nbd_set_opt_mode(3) enabled option mode. Normally, this function is redundant, as nbd_opt_go(3) automatically does the same task if structured replies or extended headers have already been negotiated. But manual control over meta context requests can be useful for fine-grained testing of how a server handles unusual negotiation sequences. Often, use of this function is coupled with nbd_set_request_meta_context(3) to bypass the automatic context request normally performed by nbd_opt_go(3).</p>
<p>The NBD protocol allows a client to decide how many queries to ask the server. Rather than taking that list of queries as a parameter to this function, libnbd reuses the current list of requested meta contexts as set by nbd_add_meta_context(3); you can use nbd_clear_meta_contexts(3) to set up a different list of queries (see nbd_opt_set_meta_context_queries(3) to pass an explicit list of contexts instead). Since this function is primarily designed for testing servers, libnbd does not prevent the use of this function on an empty list or when nbd_set_request_structured_replies(3) has disabled structured replies, in order to see how a server behaves.</p>
<p>The &quot;context&quot; function is called once per server reply, with any &quot;user_data&quot; passed to this function, and with &quot;name&quot; supplied by the server. Additionally, each server name will remain visible through nbd_can_meta_context(3) until the next attempt at nbd_set_export_name(3) or nbd_opt_set_meta_context(3), as well as nbd_opt_go(3) or nbd_opt_info(3) that trigger an automatic meta context request. Remember that it is not safe to call any &quot;nbd_*&quot; APIs from within the context of the callback function. At present, the return value of the callback is ignored, although a return of -1 should be avoided.</p>
<p>For convenience, when this function succeeds, it returns the number of replies returned by the server.</p>
<p>Not all servers understand this request, and even when it is understood, the server might intentionally send an empty list because it does not support the requested context, or may encounter a failure after delivering partial results. Thus, this function may succeed even when no contexts are reported, or may fail but have a non-empty list.</p>

<p><i>val opt_set_meta_context_queries</i> : <b>t -&gt; string list -&gt; (string -&gt; int) -&gt; int</b></p>

<p><b>NBD.opt_set_meta_context_queries t queries context</b></p>
<p>select specific meta contexts, using explicit query list</p>
<p>Request that the server supply all recognized meta contexts passed in through &quot;queries&quot;, in conjunction with the export previously specified by the most recent nbd_set_export_name(3) or nbd_connect_uri(3). This can only be used if nbd_set_opt_mode(3) enabled option mode. Normally, this function is redundant, as nbd_opt_go(3) automatically does the same task if structured replies or extended headers have already been negotiated. But manual control over meta context requests can be useful for fine-grained testing of how a server handles unusual negotiation sequences. Often, use of this function is coupled with nbd_set_request_meta_context(3) to bypass the automatic context request normally performed by nbd_opt_go(3).</p>
<p>The NBD protocol allows a client to decide how many queries to ask the server. This function takes an explicit list of queries; to instead reuse an implicit list, see nbd_opt_set_meta_context(3). Since this function is primarily designed for testing servers, libnbd does not prevent the use of this function on an empty list or when nbd_set_request_structured_replies(3) has disabled structured replies, in order to see how a server behaves.</p>
<p>The &quot;context&quot; function is called once per server reply, with any &quot;user_data&quot; passed to this function, and with &quot;name&quot; supplied by the server. Additionally, each server name will remain visible through nbd_can_meta_context(3) until the next attempt at nbd_set_export_name(3) or nbd_opt_set_meta_context(3), as well as nbd_opt_go(3) or nbd_opt_info(3) that trigger an automatic meta context request. Remember that it is not safe to call any &quot;nbd_*&quot; APIs from within the context of the callback function. At present, the return value of the callback is ignored, although a return of -1 should be avoided.</p>
<p>For convenience, when this function succeeds, it returns the number of replies returned by the server.</p>
<p>Not all servers understand this request, and even when it is understood, the server might intentionally send an empty list because it does not support the requested context, or may encounter a failure after delivering partial results. Thus, this function may succeed even when no contexts are reported, or may fail but have a non-empty list.</p>

<p><i>val add_meta_context</i> : <b>t -&gt; string -&gt; unit</b></p>

<p><b>NBD.add_meta_context t name</b></p>
<p>ask server to negotiate metadata context</p>
<p>During connection libnbd can negotiate zero or more metadata contexts with the server. Metadata contexts are features (such as &quot;base:allocation&quot;) which describe information returned by the nbd_block_status_64(3) command (for &quot;base:allocation&quot; this is whether blocks of data are allocated, zero or sparse).</p>
<p>This call adds one metadata context to the list to be negotiated. You can call it as many times as needed. The list is initially empty when the handle is created; you can check the contents of the list with nbd_get_nr_meta_contexts(3) and nbd_get_meta_context(3), or clear it with nbd_clear_meta_contexts(3).</p>
<p>The NBD protocol limits meta context names to 4096 bytes, but servers may not support the full length. The encoding of meta context names is always UTF-8.</p>
<p>Not all servers support all metadata contexts. To learn if a context was actually negotiated, call nbd_can_meta_context(3) after connecting.</p>
<p>The single parameter is the name of the metadata context, for example &quot;LIBNBD_CONTEXT_BASE_ALLOCATION&quot;. &lt;libnbd.h&gt; includes defined constants beginning with &quot;LIBNBD_CONTEXT_&quot; for some well-known contexts, but you are free to pass in other contexts.</p>
<p>Other metadata contexts are server-specific, but include &quot;qemu:dirty-bitmap:...&quot; and &quot;qemu:allocation-depth&quot; for qemu-nbd (see qemu-nbd *-B* and *-A* options).</p>

<p><i>val get_nr_meta_contexts</i> : <b>t -&gt; int</b></p>

<p><b>NBD.get_nr_meta_contexts t</b></p>
<p>return the current number of requested meta contexts</p>
<p>During connection libnbd can negotiate zero or more metadata contexts with the server. Metadata contexts are features (such as &quot;base:allocation&quot;) which describe information returned by the nbd_block_status_64(3) command (for &quot;base:allocation&quot; this is whether blocks of data are allocated, zero or sparse).</p>
<p>This command returns how many meta contexts have been added to the list to request from the server via nbd_add_meta_context(3). The server is not obligated to honor all of the requests; to see what it actually supports, see nbd_can_meta_context(3).</p>

<p><i>val get_meta_context</i> : <b>t -&gt; int -&gt; string</b></p>

<p><b>NBD.get_meta_context t i</b></p>
<p>return the i'th meta context request</p>
<p>During connection libnbd can negotiate zero or more metadata contexts with the server. Metadata contexts are features (such as &quot;base:allocation&quot;) which describe information returned by the nbd_block_status_64(3) command (for &quot;base:allocation&quot; this is whether blocks of data are allocated, zero or sparse).</p>
<p>This command returns the i'th meta context request, as added by nbd_add_meta_context(3), and bounded by nbd_get_nr_meta_contexts(3).</p>

<p><i>val clear_meta_contexts</i> : <b>t -&gt; unit</b></p>

<p><b>NBD.clear_meta_contexts t</b></p>
<p>reset the list of requested meta contexts</p>
<p>During connection libnbd can negotiate zero or more metadata contexts with the server. Metadata contexts are features (such as &quot;base:allocation&quot;) which describe information returned by the nbd_block_status_64(3) command (for &quot;base:allocation&quot; this is whether blocks of data are allocated, zero or sparse).</p>
<p>This command resets the list of meta contexts to request back to an empty list, for re-population by further use of nbd_add_meta_context(3). It is primarily useful when option negotiation mode is selected (see nbd_set_opt_mode(3)), for altering the list of attempted contexts between subsequent export queries.</p>

<p><i>val set_uri_allow_transports</i> : <b>t -&gt; ALLOW_TRANSPORT.t list -&gt; unit</b></p>

<p><b>NBD.set_uri_allow_transports t mask</b></p>
<p>set the allowed transports in NBD URIs</p>
<p>Set which transports are allowed to appear in NBD URIs. The default is to allow any transport.</p>
<p>The &quot;mask&quot; parameter may contain any of the following flags ORed together:</p>
<p>&quot;LIBNBD_ALLOW_TRANSPORT_TCP&quot; = 0x1 &quot;LIBNBD_ALLOW_TRANSPORT_UNIX&quot; = 0x2 &quot;LIBNBD_ALLOW_TRANSPORT_VSOCK&quot; = 0x4 &quot;LIBNBD_ALLOW_TRANSPORT_SSH&quot; = 0x8</p>
<p>For convenience, the constant &quot;LIBNBD_ALLOW_TRANSPORT_MASK&quot; is available to describe all transports recognized by this build of libnbd. A future version of the library may add new flags.</p>

<p><i>val set_uri_allow_tls</i> : <b>t -&gt; TLS.t -&gt; unit</b></p>

<p><b>NBD.set_uri_allow_tls t tls</b></p>
<p>set the allowed TLS settings in NBD URIs</p>
<p>Set which TLS settings are allowed to appear in NBD URIs. The default is to allow either non-TLS or TLS URIs.</p>
<p>The &quot;tls&quot; parameter can be:</p>
<p>&quot;LIBNBD_TLS_DISABLE&quot; TLS URIs are not permitted, ie. a URI such as &quot;nbds://...&quot; will be rejected.</p>
<p>&quot;LIBNBD_TLS_ALLOW&quot; This is the default. TLS may be used or not, depending on whether the URI uses &quot;nbds&quot; or &quot;nbd&quot;.</p>
<p>&quot;LIBNBD_TLS_REQUIRE&quot; TLS URIs are required. All URIs must use &quot;nbds&quot;.</p>

<p><i>val set_uri_allow_tls_priority</i> : <b>t -&gt; bool -&gt; unit</b></p>

<p><b>NBD.set_uri_allow_tls_priority t allow</b></p>
<p>set if 'tls-priority' is allowed in NBD URIs</p>
<p>Allow NBD URIs to override the TLS priority using &quot;?tls-priority=PRIORITY&quot; in the query string.</p>
<p>This is *disabled* by default because it is probably not safe. The TLS priority string is quite powerful, allowing you to read some local configuration files, and possibly to downgrade TLS security.</p>

<p><i>val set_uri_allow_local_file</i> : <b>t -&gt; bool -&gt; unit</b></p>

<p><b>NBD.set_uri_allow_local_file t allow</b></p>
<p>set the allowed transports in NBD URIs</p>
<p>Allow NBD URIs to reference local files. This is *disabled* by default.</p>
<p>Currently this setting only controls whether the &quot;tls-psk-file&quot; parameter in NBD URIs is allowed.</p>

<p><i>val connect_uri</i> : <b>t -&gt; string -&gt; unit</b></p>

<p><b>NBD.connect_uri t uri</b></p>
<p>connect to NBD URI</p>
<p>Connect (synchronously) to an NBD server and export by specifying the NBD URI. NBD URIs are a standard way to specify a network block device endpoint, using a syntax like &quot;nbd://example.com&quot; which is convenient, well defined and future proof.</p>
<p>This call works by parsing the URI parameter and calling nbd_set_export_name(3) and nbd_set_tls(3) and other calls as needed, followed by nbd_connect_tcp(3), nbd_connect_unix(3) or nbd_connect_vsock(3).</p>
<p>This call returns when the connection has been made. By default, this proceeds all the way to transmission phase, but nbd_set_opt_mode(3) can be used for manual control over option negotiation performed before transmission phase.</p>
<p>Example URIs supported &quot;nbd://example.com&quot; Connect over TCP, unencrypted, to &quot;example.com&quot; port 10809.</p>
<p>&quot;nbds://example.com&quot; Connect over TCP with TLS, to &quot;example.com&quot; port 10809. If the server does not support TLS then this will fail.</p>
<p>&quot;nbd+unix:///foo?socket=/tmp/nbd.sock&quot; Connect over the Unix domain socket /tmp/nbd.sock to an NBD server running locally. The export name is set to &quot;foo&quot; (note without any leading &quot;/&quot; character).</p>
<p>&quot;nbds+unix://alice@/?socket=/tmp/nbd.sock&amp;tls-certificat es=certs&quot; Connect over a Unix domain socket, enabling TLS and setting the path to a directory containing certificates and keys.</p>
<p>&quot;nbd+vsock:///&quot; In this scenario libnbd is running in a virtual machine. Connect over &quot;AF_VSOCK&quot; to an NBD server running on the hypervisor.</p>
<p>&quot;nbd+ssh://server/&quot; Connect to remote &quot;server&quot; using Secure Shell, and tunnel NBD to an NBD server listening on port 10809.</p>
<p>NBD URI standard &lt;https://github.com/NetworkBlockDevice/nbd/blob/master/d oc/uri.md&gt; documents the NBD URI standard.</p>
<p>In the documentation below, *Non-standard* indicates features supported in libnbd which are not a part of the NBD URI standard, meaning that other NBD URI parsers might not support them or might implement things differently.</p>
<p>URI scheme The scheme is the part before the first &quot;:&quot;. The following schemes are supported in the current version of libnbd:</p>
<p>&quot;nbd:&quot; Connect over TCP without using TLS.</p>
<p>&quot;nbds:&quot; Connect over TCP. TLS is required and the connection will fail if the server does not support TLS.</p>
<p>&quot;nbd+unix:&quot; &quot;nbds+unix:&quot; Connect over a Unix domain socket, without or with TLS respectively. The &quot;socket&quot; parameter is required.</p>
<p>&quot;nbd+vsock:&quot; &quot;nbds+vsock:&quot; *Non-standard*</p>
<p>Connect over the &quot;AF_VSOCK&quot; transport, without or with TLS respectively. You can use nbd_supports_vsock(3) to see if this build of libnbd supports &quot;AF_VSOCK&quot;.</p>
<p>&quot;nbd+ssh:&quot; &quot;nbds+ssh:&quot; *Non-standard, libnbd ≥ 1.22*</p>
<p>Tunnel NBD over a Secure Shell connection. This requires that <a href="/docs/linux/man/1-ssh/">ssh</a>(1) is installed locally, and that <a href="/docs/linux/man/1-nc/">nc</a>(1) (from the nmap project) is installed on the remote server.</p>
<p>URI authority The authority part of the URI &quot; <b>username@</b> <b>servername</b> <b>:port</b> &quot; is parsed depending on the transport. For TCP it specifies the server to connect to and optional port number. For &quot;+unix&quot; it should not be present. For &quot;+vsock&quot; the server name is the numeric CID (eg. 2 to connect to the host), and the optional port number may be present. For &quot;+ssh&quot; the Secure Shell server and optional port. If the &quot;username&quot; is present it is used for TLS authentication or the SSH username.</p>
<p>URI export name For all transports, an export name may be present, parsed in accordance with the NBD URI specification. Note that the initial &quot;/&quot; character is not part of the export name:</p>
<p>URI export name nbd://localhost/ &quot;&quot; (empty string) nbd://localhost/export &quot;export&quot;</p>
<p>It is possible to override the export name programmatically by using nbd_set_opt_mode(3) to enable option mode, then using nbd_set_export_name(3) and nbd_opt_go(3) as part of subsequent negotiation.</p>
<p>URI query Finally the query part of the URI can contain:</p>
<p>compress=true *Non-standard, libnbd ≥ 1.24*</p>
<p>For SSH transport only, enable compression. The default is false.</p>
<p>nbd-port=&quot;PORT&quot; *Non-standard, libnbd ≥ 1.24*</p>
<p>Override the port number from the authority part of the URI.</p>
<p>For SSH transport, this specifies the port used to connect to the NBD server, but the port in the authority field is used for the SSH connection.</p>
<p>socket=SOCKET Specifies the Unix domain socket to connect on. Must be present for the &quot;+unix&quot; transport, optional for &quot;+ssh&quot;, and must not be present for the other transports.</p>
<p>tls-certificates=DIR *Non-standard, libnbd ≥ 1.10*</p>
<p>Set the certificates directory. See nbd_set_tls_certificates(3). Note this is not allowed by default - see next section.</p>
<p>tls-hostname=&quot;SERVER&quot; *libnbd ≥ 1.22*</p>
<p>Set the TLS hostname. See nbd_set_tls_hostname(3).</p>
<p>tls-priority=&quot;PRIORITY&quot; *Non-standard, libnbd ≥ 1.24*</p>
<p>Override the TLS priority string. See nbd_set_tls_priority(3). This is not allowed by default - see next section.</p>
<p>tls-psk-file=PSKFILE *Non-standard*</p>
<p>Set the PSK file. See nbd_set_tls_psk_file(3). Note this is not allowed by default - see next section.</p>
<p>tls-username=&quot;USER&quot; *Non-standard, libnbd ≥ 1.24*</p>
<p>Override the username from the authority part of the URI.</p>
<p>For SSH transport, this specifies the TLS username for connecting to the NBD server, but the user in the authority field is used for the SSH connection.</p>
<p>tls-verify-peer=false Do not verify the server certificate. See nbd_set_tls_verify_peer(3). The default is &quot;true&quot;.</p>
<p>Disabling URI features For security reasons you might want to disable certain URI features. Pre-filtering URIs is error-prone and should not be attempted. Instead use the libnbd APIs below to control what can appear in URIs. Note you must call these functions on the same handle before calling nbd_connect_uri(3) or nbd_aio_connect_uri(3).</p>
<p>TCP, Unix domain socket, &quot;AF_VSOCK&quot; or SSH transports Default: all allowed</p>
<p>To select which transports are allowed call nbd_set_uri_allow_transports(3).</p>
<p>TLS Default: both non-TLS and TLS connections allowed</p>
<p>To force TLS off or on in URIs call nbd_set_uri_allow_tls(3).</p>
<p>TLS priority Default: denied</p>
<p>To allow the TLS priority to be set in URIs call nbd_set_uri_allow_tls_priority(3).</p>
<p>Connect to Unix domain socket in the local filesystem Default: allowed</p>
<p>To prevent this you must disable the &quot;+unix&quot; transport using nbd_set_uri_allow_transports(3).</p>
<p>Read from local files Default: denied</p>
<p>To allow URIs to contain references to local files (eg. for parameters like &quot;tls-psk-file&quot;) call nbd_set_uri_allow_local_file(3).</p>
<p>Optional features This call will fail if libnbd was not compiled with libxml2; you can test whether this is the case with nbd_supports_uri(3).</p>
<p>Support for URIs that require TLS will fail if libnbd was not compiled with gnutls; you can test whether this is the case with nbd_supports_tls(3).</p>
<p>Constructing a URI from an existing connection See nbd_get_uri(3).</p>
<p>See if a string is an NBD URI See nbd_is_uri(3).</p>
<p>Differences from qemu and glib parsing of NBD URIs <a href="/docs/linux/man/1-qemu/">qemu</a>(1) also supports NBD URIs and has a separate URI parser. In qemu ≤ 9.0 this was done using their own parser. In qemu ≥ 9.1 this is done using glib &quot;g_uri&quot; functions. The current (glib-based) parser does not parse the export name part of the URI in exactly the same way as libnbd, which may cause URIs to work in libnbd but not in qemu or *vice versa*. Only URIs using exportnames should be affected. For details see &lt;https://gitlab.com/qemu-project/qemu/-/issues/2584&gt;.</p>
<p>Limitations on vsock port numbers The <a href="/docs/linux/man/7-vsock/">vsock</a>(7) protocol allows 32 bit unsigned ports, reserving ports 0, 1 and 2 for special purposes. In Linux, ports &lt; 1024 are reserved for privileged processes.</p>
<p>libxml2 (used to parse the URI) imposes additional restrictions. libxml2 &lt; 2.9 limited port numbers to 99,999,999. libxml2 ≥ 2.9 limits port numbers to ≤ 0x7fff_ffff (31 bits).</p>
<p>libnbd ≥ 1.24 allows you to override the port field by adding &quot;?nbd-port=PORT&quot; to the URI, allowing you to use any vsock port number.</p>

<p><i>val connect_unix</i> : <b>t -&gt; string -&gt; unit</b></p>

<p><b>NBD.connect_unix t unixsocket</b></p>
<p>connect to NBD server over a Unix domain socket</p>
<p>Connect (synchronously) over the named Unix domain socket (&quot;unixsocket&quot;) to an NBD server running on the same machine.</p>
<p>This call returns when the connection has been made. By default, this proceeds all the way to transmission phase, but nbd_set_opt_mode(3) can be used for manual control over option negotiation performed before transmission phase.</p>

<p><i>val connect_vsock</i> : <b>t -&gt; int64 -&gt; int64 -&gt; unit</b></p>

<p><b>NBD.connect_vsock t cid port</b></p>
<p>connect to NBD server over AF_VSOCK protocol</p>
<p>Connect (synchronously) over the &quot;AF_VSOCK&quot; protocol from a virtual machine to an NBD server, usually running on the host. The &quot;cid&quot; and &quot;port&quot; parameters specify the server address. Usually &quot;cid&quot; should be 2 (to connect to the host), and &quot;port&quot; might be 10809 or another port number assigned to you by the host administrator.</p>
<p>Not all systems support &quot;AF_VSOCK&quot;; to determine if libnbd was built on a system with vsock support, see nbd_supports_vsock(3).</p>
<p>This call returns when the connection has been made. By default, this proceeds all the way to transmission phase, but nbd_set_opt_mode(3) can be used for manual control over option negotiation performed before transmission phase.</p>

<p><i>val connect_tcp</i> : <b>t -&gt; string -&gt; string -&gt; unit</b></p>

<p><b>NBD.connect_tcp t hostname port</b></p>
<p>connect to NBD server over a TCP port</p>
<p>Connect (synchronously) to the NBD server listening on &quot;hostname:port&quot;. The &quot;port&quot; may be a port name such as &quot;nbd&quot;, or it may be a port number as a string such as &quot;10809&quot;.</p>
<p>This call returns when the connection has been made. By default, this proceeds all the way to transmission phase, but nbd_set_opt_mode(3) can be used for manual control over option negotiation performed before transmission phase.</p>

<p><i>val connect_socket</i> : <b>t -&gt; Unix.file_descr -&gt; unit</b></p>

<p><b>NBD.connect_socket t sock</b></p>
<p>connect directly to a connected socket</p>
<p>Pass a connected socket &quot;sock&quot; through which libnbd will talk to the NBD server.</p>
<p>The caller is responsible for creating and connecting this socket by some method, before passing it to libnbd.</p>
<p>If this call returns without error then socket ownership is passed to libnbd. Libnbd will close the socket when the handle is closed. The caller must not use the socket in any way.</p>
<p>This call returns when the connection has been made. By default, this proceeds all the way to transmission phase, but nbd_set_opt_mode(3) can be used for manual control over option negotiation performed before transmission phase.</p>

<p><i>val connect_command</i> : <b>t -&gt; string list -&gt; unit</b></p>

<p><b>NBD.connect_command t argv</b></p>
<p>connect to NBD server command</p>
<p>Run the command as a subprocess and connect to it over stdin/stdout. This is for use with NBD servers which can behave like inetd clients, such as <a href="/docs/linux/man/1-nbdkit/">nbdkit</a>(1) using the *-s*/*--single* flag, and <a href="/docs/linux/man/1-nbd-server/">nbd-server</a>(1) with port number set to 0.</p>
<p>To run qemu-nbd(1), use nbd_connect_systemd_socket_activation(3) instead.</p>
<p>Subprocess Libnbd will fork the &quot;argv&quot; command and pass the NBD socket to it using file descriptors 0 and 1 (stdin/stdout):</p>
<p>┌─────────┬─────────┐ ┌────────────────┐ │ program │ libnbd │ │ NBD server │ │ │ │ │ (argv) │ │ │ socket ╍╍╍╍╍╍╍╍▶ stdin/stdout │ └─────────┴─────────┘ └────────────────┘</p>
<p>When the NBD handle is closed the server subprocess is killed.</p>
<p>This call returns when the connection has been made. By default, this proceeds all the way to transmission phase, but nbd_set_opt_mode(3) can be used for manual control over option negotiation performed before transmission phase.</p>

<p><i>val connect_systemd_socket_activation</i> : <b>t -&gt; string list -&gt; unit</b></p>

<p><b>NBD.connect_systemd_socket_activation t argv</b></p>
<p>connect using systemd socket activation</p>
<p>Run the command as a subprocess and connect to it using systemd socket activation.</p>
<p>This is especially useful for running qemu-nbd(1) as a subprocess of libnbd, for example to use it to open qcow2 files.</p>
<p>To run nbdkit as a subprocess, this function can be used, or nbd_connect_command(3).</p>
<p>To run <a href="/docs/linux/man/1-nbd-server/">nbd-server</a>(1) as a subprocess, this function cannot be used, you must use nbd_connect_command(3).</p>
<p>Socket activation Libnbd will fork the &quot;argv&quot; command and pass an NBD socket to it using special &quot;LISTEN_*&quot; environment variables (as defined by the systemd socket activation protocol).</p>
<p>┌─────────┬─────────┐ ┌───────────────┐ │ program │ libnbd │ │ qemu-nbd or │ │ │ │ │ other server │ │ │ socket ╍╍╍╍╍╍╍╍▶ │ └─────────┴─────────┘ └───────────────┘</p>
<p>When the NBD handle is closed the server subprocess is killed.</p>
<p>Socket name The socket activation protocol lets you optionally give the socket a name. If used, the name is passed to the NBD server using the &quot;LISTEN_FDNAMES&quot; environment variable. To provide a socket name, call nbd_set_socket_activation_name(3) before calling the connect function.</p>
<p>This call returns when the connection has been made. By default, this proceeds all the way to transmission phase, but nbd_set_opt_mode(3) can be used for manual control over option negotiation performed before transmission phase.</p>

<p><i>val set_socket_activation_name</i> : <b>t -&gt; string -&gt; unit</b></p>

<p><b>NBD.set_socket_activation_name t socket_name</b></p>
<p>set the socket activation name</p>
<p>When running an NBD server using nbd_connect_systemd_socket_activation(3) you can optionally name the socket. Call this function before connecting to the server.</p>
<p>Some servers such as <a href="/docs/linux/man/1-qemu-storage-daemon/">qemu-storage-daemon</a>(1) can use this information to associate the socket with a name used on the command line, but most servers will ignore it. The name is passed through the &quot;LISTEN_FDNAMES&quot; environment variable.</p>
<p>The parameter &quot;socket_name&quot; can be a short alphanumeric string. If it is set to the empty string (also the default when the handle is created) then the name &quot;unknown&quot; will be seen by the server.</p>

<p><i>val get_socket_activation_name</i> : <b>t -&gt; string</b></p>

<p><b>NBD.get_socket_activation_name t</b></p>
<p>get the socket activation name</p>
<p>Return the socket name used when you call nbd_connect_systemd_socket_activation(3) on the same handle. By default this will return the empty string meaning that the server will see the name &quot;unknown&quot;.</p>

<p><i>val is_read_only</i> : <b>t -&gt; bool</b></p>

<p><b>NBD.is_read_only t</b></p>
<p>is the NBD export read-only?</p>
<p>Returns true if the NBD export is read-only; writes and write-like operations will fail.</p>
<p>This call does not block, because it returns data that is saved in the handle from the NBD protocol handshake.</p>

<p><i>val can_flush</i> : <b>t -&gt; bool</b></p>

<p><b>NBD.can_flush t</b></p>
<p>does the server support the flush command?</p>
<p>Returns true if the server supports the flush command (see nbd_flush(3), nbd_aio_flush(3)). Returns false if the server does not.</p>
<p>This call does not block, because it returns data that is saved in the handle from the NBD protocol handshake.</p>

<p><i>val can_fua</i> : <b>t -&gt; bool</b></p>

<p><b>NBD.can_fua t</b></p>
<p>does the server support the FUA flag?</p>
<p>Returns true if the server supports the FUA flag on certain commands (see nbd_pwrite(3)).</p>
<p>This call does not block, because it returns data that is saved in the handle from the NBD protocol handshake.</p>

<p><i>val is_rotational</i> : <b>t -&gt; bool</b></p>

<p><b>NBD.is_rotational t</b></p>
<p>is the NBD disk rotational (like a disk)?</p>
<p>Returns true if the disk exposed over NBD is rotational (like a traditional floppy or hard disk). Returns false if the disk has no penalty for random access (like an SSD or RAM disk).</p>
<p>This call does not block, because it returns data that is saved in the handle from the NBD protocol handshake.</p>

<p><i>val can_trim</i> : <b>t -&gt; bool</b></p>

<p><b>NBD.can_trim t</b></p>
<p>does the server support the trim command?</p>
<p>Returns true if the server supports the trim command (see nbd_trim(3), nbd_aio_trim(3)). Returns false if the server does not.</p>
<p>This call does not block, because it returns data that is saved in the handle from the NBD protocol handshake.</p>

<p><i>val can_zero</i> : <b>t -&gt; bool</b></p>

<p><b>NBD.can_zero t</b></p>
<p>does the server support the zero command?</p>
<p>Returns true if the server supports the zero command (see nbd_zero(3), nbd_aio_zero(3)). Returns false if the server does not.</p>
<p>This call does not block, because it returns data that is saved in the handle from the NBD protocol handshake.</p>

<p><i>val can_fast_zero</i> : <b>t -&gt; bool</b></p>

<p><b>NBD.can_fast_zero t</b></p>
<p>does the server support the fast zero flag?</p>
<p>Returns true if the server supports the use of the &quot;LIBNBD_CMD_FLAG_FAST_ZERO&quot; flag to the zero command (see nbd_zero(3), nbd_aio_zero(3)). Returns false if the server does not.</p>
<p>Note that using the fast zero flag does not speed up a successful write zeroes request. Rather, it exists to speed up the failure case: a server that lacks fast zeroing but supports this flag will fail fast without modifying the disk, as a way to let you decide whether retrying with known-slow zeroing is still worth the effort.</p>
<p>This call does not block, because it returns data that is saved in the handle from the NBD protocol handshake.</p>

<p><i>val can_block_status_payload</i> : <b>t -&gt; bool</b></p>

<p><b>NBD.can_block_status_payload t</b></p>
<p>does the server support the block status payload flag?</p>
<p>Returns true if the server supports the use of the &quot;LIBNBD_CMD_FLAG_PAYLOAD_LEN&quot; flag to allow filtering of the block status command (see nbd_block_status_filter(3)). Returns false if the server does not. Note that this will never return true if nbd_get_extended_headers_negotiated(3) is false.</p>
<p>This call does not block, because it returns data that is saved in the handle from the NBD protocol handshake.</p>

<p><i>val can_df</i> : <b>t -&gt; bool</b></p>

<p><b>NBD.can_df t</b></p>
<p>does the server support the don't fragment flag to pread?</p>
<p>Returns true if the server supports structured reads with an ability to request a non-fragmented read (see nbd_pread_structured(3), nbd_aio_pread_structured(3)). Returns false if the server either lacks structured reads or if it does not support a non-fragmented read request.</p>
<p>This call does not block, because it returns data that is saved in the handle from the NBD protocol handshake.</p>

<p><i>val can_multi_conn</i> : <b>t -&gt; bool</b></p>

<p><b>NBD.can_multi_conn t</b></p>
<p>does the server support multi-conn?</p>
<p>Returns true if the server supports multi-conn. Returns false if the server does not.</p>
<p>It is not safe to open multiple handles connecting to the same server if you will write to the server and the server does not advertise multi-conn support. The safe way to check for this is to open one connection, check this flag is true, then open further connections as required.</p>
<p>This call does not block, because it returns data that is saved in the handle from the NBD protocol handshake.</p>

<p><i>val can_cache</i> : <b>t -&gt; bool</b></p>

<p><b>NBD.can_cache t</b></p>
<p>does the server support the cache command?</p>
<p>Returns true if the server supports the cache command (see nbd_cache(3), nbd_aio_cache(3)). Returns false if the server does not.</p>
<p>This call does not block, because it returns data that is saved in the handle from the NBD protocol handshake.</p>

<p><i>val can_meta_context</i> : <b>t -&gt; string -&gt; bool</b></p>

<p><b>NBD.can_meta_context t metacontext</b></p>
<p>does the server support a specific meta context?</p>
<p>Returns true if the server supports the given meta context (see nbd_add_meta_context(3)). Returns false if the server does not. It is possible for this command to fail if meta contexts were requested but there is a missing or failed attempt at NBD_OPT_SET_META_CONTEXT during option negotiation.</p>
<p>If the server supports block status filtering (see nbd_can_block_status_payload(3), this function must return true for any filter name passed to nbd_block_status_filter(3).</p>
<p>The single parameter is the name of the metadata context, for example &quot;LIBNBD_CONTEXT_BASE_ALLOCATION&quot;. &lt;libnbd.h&gt; includes defined constants for well-known namespace contexts beginning with &quot;LIBNBD_CONTEXT_&quot;, but you are free to pass in other contexts.</p>
<p>This call does not block, because it returns data that is saved in the handle from the NBD protocol handshake.</p>

<p><i>val get_protocol</i> : <b>t -&gt; string</b></p>

<p><b>NBD.get_protocol t</b></p>
<p>return the NBD protocol variant</p>
<p>Return the NBD protocol variant in use on the connection. At the moment this returns one of the strings &quot;oldstyle&quot;, &quot;newstyle&quot; or &quot;newstyle-fixed&quot;. Other strings might be returned in the future. Most modern NBD servers use &quot;newstyle-fixed&quot;.</p>
<p>This call does not block, because it returns data that is saved in the handle from the NBD protocol handshake.</p>

<p><i>val get_size</i> : <b>t -&gt; int64</b></p>

<p><b>NBD.get_size t</b></p>
<p>return the export size</p>
<p>Returns the size in bytes of the NBD export.</p>
<p>Note that this call fails with &quot;EOVERFLOW&quot; for an unlikely server that advertises a size which cannot fit in a 64-bit signed integer.</p>
<p><a href="/docs/linux/man/1-nbdinfo/">nbdinfo</a>(1) *--size* option is a way to access this API from shell scripts.</p>
<p>This call does not block, because it returns data that is saved in the handle from the NBD protocol handshake.</p>

<p><i>val get_block_size</i> : <b>t -&gt; SIZE.t -&gt; int64</b></p>

<p><b>NBD.get_block_size t size_type</b></p>
<p>return a specific server block size constraint</p>
<p>Returns a specific block size constraint advertised by the server. If zero is returned it means the server did not advertise a constraint.</p>
<p>Constraints are hints. Servers differ in their behaviour as to whether they enforce constraints or not.</p>
<p>The &quot;size_type&quot; parameter selects which constraint to read. It can be one of:</p>
<p>&quot;LIBNBD_SIZE_MINIMUM&quot; = 0 If non-zero, this will be a power of 2 between 1 and 64k; any client request that is not aligned in length or offset to this size is likely to fail with &quot;EINVAL&quot;. The image size will generally also be a multiple of this value (if not, the final few bytes are inaccessible while obeying alignment constraints).</p>
<p>If zero (meaning no information was returned by the server), it is safest to assume a minimum block size of 512, although many servers support a minimum block size of 1.</p>
<p>If the server provides a constraint, then libnbd defaults to honoring that constraint client-side unless &quot;LIBNBD_STRICT_ALIGN&quot; is cleared in nbd_set_strict_mode(3).</p>
<p>&quot;LIBNBD_SIZE_PREFERRED&quot; = 1 If non-zero, this is a power of 2 representing the preferred size for efficient I/O. Smaller requests may incur overhead such as read-modify-write cycles that will not be present when using I/O that is a multiple of this value. This value may be larger than the size of the export.</p>
<p>If zero (meaning no information was returned by the server), using 4k as a preferred block size tends to give decent performance.</p>
<p>&quot;LIBNBD_SIZE_MAXIMUM&quot; = 2 If non-zero, this represents the maximum length that the server is willing to handle during nbd_pread(3) or nbd_pwrite(3). Other functions like nbd_zero(3) may still be able to use larger sizes. Note that this function returns what the server advertised, but libnbd itself imposes a maximum of 64M.</p>
<p>If zero (meaning no information was returned by the server), some NBD servers will abruptly disconnect if a transaction sends or receives more than 32M of data.</p>
<p>&quot;LIBNBD_SIZE_PAYLOAD&quot; = 3 This value is not advertised by the server, but rather represents the maximum outgoing payload size for a given connection that libnbd will enforce unless &quot;LIBNBD_STRICT_PAYLOAD&quot; is cleared in nbd_set_strict_mode(3). It is always non-zero: never smaller than 1M, never larger than 64M, and matches &quot;LIBNBD_SIZE_MAXIMUM&quot; when possible.</p>
<p>Future NBD extensions may result in additional &quot;size_type&quot; values. Note that by default, libnbd requests all available block sizes, but that a server may differ in what sizes it chooses to report if nbd_set_request_block_size(3) alters whether the client requests sizes.</p>
<p>This call does not block, because it returns data that is saved in the handle from the NBD protocol handshake.</p>

<p><i>val pread</i> : <b>?flags:CMD_FLAG.t list -&gt; t -&gt; bytes -&gt; int64 -&gt; unit</b></p>

<p><b>NBD.pread t ?flags buf offset</b></p>
<p>read from the NBD server</p>
<p>Issue a read command to the NBD server for the range starting at &quot;offset&quot; and ending at &quot;offset&quot; + &quot;count&quot; - 1. NBD can only read all or nothing using this call. The call returns when the data has been read fully into &quot;buf&quot; or there is an error. See also nbd_pread_structured(3), if finer visibility is required into the server's replies, or if you want to use &quot;LIBNBD_CMD_FLAG_DF&quot;.</p>
<p>Note that libnbd currently enforces a maximum read buffer of 64MiB, even if the server would permit a larger buffer in a single transaction; attempts to exceed this will result in an &quot;ERANGE&quot; error. The server may enforce a smaller limit, which can be learned with nbd_get_block_size(3).</p>
<p>The &quot;flags&quot; parameter must be 0 for now (it exists for future NBD protocol extensions).</p>
<p>Note that if this command fails, and nbd_get_pread_initialize(3) returns true, then libnbd sanitized &quot;buf&quot;, but it is unspecified whether the contents of &quot;buf&quot; will read as zero or as partial results from the server. If nbd_get_pread_initialize(3) returns false, then libnbd did not sanitize &quot;buf&quot;, and the contents are undefined on failure.</p>
<p>By default, libnbd will reject attempts to use this function with parameters that are likely to result in server failure, such as requesting an unknown command flag. The nbd_set_strict_mode(3) function can be used to alter which scenarios should await a server reply rather than failing fast.</p>

<p><i>val pread_structured</i> : <b>?flags:CMD_FLAG.t list -&gt;</b> <b>t -&gt;</b> <b>bytes -&gt; int64 -&gt; (bytes -&gt; int64 -&gt; int -&gt; int Stdlib.ref -&gt; int) -&gt; unit</b></p>

<p><b>NBD.pread_structured t ?flags buf offset chunk</b></p>
<p>read from the NBD server</p>
<p>Issue a read command to the NBD server for the range starting at &quot;offset&quot; and ending at &quot;offset&quot; + &quot;count&quot; - 1. The server's response may be subdivided into chunks which may arrive out of order before reassembly into the original buffer; the &quot;chunk&quot; callback is used for notification after each chunk arrives, and may perform additional sanity checking on the server's reply. The callback cannot call &quot;nbd_*&quot; APIs on the same handle since it holds the handle lock and will cause a deadlock. If the callback returns -1, and no earlier error has been detected, then the overall read command will fail with any non-zero value stored into the callback's &quot;error&quot; parameter (with a default of &quot;EPROTO&quot;); but any further chunks will still invoke the callback.</p>
<p>The &quot;chunk&quot; function is called once per chunk of data received, with the &quot;user_data&quot; passed to this function. The &quot;subbuf&quot; and &quot;count&quot; parameters represent the subset of the original buffer which has just been populated by results from the server (in C, &quot;subbuf&quot; always points within the original &quot;buf&quot;; but this guarantee may not extend to other language bindings). The &quot;offset&quot; parameter represents the absolute offset at which &quot;subbuf&quot; begins within the image (note that this is not the relative offset of &quot;subbuf&quot; within the original buffer &quot;buf&quot;). Changes to &quot;error&quot; on output are ignored unless the callback fails. The input meaning of the &quot;error&quot; parameter is controlled by the &quot;status&quot; parameter, which is one of</p>
<p>&quot;LIBNBD_READ_DATA&quot; = 1 &quot;subbuf&quot; was populated with &quot;count&quot; bytes of data. On input, &quot;error&quot; contains the errno value of any earlier detected error, or zero.</p>
<p>&quot;LIBNBD_READ_HOLE&quot; = 2 &quot;subbuf&quot; represents a hole, and contains &quot;count&quot; NUL bytes. On input, &quot;error&quot; contains the errno value of any earlier detected error, or zero.</p>
<p>&quot;LIBNBD_READ_ERROR&quot; = 3 &quot;count&quot; is 0, so &quot;subbuf&quot; is unusable. On input, &quot;error&quot; contains the errno value reported by the server as occurring while reading that &quot;offset&quot;, regardless if any earlier error has been detected.</p>
<p>Future NBD extensions may permit other values for &quot;status&quot;, but those will not be returned to a client that has not opted in to requesting such extensions. If the server is non-compliant, it is possible for the &quot;chunk&quot; function to be called more times than you expect or with &quot;count&quot; 0 for &quot;LIBNBD_READ_DATA&quot; or &quot;LIBNBD_READ_HOLE&quot;. It is also possible that the &quot;chunk&quot; function is not called at all (in particular, &quot;LIBNBD_READ_ERROR&quot; is used only when an error is associated with a particular offset, and not when the server reports a generic error), but you are guaranteed that the callback was called at least once if the overall read succeeds. Libnbd does not validate that the server obeyed the requirement that a read call must not have overlapping chunks and must not succeed without enough chunks to cover the entire request.</p>
<p>Note that libnbd currently enforces a maximum read buffer of 64MiB, even if the server would permit a larger buffer in a single transaction; attempts to exceed this will result in an &quot;ERANGE&quot; error. The server may enforce a smaller limit, which can be learned with nbd_get_block_size(3).</p>
<p>The &quot;flags&quot; parameter may be 0 for no flags, or may contain &quot;LIBNBD_CMD_FLAG_DF&quot; meaning that the server should not reply with more than one fragment (if that is supported - some servers cannot do this, see nbd_can_df(3)). Libnbd does not validate that the server actually obeys the flag.</p>
<p>Note that if this command fails, and nbd_get_pread_initialize(3) returns true, then libnbd sanitized &quot;buf&quot;, but it is unspecified whether the contents of &quot;buf&quot; will read as zero or as partial results from the server. If nbd_get_pread_initialize(3) returns false, then libnbd did not sanitize &quot;buf&quot;, and the contents are undefined on failure.</p>
<p>By default, libnbd will reject attempts to use this function with parameters that are likely to result in server failure, such as requesting an unknown command flag. The nbd_set_strict_mode(3) function can be used to alter which scenarios should await a server reply rather than failing fast.</p>

<p><i>val pwrite</i> : <b>?flags:CMD_FLAG.t list -&gt; t -&gt; bytes -&gt; int64 -&gt; unit</b></p>

<p><b>NBD.pwrite t ?flags buf offset</b></p>
<p>write to the NBD server</p>
<p>Issue a write command to the NBD server, writing the data in &quot;buf&quot; to the range starting at &quot;offset&quot; and ending at &quot;offset&quot; + &quot;count&quot; - 1. NBD can only write all or nothing using this call. The call returns when the command has been acknowledged by the server, or there is an error. Note this will generally return an error if nbd_is_read_only(3) is true.</p>
<p>Note that libnbd defaults to enforcing a maximum write buffer of the lesser of 64MiB or any maximum payload size advertised by the server; attempts to exceed this will generally result in a client-side &quot;ERANGE&quot; error, rather than a server-side disconnection. The actual limit can be learned with nbd_get_block_size(3).</p>
<p>The &quot;flags&quot; parameter may be 0 for no flags, or may contain &quot;LIBNBD_CMD_FLAG_FUA&quot; meaning that the server should not return until the data has been committed to permanent storage (if that is supported - some servers cannot do this, see nbd_can_fua(3)). For convenience, unless nbd_set_strict_flags(3) was used to disable &quot;LIBNBD_STRICT_AUTO_FLAG&quot;, libnbd ignores the presence or absence of the flag &quot;LIBNBD_CMD_FLAG_PAYLOAD_LEN&quot; in &quot;flags&quot;, while correctly using the flag over the wire according to whether extended headers were negotiated.</p>
<p>By default, libnbd will reject attempts to use this function with parameters that are likely to result in server failure, such as requesting an unknown command flag. The nbd_set_strict_mode(3) function can be used to alter which scenarios should await a server reply rather than failing fast.</p>

<p><i>val shutdown</i> : <b>?flags:SHUTDOWN.t list -&gt; t -&gt; unit</b></p>

<p><b>NBD.shutdown t ?flags</b></p>
<p>disconnect from the NBD server</p>
<p>Issue the disconnect command to the NBD server. This is a nice way to tell the server we are going away, but from the client's point of view has no advantage over abruptly closing the connection (see nbd_close(3)).</p>
<p>This function works whether or not the handle is ready for transmission of commands. If more fine-grained control is needed, see nbd_aio_opt_abort(3) and nbd_aio_disconnect(3).</p>
<p>The &quot;flags&quot; argument is a bitmask, including zero or more of the following shutdown flags:</p>
<p>&quot;LIBNBD_SHUTDOWN_ABANDON_PENDING&quot; = 0x10000 If there are any pending requests which have not yet been sent to the server (see nbd_aio_in_flight(3)), abandon them without sending them to the server, rather than the usual practice of issuing those commands before informing the server of the intent to disconnect.</p>
<p>For convenience, the constant &quot;LIBNBD_SHUTDOWN_MASK&quot; is available to describe all shutdown flags recognized by this build of libnbd. A future version of the library may add new flags.</p>

<p><i>val flush</i> : <b>?flags:CMD_FLAG.t list -&gt; t -&gt; unit</b></p>

<p><b>NBD.flush t ?flags</b></p>
<p>send flush command to the NBD server</p>
<p>Issue the flush command to the NBD server. The function should return when all write commands which have completed have been committed to permanent storage on the server. Note this will generally return an error if nbd_can_flush(3) is false.</p>
<p>The &quot;flags&quot; parameter must be 0 for now (it exists for future NBD protocol extensions).</p>
<p>By default, libnbd will reject attempts to use this function with parameters that are likely to result in server failure, such as requesting an unknown command flag. The nbd_set_strict_mode(3) function can be used to alter which scenarios should await a server reply rather than failing fast.</p>

<p><i>val trim</i> : <b>?flags:CMD_FLAG.t list -&gt; t -&gt; int64 -&gt; int64 -&gt; unit</b></p>

<p><b>NBD.trim t ?flags count offset</b></p>
<p>send trim command to the NBD server</p>
<p>Issue a trim command to the NBD server, which if supported by the server causes a hole to be punched in the backing store starting at &quot;offset&quot; and ending at &quot;offset&quot; + &quot;count&quot; - 1. The call returns when the command has been acknowledged by the server, or there is an error. Note this will generally return an error if nbd_can_trim(3) is false or nbd_is_read_only(3) is true.</p>
<p>Note that not all servers can support a &quot;count&quot; of 4GiB or larger; nbd_get_extended_headers_negotiated(3) indicates which servers will parse a request larger than 32 bits. The NBD protocol does not yet have a way for a client to learn if the server will enforce an even smaller maximum trim size, although a future extension may add a constraint visible in nbd_get_block_size(3).</p>
<p>The &quot;flags&quot; parameter may be 0 for no flags, or may contain &quot;LIBNBD_CMD_FLAG_FUA&quot; meaning that the server should not return until the data has been committed to permanent storage (if that is supported - some servers cannot do this, see nbd_can_fua(3)).</p>
<p>By default, libnbd will reject attempts to use this function with parameters that are likely to result in server failure, such as requesting an unknown command flag. The nbd_set_strict_mode(3) function can be used to alter which scenarios should await a server reply rather than failing fast.</p>

<p><i>val cache</i> : <b>?flags:CMD_FLAG.t list -&gt; t -&gt; int64 -&gt; int64 -&gt; unit</b></p>

<p><b>NBD.cache t ?flags count offset</b></p>
<p>send cache (prefetch) command to the NBD server</p>
<p>Issue the cache (prefetch) command to the NBD server, which if supported by the server causes data to be prefetched into faster storage by the server, speeding up a subsequent nbd_pread(3) call. The server can also silently ignore this command. Note this will generally return an error if nbd_can_cache(3) is false.</p>
<p>Note that not all servers can support a &quot;count&quot; of 4GiB or larger; nbd_get_extended_headers_negotiated(3) indicates which servers will parse a request larger than 32 bits. The NBD protocol does not yet have a way for a client to learn if the server will enforce an even smaller maximum cache size, although a future extension may add a constraint visible in nbd_get_block_size(3).</p>
<p>The &quot;flags&quot; parameter must be 0 for now (it exists for future NBD protocol extensions).</p>
<p>By default, libnbd will reject attempts to use this function with parameters that are likely to result in server failure, such as requesting an unknown command flag. The nbd_set_strict_mode(3) function can be used to alter which scenarios should await a server reply rather than failing fast.</p>

<p><i>val zero</i> : <b>?flags:CMD_FLAG.t list -&gt; t -&gt; int64 -&gt; int64 -&gt; unit</b></p>

<p><b>NBD.zero t ?flags count offset</b></p>
<p>send write zeroes command to the NBD server</p>
<p>Issue a write zeroes command to the NBD server, which if supported by the server causes a zeroes to be written efficiently starting at &quot;offset&quot; and ending at &quot;offset&quot;</p>
<p>-&quot;count&quot; - 1. The call returns when the command has been acknowledged by the server, or there is an error. Note this will generally return an error if nbd_can_zero(3) is false or nbd_is_read_only(3) is true.</p>
<p>Note that not all servers can support a &quot;count&quot; of 4GiB or larger; nbd_get_extended_headers_negotiated(3) indicates which servers will parse a request larger than 32 bits. The NBD protocol does not yet have a way for a client to learn if the server will enforce an even smaller maximum zero size, although a future extension may add a constraint visible in nbd_get_block_size(3). Also, some servers may permit a larger zero request only when the &quot;LIBNBD_CMD_FLAG_FAST_ZERO&quot; is in use.</p>
<p>The &quot;flags&quot; parameter may be 0 for no flags, or may contain &quot;LIBNBD_CMD_FLAG_FUA&quot; meaning that the server should not return until the data has been committed to permanent storage (if that is supported - some servers cannot do this, see nbd_can_fua(3)), &quot;LIBNBD_CMD_FLAG_NO_HOLE&quot; meaning that the server should favor writing actual allocated zeroes over punching a hole, and/or &quot;LIBNBD_CMD_FLAG_FAST_ZERO&quot; meaning that the server must fail quickly if writing zeroes is no faster than a normal write (if that is supported - some servers cannot do this, see nbd_can_fast_zero(3)).</p>
<p>By default, libnbd will reject attempts to use this function with parameters that are likely to result in server failure, such as requesting an unknown command flag. The nbd_set_strict_mode(3) function can be used to alter which scenarios should await a server reply rather than failing fast.</p>

<p><i>val block_status</i> : <b>?flags:CMD_FLAG.t list -&gt;</b> <b>t -&gt;</b> <b>int64 -&gt;</b> <b>int64 -&gt; (string -&gt; int64 -&gt; int64 array -&gt; int Stdlib.ref -&gt; int) -&gt; unit</b></p>

<p><b>NBD.block_status t ?flags count offset extent</b></p>
<p>send block status command, with 32-bit callback</p>
<p>Issue the block status command to the NBD server. If supported by the server, this causes metadata context information about blocks beginning from the specified offset to be returned. The &quot;count&quot; parameter is a hint: the server may choose to return less status, or the final block may extend beyond the requested range. If multiple contexts are supported, the number of blocks and cumulative length of those blocks need not be identical between contexts.</p>
<p>Note that not all servers can support a &quot;count&quot; of 4GiB or larger; nbd_get_extended_headers_negotiated(3) indicates which servers will parse a request larger than 32 bits. The NBD protocol does not yet have a way for a client to learn if the server will enforce an even smaller maximum block status size, although a future extension may add a constraint visible in nbd_get_block_size(3). Furthermore, this function is inherently limited to 32-bit values. If the server replies with a larger extent, the length of that extent will be truncated to just below 32 bits and any further extents from the server will be ignored. If the server replies with a status value larger than 32 bits (only possible when extended headers are in use), the callback function will be passed an &quot;EOVERFLOW&quot; error. To get the full extent information from a server that supports 64-bit extents, you must use nbd_block_status_64(3).</p>
<p>Depending on which metadata contexts were enabled before connecting (see nbd_add_meta_context(3)) and which are supported by the server (see nbd_can_meta_context(3)) this call returns information about extents by calling back to the &quot;extent&quot; function. The callback cannot call &quot;nbd_*&quot; APIs on the same handle since it holds the handle lock and will cause a deadlock. If the callback returns -1, and no earlier error has been detected, then the overall block status command will fail with any non-zero value stored into the callback's &quot;error&quot; parameter (with a default of &quot;EPROTO&quot;); but any further contexts will still invoke the callback.</p>
<p>The &quot;extent&quot; function is called once per type of metadata available, with the &quot;user_data&quot; passed to this function. The &quot;metacontext&quot; parameter is a string such as &quot;base:allocation&quot;. The &quot;entries&quot; array is an array of pairs of integers with the first entry in each pair being the length (in bytes) of the block and the second entry being a status/flags field which is specific to the metadata context. The number of pairs passed to the function is &quot;nr_entries/2&quot;. The NBD protocol document in the section about &quot;NBD_REPLY_TYPE_BLOCK_STATUS&quot; describes the meaning of this array; for contexts known to libnbd, &lt;libnbd.h&gt; contains constants beginning with &quot;LIBNBD_STATE_&quot; that may help decipher the values. On entry to the callback, the &quot;error&quot; parameter contains the errno value of any previously detected error, but even if an earlier error was detected, the current &quot;metacontext&quot; and &quot;entries&quot; are valid.</p>
<p>It is possible for the extent function to be called more times than you expect (if the server is buggy), so always check the &quot;metacontext&quot; field to ensure you are receiving the data you expect. It is also possible that the extent function is not called at all, even for metadata contexts that you requested. This indicates either that the server doesn't support the context or for some other reason cannot return the data.</p>
<p>The &quot;flags&quot; parameter may be 0 for no flags, or may contain &quot;LIBNBD_CMD_FLAG_REQ_ONE&quot; meaning that the server should return only one extent per metadata context where that extent does not exceed &quot;count&quot; bytes; however, libnbd does not validate that the server obeyed the flag.</p>
<p>By default, libnbd will reject attempts to use this function with parameters that are likely to result in server failure, such as requesting an unknown command flag. The nbd_set_strict_mode(3) function can be used to alter which scenarios should await a server reply rather than failing fast.</p>

<p><i>val block_status_64</i> : <b>?flags:CMD_FLAG.t list -&gt;</b> <b>t -&gt;</b> <b>int64 -&gt;</b> <b>int64 -&gt;</b> <b>(string -&gt; int64 -&gt; extent array -&gt; int Stdlib.ref -&gt; int) -&gt; unit</b></p>

<p><b>NBD.block_status_64 t ?flags count offset extent64</b></p>
<p>send block status command, with 64-bit callback</p>
<p>Issue the block status command to the NBD server. If supported by the server, this causes metadata context information about blocks beginning from the specified offset to be returned. The &quot;count&quot; parameter is a hint: the server may choose to return less status, or the final block may extend beyond the requested range. When multiple contexts are supported, the number of blocks and cumulative length of those blocks need not be identical between contexts; this command generally returns the status of all negotiated contexts, while some servers also support a filtered request (see nbd_can_block_status_payload(3), nbd_block_status_filter(3)).</p>
<p>Note that not all servers can support a &quot;count&quot; of 4GiB or larger; nbd_get_extended_headers_negotiated(3) indicates which servers will parse a request larger than 32 bits. The NBD protocol does not yet have a way for a client to learn if the server will enforce an even smaller maximum block status size, although a future extension may add a constraint visible in nbd_get_block_size(3).</p>
<p>Depending on which metadata contexts were enabled before connecting (see nbd_add_meta_context(3)) and which are supported by the server (see nbd_can_meta_context(3)) this call returns information about extents by calling back to the &quot;extent64&quot; function. The callback cannot call &quot;nbd_*&quot; APIs on the same handle since it holds the handle lock and will cause a deadlock. If the callback returns -1, and no earlier error has been detected, then the overall block status command will fail with any non-zero value stored into the callback's &quot;error&quot; parameter (with a default of &quot;EPROTO&quot;); but any further contexts will still invoke the callback.</p>
<p>The &quot;extent64&quot; function is called once per type of metadata available, with the &quot;user_data&quot; passed to this function. The &quot;metacontext&quot; parameter is a string such as &quot;base:allocation&quot;. The &quot;entries&quot; array is an array of nbd_extent structs, containing length (in bytes) of the block and a status/flags field which is specific to the metadata context. The number of array entries passed to the function is &quot;nr_entries&quot;. The NBD protocol document in the section about &quot;NBD_REPLY_TYPE_BLOCK_STATUS&quot; describes the meaning of this array; for contexts known to libnbd, &lt;libnbd.h&gt; contains constants beginning with &quot;LIBNBD_STATE_&quot; that may help decipher the values. On entry to the callback, the &quot;error&quot; parameter contains the errno value of any previously detected error.</p>
<p>It is possible for the extent function to be called more times than you expect (if the server is buggy), so always check the &quot;metacontext&quot; field to ensure you are receiving the data you expect. It is also possible that the extent function is not called at all, even for metadata contexts that you requested. This indicates either that the server doesn't support the context or for some other reason cannot return the data.</p>
<p>The &quot;flags&quot; parameter may be 0 for no flags, or may contain &quot;LIBNBD_CMD_FLAG_REQ_ONE&quot; meaning that the server should return only one extent per metadata context where that extent does not exceed &quot;count&quot; bytes; however, libnbd does not validate that the server obeyed the flag.</p>
<p>By default, libnbd will reject attempts to use this function with parameters that are likely to result in server failure, such as requesting an unknown command flag. The nbd_set_strict_mode(3) function can be used to alter which scenarios should await a server reply rather than failing fast.</p>

<p><i>val block_status_filter</i> : <b>?flags:CMD_FLAG.t list -&gt;</b> <b>t -&gt;</b> <b>int64 -&gt;</b> <b>int64 -&gt;</b> <b>string list -&gt;</b> <b>(string -&gt; int64 -&gt; extent array -&gt; int Stdlib.ref -&gt; int) -&gt; unit</b></p>

<p><b>NBD.block_status_filter t ?flags count offset contexts extent64</b></p>
<p>send filtered block status command, with 64-bit callback</p>
<p>Issue a filtered block status command to the NBD server. If supported by the server (see nbd_can_block_status_payload(3)), this causes metadata context information about blocks beginning from the specified offset to be returned, and with the result limited to just the contexts specified in &quot;filter&quot;. Note that all strings in &quot;filter&quot; must be supported by nbd_can_meta_context(3).</p>
<p>All other parameters to this function have the same semantics as in nbd_block_status_64(3); except that for convenience, unless &lt;nbd_set_strict_flags(3)&gt; was used to disable &quot;LIBNBD_STRICT_AUTO_FLAG&quot;, libnbd ignores the presence or absence of the flag &quot;LIBNBD_CMD_FLAG_PAYLOAD_LEN&quot; in &quot;flags&quot;, while correctly using the flag over the wire.</p>
<p>By default, libnbd will reject attempts to use this function with parameters that are likely to result in server failure, such as requesting an unknown command flag. The nbd_set_strict_mode(3) function can be used to alter which scenarios should await a server reply rather than failing fast.</p>

<p><i>val poll</i> : <b>t -&gt; int -&gt; int</b></p>

<p><b>NBD.poll t timeout</b></p>
<p>poll the handle once</p>
<p>This is a simple implementation of <a href="/docs/linux/man/2-poll/">poll</a>(2) which is used internally by synchronous API calls. On success, it returns 0 if the &quot;timeout&quot; (in milliseconds) occurs, or 1 if the poll completed and the state machine progressed. Set &quot;timeout&quot; to -1 to block indefinitely (but be careful that eventual action is actually expected - for example, if the connection is established but there are no commands in flight, using an infinite timeout will permanently block).</p>
<p>This function is mainly useful as an example of how you might integrate libnbd with your own main loop, rather than being intended as something you would use.</p>

<p><i>val poll2</i> : <b>t -&gt; Unix.file_descr -&gt; int -&gt; int</b></p>

<p><b>NBD.poll2 t fd timeout</b></p>
<p>poll the handle once, with fd</p>
<p>This is the same as nbd_poll(3), but an additional file descriptor parameter is passed. The additional fd is also polled (using &quot;POLLIN&quot;). One use for this is to wait for an <a href="/docs/linux/man/2-eventfd/">eventfd</a>(2).</p>

<p><i>val aio_connect</i> : <b>t -&gt; Unix.sockaddr -&gt; unit</b></p>

<p><b>NBD.aio_connect t addr</b></p>
<p>connect to the NBD server</p>
<p>Begin connecting to the NBD server. The &quot;addr&quot; and &quot;addrlen&quot; parameters specify the address of the socket to connect to.</p>
<p>You can check if the connection attempt is still underway by calling nbd_aio_is_connecting(3). If nbd_set_opt_mode(3) is enabled, the connection is ready for manual option negotiation once nbd_aio_is_negotiating(3) returns true; otherwise, the connection attempt will include the NBD handshake, and is ready for use once nbd_aio_is_ready(3) returns true.</p>

<p><i>val aio_connect_uri</i> : <b>t -&gt; string -&gt; unit</b></p>

<p><b>NBD.aio_connect_uri t uri</b></p>
<p>connect to an NBD URI</p>
<p>Begin connecting to the NBD URI &quot;uri&quot;. Parameters behave as documented in nbd_connect_uri(3).</p>
<p>You can check if the connection attempt is still underway by calling nbd_aio_is_connecting(3). If nbd_set_opt_mode(3) is enabled, the connection is ready for manual option negotiation once nbd_aio_is_negotiating(3) returns true; otherwise, the connection attempt will include the NBD handshake, and is ready for use once nbd_aio_is_ready(3) returns true.</p>

<p><i>val aio_connect_unix</i> : <b>t -&gt; string -&gt; unit</b></p>

<p><b>NBD.aio_connect_unix t unixsocket</b></p>
<p>connect to the NBD server over a Unix domain socket</p>
<p>Begin connecting to the NBD server over Unix domain socket (&quot;unixsocket&quot;). Parameters behave as documented in nbd_connect_unix(3).</p>
<p>You can check if the connection attempt is still underway by calling nbd_aio_is_connecting(3). If nbd_set_opt_mode(3) is enabled, the connection is ready for manual option negotiation once nbd_aio_is_negotiating(3) returns true; otherwise, the connection attempt will include the NBD handshake, and is ready for use once nbd_aio_is_ready(3) returns true.</p>

<p><i>val aio_connect_vsock</i> : <b>t -&gt; int64 -&gt; int64 -&gt; unit</b></p>

<p><b>NBD.aio_connect_vsock t cid port</b></p>
<p>connect to the NBD server over AF_VSOCK socket</p>
<p>Begin connecting to the NBD server over the &quot;AF_VSOCK&quot; protocol to the server &quot;cid:port&quot;. Parameters behave as documented in nbd_connect_vsock(3).</p>
<p>You can check if the connection attempt is still underway by calling nbd_aio_is_connecting(3). If nbd_set_opt_mode(3) is enabled, the connection is ready for manual option negotiation once nbd_aio_is_negotiating(3) returns true; otherwise, the connection attempt will include the NBD handshake, and is ready for use once nbd_aio_is_ready(3) returns true.</p>

<p><i>val aio_connect_tcp</i> : <b>t -&gt; string -&gt; string -&gt; unit</b></p>

<p><b>NBD.aio_connect_tcp t hostname port</b></p>
<p>connect to the NBD server over a TCP port</p>
<p>Begin connecting to the NBD server listening on &quot;hostname:port&quot;. Parameters behave as documented in nbd_connect_tcp(3).</p>
<p>You can check if the connection attempt is still underway by calling nbd_aio_is_connecting(3). If nbd_set_opt_mode(3) is enabled, the connection is ready for manual option negotiation once nbd_aio_is_negotiating(3) returns true; otherwise, the connection attempt will include the NBD handshake, and is ready for use once nbd_aio_is_ready(3) returns true.</p>

<p><i>val aio_connect_socket</i> : <b>t -&gt; Unix.file_descr -&gt; unit</b></p>

<p><b>NBD.aio_connect_socket t sock</b></p>
<p>connect directly to a connected socket</p>
<p>Begin connecting to the connected socket &quot;fd&quot;. Parameters behave as documented in nbd_connect_socket(3).</p>
<p>You can check if the connection attempt is still underway by calling nbd_aio_is_connecting(3). If nbd_set_opt_mode(3) is enabled, the connection is ready for manual option negotiation once nbd_aio_is_negotiating(3) returns true; otherwise, the connection attempt will include the NBD handshake, and is ready for use once nbd_aio_is_ready(3) returns true.</p>

<p><i>val aio_connect_command</i> : <b>t -&gt; string list -&gt; unit</b></p>

<p><b>NBD.aio_connect_command t argv</b></p>
<p>connect to the NBD server</p>
<p>Run the command as a subprocess and begin connecting to it over stdin/stdout. Parameters behave as documented in nbd_connect_command(3).</p>
<p>You can check if the connection attempt is still underway by calling nbd_aio_is_connecting(3). If nbd_set_opt_mode(3) is enabled, the connection is ready for manual option negotiation once nbd_aio_is_negotiating(3) returns true; otherwise, the connection attempt will include the NBD handshake, and is ready for use once nbd_aio_is_ready(3) returns true.</p>

<p><i>val aio_connect_systemd_socket_activation</i> : <b>t -&gt; string list -&gt; unit</b></p>

<p><b>NBD.aio_connect_systemd_socket_activation t argv</b></p>
<p>connect using systemd socket activation</p>
<p>Run the command as a subprocess and begin connecting to it using systemd socket activation. Parameters behave as documented in nbd_connect_systemd_socket_activation(3).</p>
<p>You can check if the connection attempt is still underway by calling nbd_aio_is_connecting(3). If nbd_set_opt_mode(3) is enabled, the connection is ready for manual option negotiation once nbd_aio_is_negotiating(3) returns true; otherwise, the connection attempt will include the NBD handshake, and is ready for use once nbd_aio_is_ready(3) returns true.</p>

<p><i>val aio_opt_go</i> : <b>?completion:(int Stdlib.ref -&gt; int) -&gt; t -&gt; unit</b></p>

<p><b>NBD.aio_opt_go t ?completion</b></p>
<p>end negotiation and move on to using an export</p>
<p>Request that the server finish negotiation and move on to serving the export previously specified by the most recent nbd_set_export_name(3) or nbd_connect_uri(3). This can only be used if nbd_set_opt_mode(3) enabled option mode.</p>
<p>To determine when the request completes, wait for nbd_aio_is_connecting(3) to return false. Or supply the optional &quot;completion_callback&quot; which will be invoked as described in &quot;Completion callbacks&quot; in libnbd(3), except that it is automatically retired regardless of return value. Note that directly detecting whether the server returns an error (as is done by the return value of the synchronous counterpart) is only possible with a completion callback; however it is also possible to indirectly detect an error when nbd_aio_is_negotiating(3) returns true.</p>

<p><i>val aio_opt_abort</i> : <b>t -&gt; unit</b></p>

<p><b>NBD.aio_opt_abort t</b></p>
<p>end negotiation and close the connection</p>
<p>Request that the server finish negotiation, gracefully if possible, then close the connection. This can only be used if nbd_set_opt_mode(3) enabled option mode.</p>
<p>To determine when the request completes, wait for nbd_aio_is_connecting(3) to return false.</p>

<p><i>val aio_opt_starttls</i> : <b>?completion:(int Stdlib.ref -&gt; int) -&gt; t -&gt; unit</b></p>

<p><b>NBD.aio_opt_starttls t ?completion</b></p>
<p>request the server to initiate TLS</p>
<p>Request that the server initiate a secure TLS connection, by sending &quot;NBD_OPT_STARTTLS&quot;. This behaves like the synchronous counterpart nbd_opt_starttls(3), except that it does not wait for the server's response.</p>
<p>To determine when the request completes, wait for nbd_aio_is_connecting(3) to return false. Or supply the optional &quot;completion_callback&quot; which will be invoked as described in &quot;Completion callbacks&quot; in libnbd(3), except that it is automatically retired regardless of return value. Note that detecting whether the server returns an error (as is done by the return value of the synchronous counterpart) is only possible with a completion callback.</p>

<p><i>val aio_opt_extended_headers</i> : <b>?completion:(int Stdlib.ref -&gt; int) -&gt; t -&gt; unit</b></p>

<p><b>NBD.aio_opt_extended_headers t ?completion</b></p>
<p>request the server to enable extended headers</p>
<p>Request that the server use extended headers, by sending &quot;NBD_OPT_EXTENDED_HEADERS&quot;. This behaves like the synchronous counterpart nbd_opt_extended_headers(3), except that it does not wait for the server's response.</p>
<p>To determine when the request completes, wait for nbd_aio_is_connecting(3) to return false. Or supply the optional &quot;completion_callback&quot; which will be invoked as described in &quot;Completion callbacks&quot; in libnbd(3), except that it is automatically retired regardless of return value. Note that detecting whether the server returns an error (as is done by the return value of the synchronous counterpart) is only possible with a completion callback.</p>

<p><i>val aio_opt_structured_reply</i> : <b>?completion:(int Stdlib.ref -&gt; int) -&gt; t -&gt; unit</b></p>

<p><b>NBD.aio_opt_structured_reply t ?completion</b></p>
<p>request the server to enable structured replies</p>
<p>Request that the server use structured replies, by sending &quot;NBD_OPT_STRUCTURED_REPLY&quot;. This behaves like the synchronous counterpart nbd_opt_structured_reply(3), except that it does not wait for the server's response.</p>
<p>To determine when the request completes, wait for nbd_aio_is_connecting(3) to return false. Or supply the optional &quot;completion_callback&quot; which will be invoked as described in &quot;Completion callbacks&quot; in libnbd(3), except that it is automatically retired regardless of return value. Note that detecting whether the server returns an error (as is done by the return value of the synchronous counterpart) is only possible with a completion callback.</p>

<p><i>val aio_opt_list</i> : <b>?completion:(int Stdlib.ref -&gt; int) -&gt;</b> <b>t -&gt; (string -&gt; string -&gt; int) -&gt; unit</b></p>

<p><b>NBD.aio_opt_list t ?completion list</b></p>
<p>request the server to list all exports during negotiation</p>
<p>Request that the server list all exports that it supports. This can only be used if nbd_set_opt_mode(3) enabled option mode.</p>
<p>To determine when the request completes, wait for nbd_aio_is_connecting(3) to return false. Or supply the optional &quot;completion_callback&quot; which will be invoked as described in &quot;Completion callbacks&quot; in libnbd(3), except that it is automatically retired regardless of return value. Note that detecting whether the server returns an error (as is done by the return value of the synchronous counterpart) is only possible with a completion callback.</p>

<p><i>val aio_opt_info</i> : <b>?completion:(int Stdlib.ref -&gt; int) -&gt; t -&gt; unit</b></p>

<p><b>NBD.aio_opt_info t ?completion</b></p>
<p>request the server for information about an export</p>
<p>Request that the server supply information about the export name previously specified by the most recent nbd_set_export_name(3) or nbd_connect_uri(3). This can only be used if nbd_set_opt_mode(3) enabled option mode.</p>
<p>To determine when the request completes, wait for nbd_aio_is_connecting(3) to return false. Or supply the optional &quot;completion_callback&quot; which will be invoked as described in &quot;Completion callbacks&quot; in libnbd(3), except that it is automatically retired regardless of return value. Note that detecting whether the server returns an error (as is done by the return value of the synchronous counterpart) is only possible with a completion callback.</p>

<p><i>val aio_opt_list_meta_context</i> : <b>?completion:(int Stdlib.ref -&gt; int) -&gt; t -&gt; (string -&gt; int) -&gt; int</b></p>

<p><b>NBD.aio_opt_list_meta_context t ?completion context</b></p>
<p>request list of available meta contexts, using implicit query</p>
<p>Request that the server list available meta contexts associated with the export previously specified by the most recent nbd_set_export_name(3) or nbd_connect_uri(3), and with a list of queries from prior calls to nbd_add_meta_context(3) (see nbd_aio_opt_list_meta_context_queries(3) if you want to supply an explicit query list instead). This can only be used if nbd_set_opt_mode(3) enabled option mode.</p>
<p>To determine when the request completes, wait for nbd_aio_is_connecting(3) to return false. Or supply the optional &quot;completion_callback&quot; which will be invoked as described in &quot;Completion callbacks&quot; in libnbd(3), except that it is automatically retired regardless of return value. Note that detecting whether the server returns an error (as is done by the return value of the synchronous counterpart) is only possible with a completion callback.</p>

<p><i>val aio_opt_list_meta_context_queries</i> : <b>?completion:(int Stdlib.ref -&gt; int) -&gt;</b> <b>t -&gt; string list -&gt; (string -&gt; int) -&gt; int</b></p>

<p><b>NBD.aio_opt_list_meta_context_queries t ?completion queries context</b></p>
<p>request list of available meta contexts, using explicit query</p>
<p>Request that the server list available meta contexts associated with the export previously specified by the most recent nbd_set_export_name(3) or nbd_connect_uri(3), and with an explicit list of queries provided as a parameter (see nbd_aio_opt_list_meta_context(3) if you want to reuse an implicit query list instead). This can only be used if nbd_set_opt_mode(3) enabled option mode.</p>
<p>To determine when the request completes, wait for nbd_aio_is_connecting(3) to return false. Or supply the optional &quot;completion_callback&quot; which will be invoked as described in &quot;Completion callbacks&quot; in libnbd(3), except that it is automatically retired regardless of return value. Note that detecting whether the server returns an error (as is done by the return value of the synchronous counterpart) is only possible with a completion callback.</p>

<p><i>val aio_opt_set_meta_context</i> : <b>?completion:(int Stdlib.ref -&gt; int) -&gt; t -&gt; (string -&gt; int) -&gt; int</b></p>

<p><b>NBD.aio_opt_set_meta_context t ?completion context</b></p>
<p>select specific meta contexts, with implicit query list</p>
<p>Request that the server supply all recognized meta contexts registered through prior calls to nbd_add_meta_context(3), in conjunction with the export previously specified by the most recent nbd_set_export_name(3) or nbd_connect_uri(3). This can only be used if nbd_set_opt_mode(3) enabled option mode. Normally, this function is redundant, as nbd_opt_go(3) automatically does the same task if structured replies or extended headers have already been negotiated. But manual control over meta context requests can be useful for fine-grained testing of how a server handles unusual negotiation sequences. Often, use of this function is coupled with nbd_set_request_meta_context(3) to bypass the automatic context request normally performed by nbd_opt_go(3).</p>
<p>To determine when the request completes, wait for nbd_aio_is_connecting(3) to return false. Or supply the optional &quot;completion_callback&quot; which will be invoked as described in &quot;Completion callbacks&quot; in libnbd(3), except that it is automatically retired regardless of return value. Note that detecting whether the server returns an error (as is done by the return value of the synchronous counterpart) is only possible with a completion callback.</p>

<p><i>val aio_opt_set_meta_context_queries</i> : <b>?completion:(int Stdlib.ref -&gt; int) -&gt;</b> <b>t -&gt; string list -&gt; (string -&gt; int) -&gt; int</b></p>

<p><b>NBD.aio_opt_set_meta_context_queries t ?completion queries context</b></p>
<p>select specific meta contexts, with explicit query list</p>
<p>Request that the server supply all recognized meta contexts passed in through &quot;queries&quot;, in conjunction with the export previously specified by the most recent nbd_set_export_name(3) or nbd_connect_uri(3). This can only be used if nbd_set_opt_mode(3) enabled option mode. Normally, this function is redundant, as nbd_opt_go(3) automatically does the same task if structured replies or extended headers have already been negotiated. But manual control over meta context requests can be useful for fine-grained testing of how a server handles unusual negotiation sequences. Often, use of this function is coupled with nbd_set_request_meta_context(3) to bypass the automatic context request normally performed by nbd_opt_go(3).</p>
<p>To determine when the request completes, wait for nbd_aio_is_connecting(3) to return false. Or supply the optional &quot;completion_callback&quot; which will be invoked as described in &quot;Completion callbacks&quot; in libnbd(3), except that it is automatically retired regardless of return value. Note that detecting whether the server returns an error (as is done by the return value of the synchronous counterpart) is only possible with a completion callback.</p>

<p><i>val aio_pread</i> : <b>?completion:(int Stdlib.ref -&gt; int) -&gt;</b> <b>?flags:CMD_FLAG.t list -&gt; t -&gt; Buffer.t -&gt; int64 -&gt; cookie</b></p>

<p><b>NBD.aio_pread t ?completion ?flags buf offset</b></p>
<p>read from the NBD server</p>
<p>Issue a read command to the NBD server.</p>
<p>To check if the command completed, call nbd_aio_command_completed(3). Or supply the optional &quot;completion_callback&quot; which will be invoked as described in &quot;Completion callbacks&quot; in libnbd(3).</p>
<p>Note that you must ensure &quot;buf&quot; is valid until the command has completed. Furthermore, if the &quot;error&quot; parameter to &quot;completion_callback&quot; is set or if nbd_aio_command_completed(3) reports failure, and if nbd_get_pread_initialize(3) returns true, then libnbd sanitized &quot;buf&quot;, but it is unspecified whether the contents of &quot;buf&quot; will read as zero or as partial results from the server. If nbd_get_pread_initialize(3) returns false, then libnbd did not sanitize &quot;buf&quot;, and the contents are undefined on failure.</p>
<p>Other parameters behave as documented in nbd_pread(3).</p>
<p>By default, libnbd will reject attempts to use this function with parameters that are likely to result in server failure, such as requesting an unknown command flag. The nbd_set_strict_mode(3) function can be used to alter which scenarios should await a server reply rather than failing fast.</p>

<p><i>val aio_pread_structured</i> : <b>?completion:(int Stdlib.ref -&gt; int) -&gt;</b> <b>?flags:CMD_FLAG.t list -&gt;</b> <b>t -&gt;</b> <b>Buffer.t -&gt;</b> <b>int64 -&gt; (bytes -&gt; int64 -&gt; int -&gt; int Stdlib.ref -&gt; int) -&gt; cookie</b></p>

<p><b>NBD.aio_pread_structured t ?completion ?flags buf offset chunk</b></p>
<p>read from the NBD server</p>
<p>Issue a read command to the NBD server.</p>
<p>To check if the command completed, call nbd_aio_command_completed(3). Or supply the optional &quot;completion_callback&quot; which will be invoked as described in &quot;Completion callbacks&quot; in libnbd(3).</p>
<p>Note that you must ensure &quot;buf&quot; is valid until the command has completed. Furthermore, if the &quot;error&quot; parameter to &quot;completion_callback&quot; is set or if nbd_aio_command_completed(3) reports failure, and if nbd_get_pread_initialize(3) returns true, then libnbd sanitized &quot;buf&quot;, but it is unspecified whether the contents of &quot;buf&quot; will read as zero or as partial results from the server. If nbd_get_pread_initialize(3) returns false, then libnbd did not sanitize &quot;buf&quot;, and the contents are undefined on failure.</p>
<p>Other parameters behave as documented in nbd_pread_structured(3).</p>
<p>By default, libnbd will reject attempts to use this function with parameters that are likely to result in server failure, such as requesting an unknown command flag. The nbd_set_strict_mode(3) function can be used to alter which scenarios should await a server reply rather than failing fast.</p>

<p><i>val aio_pwrite</i> : <b>?completion:(int Stdlib.ref -&gt; int) -&gt;</b> <b>?flags:CMD_FLAG.t list -&gt; t -&gt; Buffer.t -&gt; int64 -&gt; cookie</b></p>

<p><b>NBD.aio_pwrite t ?completion ?flags buf offset</b></p>
<p>write to the NBD server</p>
<p>Issue a write command to the NBD server.</p>
<p>To check if the command completed, call nbd_aio_command_completed(3). Or supply the optional &quot;completion_callback&quot; which will be invoked as described in &quot;Completion callbacks&quot; in libnbd(3).</p>
<p>Note that you must ensure &quot;buf&quot; is valid until the command has completed. Other parameters behave as documented in nbd_pwrite(3).</p>
<p>By default, libnbd will reject attempts to use this function with parameters that are likely to result in server failure, such as requesting an unknown command flag. The nbd_set_strict_mode(3) function can be used to alter which scenarios should await a server reply rather than failing fast.</p>

<p><i>val aio_disconnect</i> : <b>?flags:CMD_FLAG.t list -&gt; t -&gt; unit</b></p>

<p><b>NBD.aio_disconnect t ?flags</b></p>
<p>disconnect from the NBD server</p>
<p>Issue the disconnect command to the NBD server. This is not a normal command because NBD servers are not obliged to send a reply. Instead you should wait for nbd_aio_is_closed(3) to become true on the connection. Once this command is issued, you cannot issue any further commands.</p>
<p>Although libnbd does not prevent you from issuing this command while still waiting on the replies to previous commands, the NBD protocol recommends that you wait until there are no other commands in flight (see nbd_aio_in_flight(3)), to give the server a better chance at a clean shutdown.</p>
<p>The &quot;flags&quot; parameter must be 0 for now (it exists for future NBD protocol extensions). There is no direct synchronous counterpart; however, nbd_shutdown(3) will call this function if appropriate.</p>

<p><i>val aio_flush</i> : <b>?completion:(int Stdlib.ref -&gt; int) -&gt;</b> <b>?flags:CMD_FLAG.t list -&gt; t -&gt; cookie</b></p>

<p><b>NBD.aio_flush t ?completion ?flags</b></p>
<p>send flush command to the NBD server</p>
<p>Issue the flush command to the NBD server.</p>
<p>To check if the command completed, call nbd_aio_command_completed(3). Or supply the optional &quot;completion_callback&quot; which will be invoked as described in &quot;Completion callbacks&quot; in libnbd(3).</p>
<p>Other parameters behave as documented in nbd_flush(3).</p>
<p>By default, libnbd will reject attempts to use this function with parameters that are likely to result in server failure, such as requesting an unknown command flag. The nbd_set_strict_mode(3) function can be used to alter which scenarios should await a server reply rather than failing fast.</p>

<p><i>val aio_trim</i> : <b>?completion:(int Stdlib.ref -&gt; int) -&gt;</b> <b>?flags:CMD_FLAG.t list -&gt; t -&gt; int64 -&gt; int64 -&gt; cookie</b></p>

<p><b>NBD.aio_trim t ?completion ?flags count offset</b></p>
<p>send trim command to the NBD server</p>
<p>Issue a trim command to the NBD server.</p>
<p>To check if the command completed, call nbd_aio_command_completed(3). Or supply the optional &quot;completion_callback&quot; which will be invoked as described in &quot;Completion callbacks&quot; in libnbd(3).</p>
<p>Other parameters behave as documented in nbd_trim(3).</p>
<p>By default, libnbd will reject attempts to use this function with parameters that are likely to result in server failure, such as requesting an unknown command flag. The nbd_set_strict_mode(3) function can be used to alter which scenarios should await a server reply rather than failing fast.</p>

<p><i>val aio_cache</i> : <b>?completion:(int Stdlib.ref -&gt; int) -&gt;</b> <b>?flags:CMD_FLAG.t list -&gt; t -&gt; int64 -&gt; int64 -&gt; cookie</b></p>

<p><b>NBD.aio_cache t ?completion ?flags count offset</b></p>
<p>send cache (prefetch) command to the NBD server</p>
<p>Issue the cache (prefetch) command to the NBD server.</p>
<p>To check if the command completed, call nbd_aio_command_completed(3). Or supply the optional &quot;completion_callback&quot; which will be invoked as described in &quot;Completion callbacks&quot; in libnbd(3).</p>
<p>Other parameters behave as documented in nbd_cache(3).</p>
<p>By default, libnbd will reject attempts to use this function with parameters that are likely to result in server failure, such as requesting an unknown command flag. The nbd_set_strict_mode(3) function can be used to alter which scenarios should await a server reply rather than failing fast.</p>

<p><i>val aio_zero</i> : <b>?completion:(int Stdlib.ref -&gt; int) -&gt;</b> <b>?flags:CMD_FLAG.t list -&gt; t -&gt; int64 -&gt; int64 -&gt; cookie</b></p>

<p><b>NBD.aio_zero t ?completion ?flags count offset</b></p>
<p>send write zeroes command to the NBD server</p>
<p>Issue a write zeroes command to the NBD server.</p>
<p>To check if the command completed, call nbd_aio_command_completed(3). Or supply the optional &quot;completion_callback&quot; which will be invoked as described in &quot;Completion callbacks&quot; in libnbd(3).</p>
<p>Other parameters behave as documented in nbd_zero(3).</p>
<p>By default, libnbd will reject attempts to use this function with parameters that are likely to result in server failure, such as requesting an unknown command flag. The nbd_set_strict_mode(3) function can be used to alter which scenarios should await a server reply rather than failing fast.</p>

<p><i>val aio_block_status</i> : <b>?completion:(int Stdlib.ref -&gt; int) -&gt;</b> <b>?flags:CMD_FLAG.t list -&gt;</b> <b>t -&gt;</b> <b>int64 -&gt;</b> <b>int64 -&gt;</b> <b>(string -&gt; int64 -&gt; int64 array -&gt; int Stdlib.ref -&gt; int) -&gt; cookie</b></p>

<p><b>NBD.aio_block_status t ?completion ?flags count offset extent</b></p>
<p>send block status command, with 32-bit callback</p>
<p>Send the block status command to the NBD server.</p>
<p>To check if the command completed, call nbd_aio_command_completed(3). Or supply the optional &quot;completion_callback&quot; which will be invoked as described in &quot;Completion callbacks&quot; in libnbd(3).</p>
<p>Other parameters behave as documented in nbd_block_status(3).</p>
<p>This function is inherently limited to 32-bit values. If the server replies with a larger extent, the length of that extent will be truncated to just below 32 bits and any further extents from the server will be ignored. If the server replies with a status value larger than 32 bits (only possible when extended headers are in use), the callback function will be passed an &quot;EOVERFLOW&quot; error. To get the full extent information from a server that supports 64-bit extents, you must use nbd_aio_block_status_64(3).</p>
<p>By default, libnbd will reject attempts to use this function with parameters that are likely to result in server failure, such as requesting an unknown command flag. The nbd_set_strict_mode(3) function can be used to alter which scenarios should await a server reply rather than failing fast.</p>

<p><i>val aio_block_status_64</i> : <b>?completion:(int Stdlib.ref -&gt; int) -&gt;</b> <b>?flags:CMD_FLAG.t list -&gt;</b> <b>t -&gt;</b> <b>int64 -&gt;</b> <b>int64 -&gt;</b> <b>(string -&gt; int64 -&gt; extent array -&gt; int Stdlib.ref -&gt; int) -&gt; cookie</b></p>

<p><b>NBD.aio_block_status_64 t ?completion ?flags count offset extent64</b></p>
<p>send block status command, with 64-bit callback</p>
<p>Send the block status command to the NBD server.</p>
<p>To check if the command completed, call nbd_aio_command_completed(3). Or supply the optional &quot;completion_callback&quot; which will be invoked as described in &quot;Completion callbacks&quot; in libnbd(3).</p>
<p>Other parameters behave as documented in nbd_block_status_64(3).</p>
<p>By default, libnbd will reject attempts to use this function with parameters that are likely to result in server failure, such as requesting an unknown command flag. The nbd_set_strict_mode(3) function can be used to alter which scenarios should await a server reply rather than failing fast.</p>

<p><i>val aio_block_status_filter</i> : <b>?completion:(int Stdlib.ref -&gt; int) -&gt;</b> <b>?flags:CMD_FLAG.t list -&gt;</b> <b>t -&gt;</b> <b>int64 -&gt;</b> <b>int64 -&gt;</b> <b>string list -&gt;</b> <b>(string -&gt; int64 -&gt; extent array -&gt; int Stdlib.ref -&gt; int) -&gt; cookie</b></p>

<p><b>NBD.aio_block_status_filter t ?completion ?flags count offset contexts extent64</b></p>
<p>send filtered block status command to the NBD server</p>
<p>Send a filtered block status command to the NBD server.</p>
<p>To check if the command completed, call nbd_aio_command_completed(3). Or supply the optional &quot;completion_callback&quot; which will be invoked as described in &quot;Completion callbacks&quot; in libnbd(3).</p>
<p>Other parameters behave as documented in nbd_block_status_filter(3).</p>
<p>By default, libnbd will reject attempts to use this function with parameters that are likely to result in server failure, such as requesting an unknown command flag. The nbd_set_strict_mode(3) function can be used to alter which scenarios should await a server reply rather than failing fast.</p>

<p><i>val aio_get_fd</i> : <b>t -&gt; Unix.file_descr</b></p>

<p><b>NBD.aio_get_fd t</b></p>
<p>return file descriptor associated with this connection</p>
<p>Return the underlying file descriptor associated with this connection. You can use this to check if the file descriptor is ready for reading or writing and call nbd_aio_notify_read(3) or nbd_aio_notify_write(3). See also nbd_aio_get_direction(3). Do not do anything else with the file descriptor.</p>

<p><i>val aio_get_direction</i> : <b>t -&gt; int</b></p>

<p><b>NBD.aio_get_direction t</b></p>
<p>return the read or write direction</p>
<p>Return the current direction of this connection, which means whether we are next expecting to read data from the server, write data to the server, or both. It returns</p>
<p>0 We are not expected to interact with the server file descriptor from the current state. It is not worth attempting to use <a href="/docs/linux/man/2-poll/">poll</a>(2); if the connection is not dead, then state machine progress must instead come from some other means such as nbd_aio_connect(3).</p>
<p>&quot;LIBNBD_AIO_DIRECTION_READ&quot; = 1 We are expected next to read from the server. If using <a href="/docs/linux/man/2-poll/">poll</a>(2) you would set &quot;events = POLLIN&quot;. If &quot;revents&quot; returns &quot;POLLIN&quot; or &quot;POLLHUP&quot; you would then call nbd_aio_notify_read(3).</p>
<p>Note that once libnbd reaches nbd_aio_is_ready(3), this direction is returned even when there are no commands in flight (see nbd_aio_in_flight(3)). In a single-threaded use of libnbd, it is not worth polling until after issuing a command, as otherwise the server will never wake up the poll. In a multi-threaded scenario, you can have one thread begin a polling loop prior to any commands, but any other thread that issues a command will need a way to kick the polling thread out of poll in case issuing the command changes the needed polling direction. Possible ways to do this include polling for activity on a pipe-to-self, or using <a href="/docs/linux/man/3-pthread_kill/">pthread_kill</a>(3) to send a signal that is masked except during <a href="/docs/linux/man/2-ppoll/">ppoll</a>(2).</p>
<p>&quot;LIBNBD_AIO_DIRECTION_WRITE&quot; = 2 We are expected next to write to the server. If using <a href="/docs/linux/man/2-poll/">poll</a>(2) you would set &quot;events = POLLOUT&quot;. If &quot;revents&quot; returns &quot;POLLOUT&quot; you would then call nbd_aio_notify_write(3).</p>
<p>&quot;LIBNBD_AIO_DIRECTION_BOTH&quot; = 3 We are expected next to either read or write to the server. If using <a href="/docs/linux/man/2-poll/">poll</a>(2) you would set &quot;events = POLLIN|POLLOUT&quot;. If only one of &quot;POLLIN&quot; or &quot;POLLOUT&quot; is returned, then see above. However, if both are returned, it is better to call only nbd_aio_notify_read(3), as processing the server's reply may change the state of the connection and invalidate the need to write more commands.</p>

<p><i>val aio_notify_read</i> : <b>t -&gt; unit</b></p>

<p><b>NBD.aio_notify_read t</b></p>
<p>notify that the connection is readable</p>
<p>Send notification to the state machine that the connection is readable. Typically this is called after your main loop has detected that the file descriptor associated with this connection is readable.</p>

<p><i>val aio_notify_write</i> : <b>t -&gt; unit</b></p>

<p><b>NBD.aio_notify_write t</b></p>
<p>notify that the connection is writable</p>
<p>Send notification to the state machine that the connection is writable. Typically this is called after your main loop has detected that the file descriptor associated with this connection is writable.</p>

<p><i>val aio_is_created</i> : <b>t -&gt; bool</b></p>

<p><b>NBD.aio_is_created t</b></p>
<p>check if the connection has just been created</p>
<p>Return true if this connection has just been created. This is the state before the handle has started connecting to a server. In this state the handle can start to be connected by calling functions such as nbd_aio_connect(3).</p>

<p><i>val aio_is_connecting</i> : <b>t -&gt; bool</b></p>

<p><b>NBD.aio_is_connecting t</b></p>
<p>check if the connection is connecting or handshaking</p>
<p>Return true if this connection is connecting to the server or in the process of handshaking and negotiating options which happens before the handle becomes ready to issue commands (see nbd_aio_is_ready(3)).</p>

<p><i>val aio_is_negotiating</i> : <b>t -&gt; bool</b></p>

<p><b>NBD.aio_is_negotiating t</b></p>
<p>check if connection is ready to send handshake option</p>
<p>Return true if this connection is ready to start another option negotiation command while handshaking with the server. An option command will move back to the connecting state (see nbd_aio_is_connecting(3)). Note that this state cannot be reached unless requested by nbd_set_opt_mode(3), and even then it only works with newstyle servers; an oldstyle server will skip straight to nbd_aio_is_ready(3).</p>

<p><i>val aio_is_ready</i> : <b>t -&gt; bool</b></p>

<p><b>NBD.aio_is_ready t</b></p>
<p>check if the connection is in the ready state</p>
<p>Return true if this connection is connected to the NBD server, the handshake has completed, and the connection is idle or waiting for a reply. In this state the handle is ready to issue commands.</p>

<p><i>val aio_is_processing</i> : <b>t -&gt; bool</b></p>

<p><b>NBD.aio_is_processing t</b></p>
<p>check if the connection is processing a command</p>
<p>Return true if this connection is connected to the NBD server, the handshake has completed, and the connection is processing commands (either writing out a request or reading a reply).</p>
<p>Note the ready state (nbd_aio_is_ready(3)) is not included. In the ready state commands may be *in flight* (the *server* is processing them), but libnbd is not processing them.</p>

<p><i>val aio_is_dead</i> : <b>t -&gt; bool</b></p>

<p><b>NBD.aio_is_dead t</b></p>
<p>check if the connection is dead</p>
<p>Return true if the connection has encountered a fatal error and is dead. In this state the handle may only be closed. There is no way to recover a handle from the dead state.</p>

<p><i>val aio_is_closed</i> : <b>t -&gt; bool</b></p>

<p><b>NBD.aio_is_closed t</b></p>
<p>check if the connection is closed</p>
<p>Return true if the connection has closed. There is no way to reconnect a closed connection. Instead you must close the whole handle.</p>

<p><i>val aio_command_completed</i> : <b>t -&gt; int64 -&gt; bool</b></p>

<p><b>NBD.aio_command_completed t cookie</b></p>
<p>check if the command completed</p>
<p>Return true if the command completed. If this function returns true then the command was successful and it has been retired. Return false if the command is still in flight. This can also fail with an error in case the command failed (in this case the command is also retired). A command is retired either via this command, or by using a completion callback which returns 1.</p>
<p>The &quot;cookie&quot; parameter is the positive unique 64 bit cookie for the command, as returned by a call such as nbd_aio_pread(3).</p>

<p><i>val aio_peek_command_completed</i> : <b>t -&gt; int64</b></p>

<p><b>NBD.aio_peek_command_completed t</b></p>
<p>check if any command has completed</p>
<p>Return the unique positive 64 bit cookie of the first non-retired but completed command, 0 if there are in-flight commands but none of them are awaiting retirement, or -1 on error including when there are no in-flight commands. Any cookie returned by this function must still be passed to nbd_aio_command_completed(3) to actually retire the command and learn whether the command was successful.</p>

<p><i>val aio_in_flight</i> : <b>t -&gt; int</b></p>

<p><b>NBD.aio_in_flight t</b></p>
<p>check how many aio commands are still in flight</p>
<p>Return the number of in-flight aio commands that are still awaiting a response from the server before they can be retired. If this returns a non-zero value when requesting a disconnect from the server (see nbd_aio_disconnect(3) and nbd_shutdown(3)), libnbd does not try to wait for those commands to complete gracefully; if the server strands commands while shutting down, nbd_aio_command_completed(3) will report those commands as failed with a status of &quot;ENOTCONN&quot;.</p>

<p><i>val connection_state</i> : <b>t -&gt; string</b></p>

<p><b>NBD.connection_state t</b></p>
<p>return string describing the state of the connection</p>
<p>Returns a descriptive string for the state of the connection. This can be used for debugging or troubleshooting, but you should not rely on the state of connections since it may change in future versions.</p>

<p><i>val get_package_name</i> : <b>t -&gt; string</b></p>

<p><b>NBD.get_package_name t</b></p>
<p>return the name of the library</p>
<p>Returns the name of the library, always &quot;libnbd&quot; unless the library was modified with another name at compile time.</p>

<p><i>val get_version</i> : <b>t -&gt; string</b></p>

<p><b>NBD.get_version t</b></p>
<p>return the version of the library</p>
<p>Return the version of libnbd. This is returned as a string in the form &quot;major.minor.release&quot; where each of major, minor and release is a small positive integer. For example:</p>
<p>minor ↓ &quot;1.0.3&quot; ↑ ↑ major release</p>
<p>major = 0 The major number was 0 for the early experimental versions of libnbd where we still had an unstable API.</p>
<p>major = 1 The major number is 1 for the versions of libnbd with a long-term stable API and ABI. It is not anticipated that major will be any number other than 1.</p>
<p>minor = 0, 2, ... (even) The minor number is even for stable releases.</p>
<p>minor = 1, 3, ... (odd) The minor number is odd for development versions. Note that new APIs added in a development version remain experimental and subject to change in that branch until they appear in a stable release.</p>
<p>release The release number is incremented for each release along a particular branch.</p>

<p><i>val get_version_extra</i> : <b>t -&gt; string</b></p>

<p><b>NBD.get_version_extra t</b></p>
<p>return the extra version of the library</p>
<p>Return the extra version of libnbd. This is a freeform string which is set at package build time using:</p>
<p>./configure --with-extra=&quot;...&quot;</p>
<p>and it intended to be used by downstream packagers (eg. Linux distributions) to convey extra version information, such as the precise version of the libnbd RPM, &quot;.deb&quot; etc.</p>
<p>The string may be &quot;&quot;, indicating that no extra version information is available, or that this is an upstream build of libnbd.</p>

<p><i>val kill_subprocess</i> : <b>t -&gt; int -&gt; unit</b></p>

<p><b>NBD.kill_subprocess t signum</b></p>
<p>kill server running as a subprocess</p>
<p>This call may be used to kill the server running as a subprocess that was previously created using nbd_connect_command(3). You do not need to use this call. It is only needed if the server does not exit when the socket is closed.</p>
<p>The &quot;signum&quot; parameter is the optional signal number to send (see <a href="/docs/linux/man/7-signal/">signal</a>(7)). If &quot;signum&quot; is 0 then &quot;SIGTERM&quot; is sent.</p>

<p><i>val get_subprocess_pid</i> : <b>t -&gt; int64</b></p>

<p><b>NBD.get_subprocess_pid t</b></p>
<p>get the process ID of the subprocess</p>
<p>For connections which create a subprocess such as nbd_connect_command(3), this returns the process ID (PID) of the subprocess. This is only supported on some platforms.</p>
<p>This is mainly useful in debugging cases. For example, this could be used to learn where to attach <a href="/docs/linux/man/1-gdb/">gdb</a>(1) to diagnose a crash in the NBD server subprocess.</p>

<p><i>val supports_tls</i> : <b>t -&gt; bool</b></p>

<p><b>NBD.supports_tls t</b></p>
<p>true if libnbd was compiled with support for TLS</p>
<p>Returns true if libnbd was compiled with gnutls which is required to support TLS encryption, or false if not.</p>

<p><i>val supports_vsock</i> : <b>t -&gt; bool</b></p>

<p><b>NBD.supports_vsock t</b></p>
<p>true if libnbd was compiled with support for AF_VSOCK</p>
<p>Returns true if libnbd was compiled with support for the &quot;AF_VSOCK&quot; family of sockets, or false if not.</p>
<p>Note that on the Linux operating system, this returns true if there is compile-time support, but you may still need runtime support for some aspects of AF_VSOCK usage; for example, use of &quot;VMADDR_CID_LOCAL&quot; as the server name requires that the *vsock_loopback* kernel module is loaded.</p>

<p><i>val supports_uri</i> : <b>t -&gt; bool</b></p>

<p><b>NBD.supports_uri t</b></p>
<p>true if libnbd was compiled with support for NBD URIs</p>
<p>Returns true if libnbd was compiled with libxml2 which is required to support NBD URIs, or false if not.</p>

<p><i>val get_uri</i> : <b>t -&gt; string</b></p>

<p><b>NBD.get_uri t</b></p>
<p>construct an NBD URI for a connection</p>
<p>This makes a best effort attempt to construct an NBD URI which could be used to connect back to the same server (using nbd_connect_uri(3)).</p>
<p>In some cases there is not enough information in the handle to successfully create a URI (eg. if you connected with nbd_connect_socket(3)). In such cases the call returns &quot;NULL&quot; and further diagnostic information is available via nbd_get_errno(3) and nbd_get_error(3) as usual.</p>
<p>Even if a URI is returned it is not guaranteed to work, and it may not be optimal.</p>
<p><a href="/docs/linux/man/1-nbdinfo/">nbdinfo</a>(1) *--uri* option is a way to access this API from shell scripts.</p>

<p><i>val is_uri</i> : <b>t -&gt; string -&gt; bool</b></p>

<p><b>NBD.is_uri t uri</b></p>
<p>detect if a string could be an NBD URI</p>
<p>Detect if the parameter &quot;uri&quot; could be an NBD URI or not. The function returns true if &quot;uri&quot; is likely to be an NBD URI, or false if not.</p>
<p>This can be used to write programs that take either a URI or something else like a filename as a parameter. <a href="/docs/linux/man/1-nbdcopy/">nbdcopy</a>(1) is one such program.</p>
<p>The current test is heuristic. In particular it *does not* guarantee that nbd_connect_uri(3) will work.</p>
