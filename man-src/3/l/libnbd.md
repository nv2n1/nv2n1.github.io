---
title: "libnbd(3)"
name: "libnbd"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libnbd/"
description: "libnbd – network block device (NBD) client library in userspace"
---

<p>libnbd – network block device (NBD) client library in userspace</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 struct nbd_handle *nbd;
 char buf[512];
 if ((nbd = nbd_create ()) == NULL ||
     nbd_connect_tcp (nbd, "server.example.com", "nbd") == -1 ||
     nbd_pread (nbd, buf, sizeof buf, 0, 0) == -1)
   fprintf (stderr, "%s\n", nbd_get_error ());
   nbd_close (nbd);
   exit (EXIT_FAILURE);
 }
 nbd_close (nbd);
 cc prog.c -o prog -lnbd
or:
 cc prog.c -o prog `pkg-config libnbd --cflags --libs`</code></pre><h2>DESCRIPTION</h2>
<p>Network Block Device (NBD) is a network protocol for accessing block devices over the network. Block devices are hard disks and things that behave like hard disks such as disk images and virtual machines.</p>
<p>Libnbd is a client library for the NBD protocol which can access most of the features of NBD while being simple to use and powerful.</p>
<p>This manual page gives an overview of libnbd, using C as an example, but the library is available from other programming languages.</p>
<dl> 
<dt><b>nbd_create</b>(3), <b>nbd_pread</b>(3), etc.</dt> 
<dd>Each manual page covers one function from the C API in detail. There is a full list in section &quot;C API&quot; below.</dd> 
<dt><b>libnbd-ocaml</b>(3)</dt> 
<dd>Using the API from OCaml.</dd> 
<dt><b>libnbd-golang</b>(3)</dt> 
<dd>Using the API from Go.</dd> 
<dt><b>libnbd-rust</b>(3)</dt> 
<dd>Using the API from Rust.</dd> 
<dt><b>nbdsh</b>(1)</dt> 
 
<dt><b>libnbd-python</b>(3)</dt> 
<dd>Using the NBD shell (nbdsh) for command line and Python scripting, and using the API from Python directly.</dd>
</dl> <h2>HANDLES</h2>
<p>To use the API at all you must first open a handle by calling <b>nbd_create</b>(3) (or its equivalent in other languages):</p>

<pre> struct nbd_handle *nbd;
 nbd = nbd_create ();
</pre>
<p>This creates and returns a handle, which is associated with one connection to an NBD server, initially not connected.</p>
<p>Each handle is a complex state machine which can be in states such as created, connected to a remote server, handshaking, idle and ready to issue commands, or busy sending or receiving commands.</p>
<p>Handles have a name used in debugging messages. The name is normally generated (&quot;nbd1&quot;, &quot;nbd2&quot; etc) but you can set a friendly name with <b>nbd_set_handle_name</b>(3). Also there is a private field in the handle for use by the application, see <b>nbd_set_private_data</b>(3).</p>
<p>When you have finished with the handle you must call <b>nbd_close</b>(3) which closes the underlying socket (if necessary) and frees up all associated resources.</p> <h2>SYNCHRONOUS VS ASYNCHRONOUS API</h2>
<p>There are two levels of API available. A simple high level synchronous API lets you give the handle high level instructions like “connect to the server”, “read a block”, “write a block”, etc. Each of these functions will run to completion, blocking the current thread before returning. A more complicated low level non-blocking asynchronous API is also available where you can integrate with <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2) or another main loop.</p>
<p>You can freely mix the two APIs on the same handle. You can also call APIs on a single handle from multiple threads. Single API calls on the handle are atomic — they either take a lock on the handle while they run or are careful to access handle fields atomically.</p>
<p>Libnbd does <b>not</b> create its own threads.</p> <h2>USING THE SYNCHRONOUS (“HIGH LEVEL”) API</h2>
<p>This is the simplest way to use the API, with the possible drawback that each libnbd function blocks until it is finished.</p>
<p>Create a handle and connect to the server:</p>

<pre> struct nbd_handle *nbd;
 nbd = nbd_create ();
 if (!nbd) {
   fprintf (stderr, &quot;%s\n&quot;, nbd_get_error ());
   nbd_close (nbd);
   exit (EXIT_FAILURE);
 }
 if (nbd_connect_tcp (nbd, &quot;server.example.com&quot;, &quot;nbd&quot;) == -1) {
   fprintf (stderr, &quot;%s\n&quot;, nbd_get_error ());
   nbd_close (nbd);
   exit (EXIT_FAILURE);
 }
</pre>
<p>Read the first sector (512 bytes) from the NBD export:</p>

<pre> char buf[512];
 if (nbd_pread (nbd, buf, sizeof buf, 0, 0) == -1) {
   fprintf (stderr, &quot;%s\n&quot;, nbd_get_error ());
   nbd_close (nbd);
   exit (EXIT_FAILURE);
 }
</pre>
<p>Close the handle:</p>

<pre> nbd_close (nbd);
</pre>
<p>You can call the high level API from multiple threads, but each libnbd API call takes a lock on the handle and so commands will not run in parallel.</p> <h2>USING THE ASYNCHRONOUS (“LOW LEVEL”) API</h2>
<p>The low level API is useful if you want to use libnbd in non-blocking code; or if you want to issue commands in parallel from multiple threads; or if you need more control especially over having multiple commands in-flight on a single connection.</p>
<p>To use the low level API you will need to integrate with <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2) or another “main loop” such as the GLib main event loop.</p> <h3>Issuing asynchronous commands</h3>
<p>Use the &quot;nbd_aio_*&quot; variants to issue commands asynchronously (without waiting for the command to complete before returning). For example the asynchronous variant of <b>nbd_pread</b>(3) is:</p>

<pre> int64_t cookie;
 cookie = nbd_aio_pread (nbd, buf, sizeof buf,
                         NBD_NULL_COMPLETION, 0);
 if (cookie == -1) {
   fprintf (stderr, &quot;%s\n&quot;, nbd_get_error ());
   nbd_close (nbd);
   exit (EXIT_FAILURE);
 }
</pre>
<p>There are several things to note here:</p>
<ul> <li>This only starts the command. The command is (usually) still in flight when the call returns success, where you must rely on subsequent API calls for learning the final command outcome and trigger any remaining callbacks. However, you must also be able to handle the case where system load allows the state machine to advance far enough to invoke callbacks before the asynchronous API returns.</li> <li>A buffer (&quot;buf&quot;) has been assigned to collect the result of the read, but it is not guaranteed to be filled with data until the command has completed (see examples below). The buffer must not be freed until the command has finished running.</li> <li>You can issue multiple commands on the same handle at the same time.</li> <li>A cookie is returned which identifies this command in subsequent calls. The cookie is unique (per libnbd handle) and ≥ 1.</li> <li>You may register a function which is called when the command completes, see &quot;Completion callbacks&quot; below. In this case we have specified a null completion callback. If a completion callback is specified, it will only be called if the asynchronous command was successfully submitted (if the asynchronous API itself returns an error, there is nothing further to be completed).</li>
</ul> <h3>Socket and direction</h3>
<p>Each libnbd handle has an associated socket (once it has started connecting). You can read the file descriptor of the socket using:</p>

<pre> int fd = nbd_aio_get_fd (nbd);
</pre>
<p>The socket is non-blocking. Between calls into libnbd it is in the &quot;would block&quot; condition. You can find out if libnbd is expecting to read or write from the socket next by calling:</p>

<pre> int dir = nbd_aio_get_direction (nbd);
</pre>
<p>which returns one of &quot;LIBNBD_AIO_DIRECTION_READ&quot;, &quot;LIBNBD_AIO_DIRECTION_WRITE&quot; or &quot;LIBNBD_AIO_DIRECTION_BOTH&quot; (= &quot;READ|WRITE&quot;). And so to set up the next call to <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2) or other main loop you must translate this to &quot;POLLIN&quot;, &quot;POLLOUT&quot; or &quot;POLLIN|POLLOUT&quot; (or whatever mechanism your main loop uses).</p> <h3>Notifying libnbd when an event happens</h3>
<p>When you detect (eg. using <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2)) that a read or write event has happened on the socket, you must then tell libnbd about it. You have to check the direction <i>again</i> (since it may have been changed by another thread), and notify libnbd:</p>

<pre> int r = 0;
 dir = nbd_aio_get_direction (nbd);
 if ((dir &amp; LIBNBD_AIO_DIRECTION_READ) &amp;&amp;
                 a_read_event_occurred ())
   r = nbd_aio_notify_read (nbd);
 else if ((dir &amp; LIBNBD_AIO_DIRECTION_WRITE) &amp;&amp;
                 a_write_event_occurred ())
   r = nbd_aio_notify_write (nbd);
 if (r == -1) {
   fprintf (stderr, &quot;%s\n&quot;, nbd_get_error ());
   // ...
 }
</pre>
<p>The notify calls move the state machine along, reading and writing from the socket possibly multiple times, until the socket would block again, at which point they return control to the caller.</p> <h3>Simple implementation with <b>nbd_poll</b>(3)</h3>
<p>In fact if you want to use <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2) on a single handle, a simple implementation has already been written called <b>nbd_poll</b>(3). It is also useful to examine how this is implemented (<i>lib/poll.c</i> in the libnbd source code) because that will tell you how to integrate libnbd with more complex main loops.</p>
<p>Some examples of using <b>nbd_poll</b>(3) follow.</p>
<p>As with the high level API, it all starts by creating a handle:</p>

<pre> struct nbd_handle *nbd;
 nbd = nbd_create ();
 if (nbd == NULL) {
   fprintf (stderr, &quot;%s\n&quot;, nbd_get_error ());
   nbd_close (nbd);
   exit (EXIT_FAILURE);
 }
</pre>
<p>To connect to the server asynchronously, we start the connection using <b>nbd_aio_connect</b>(3) and then enter our main loop to check for events until the connection becomes ready:</p>

<pre> int fd;
 struct sockaddr_un addr;
 socklen_t len;
 /* some code to set up addr,
    then ... */
 if (nbd_aio_connect (nbd, &amp;addr, len) == -1) {
   fprintf (stderr, &quot;%s\n&quot;, nbd_get_error ());
   nbd_close (nbd);
   exit (EXIT_FAILURE);
 }
 while (! nbd_aio_is_ready (nbd)) {
   if (nbd_poll (nbd, -1) == -1) {
     fprintf (stderr, &quot;%s\n&quot;, nbd_get_error ());
     nbd_close (nbd);
     exit (EXIT_FAILURE);
   }
 }
</pre>
<p>To read data asynchronously, start an asynchronous read command, which returns a 64 bit command cookie, and enter the main loop until the command has completed:</p>

<pre> int64_t cookie;
 char buf[512];
 cookie = nbd_aio_pread (nbd, buf, sizeof buf, offset,
                         NBD_NULL_COMPLETION, 0);
 if (cookie == -1) {
   fprintf (stderr, &quot;%s\n&quot;, nbd_get_error ());
   nbd_close (nbd);
   exit (EXIT_FAILURE);
 }
 while (! nbd_aio_command_completed (nbd, cookie)) {
   if (nbd_poll (nbd, -1) == -1) {
     fprintf (stderr, &quot;%s\n&quot;, nbd_get_error ());
     nbd_close (nbd);
     exit (EXIT_FAILURE);
   }
 }
</pre>
<p>For almost all high level synchronous calls (eg. <b>nbd_pread</b>(3)) there is a low level asynchronous equivalent (eg. <b>nbd_aio_pread</b>(3)) for starting a command.</p> <h3>glib2 integration</h3>
<p>See https://gitlab.com/nbdkit/libnbd/blob/master/examples/glib-main-loop.c</p> <h3>libev integration</h3>
<p>See https://gitlab.com/nbdkit/libnbd/blob/master/examples/copy-libev.c</p> <h2>ERROR HANDLING</h2>
<p>When any API call returns an error (-1 or &quot;NULL&quot; depending on the API), an error message and sometimes an errno value are available. You can retrieve the error message and/or errno of the most recently failed call using <b>nbd_get_error</b>(3) and <b>nbd_get_errno</b>(3). For example:</p>

<pre> if (nbd_connect_tcp (nbd, &quot;remote&quot;, &quot;nbd&quot;) == -1) {
   fprintf (stderr,
            &quot;failed to connect to remote server: %s (errno = %d)\n&quot;,
            nbd_get_error (), nbd_get_errno ());
 }
</pre>
<p>These functions use thread-local storage to return the most recent error in the current thread. This is why you don't need to pass the handle to these calls. They even work if <b>nbd_create</b>(3) returns &quot;NULL&quot; when there is no handle at all.</p>
<p>For this reason you cannot call them from a different thread. You should call them immediately after the failed API call, from the same thread. Furthermore the error string returned by <b>nbd_get_error</b>(3) is only valid until the next libnbd API call in the current thread, so if you need to keep the string you must copy it (eg. using <b><a href="/docs/linux/man/3-strdup/">strdup</a></b>(3)).</p> <h3>Errno</h3>
<p>For some errors, a system call error number (see <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3)) is available. You can find the error number by calling <b>nbd_get_errno</b>(3). It works the same way as <b>nbd_get_error</b>(3) with respect to threads.</p>
<p>Even when a call returns an error, <b>nbd_get_errno</b>(3) might return 0. This does <i>not</i> mean there was no error. It means no additional errno information is available for this error.</p>
<p>The error number is often the raw error returned by a system call that failed.</p>
<p>It can also be used to indicate special conditions. The most common cases are:</p>
<dl> 
<dt>&quot;EINVAL&quot;</dt> 
<dd>Invalid parameters or state for the current libnbd call. (This can also indicate that requests are not aligned to &quot;Block size constraints&quot;).</dd> 
<dt>&quot;ENOTSUP&quot;</dt> 
<dd>The libnbd call is not available in this build of libnbd (eg. when using a TLS API if the library was compiled without TLS support).</dd> 
<dt>&quot;ENOMEM&quot;</dt> 
<dd>The library ran out of memory while performing some operation.</dd> 
<dt>&quot;ERANGE&quot;</dt> 
<dd>A request is too large, for example if you try to read too many bytes in a single <b>nbd_pread</b>(3) call.</dd> 
<dt>&quot;EFAULT&quot;</dt> 
<dd>A pointer parameter was &quot;NULL&quot; when it should be non-NULL. See the section below.</dd>
</dl> <h3>Non-NULL parameters</h3>
<p>Almost all libnbd functions when called from C take one or more pointer parameters that must not be &quot;NULL&quot;. For example, the handle parameter, strings and buffers should usually not be &quot;NULL&quot;.</p>
<p>If a &quot;NULL&quot; is passed as one of these parameters, libnbd attempts to return an error with <b>nbd_get_errno</b>(3) returning &quot;EFAULT&quot;.</p>
<p>However it may cause other compiler-related warnings and even undefined behaviour, so you should try to avoid this programming mistake.</p> <h2>DEBUGGING MESSAGES</h2>
<p>Libnbd can print lots of debugging messages, useful if you have a problem with the library. Either enable debugging after creating the handle:</p>

<pre> nbd = nbd_create ();
 nbd_set_debug (nbd, true);
</pre>
<p>or set the &quot;LIBNBD_DEBUG=1&quot; environment variable which will enable debugging by default on all new handles.</p>
<p>Debugging messages are sent to stderr by default, but you can redirect them to a logging system using <b>nbd_set_debug_callback</b>(3).</p> <h2>CONNECTING TO LOCAL OR REMOTE NBD SERVERS</h2>
<p>There are several ways to connect to NBD servers, and you can even run a server from libnbd. Normally you would connect to a server which is already running, over a local Unix domain socket or a remote TCP connection. The high level API calls are:</p>

<pre> nbd_connect_unix (nbd, &quot;socket&quot;);
 nbd_connect_tcp (nbd, &quot;localhost&quot;, &quot;nbd&quot;);
</pre>
<p>For <b>nbd_connect_tcp</b>(3) the third parameter is the port name or number, which can either be a name from <i>/etc/services</i> or the port number as a string (eg. &quot;10809&quot;).</p> <h3>Connecting to an NBD URI</h3>
<p>libnbd supports the NBD URI specification. The format of URIs is documented in <b>nbd_connect_uri</b>(3).</p>
<p>You can connect to a URI as in these examples (using the high level API):</p>

<pre> nbd_connect_uri (nbd, &quot;nbd://example.com/&quot;);
</pre>

<pre> nbd_connect_uri (nbd, &quot;nbds+unix:///export?socket=/tmp/nbd.sock&quot;);
</pre>
<p>This feature is implemented by calling other libnbd APIs to set up the export name, TLS parameters, and finally connect over a Unix domain socket or TCP.</p>
<p>URI support is an optional feature of the library, requiring libxml2 at compile time. The <b>nbd_connect_uri</b>(3) and <b>nbd_aio_connect_uri</b>(3) calls will raise an error (with <b>nbd_get_errno</b>(3) returning &quot;ENOTSUP&quot;) if it was not built with this feature, and you can also test for it explicitly using <b>nbd_supports_uri</b>(3).</p>
<p><b>nbd_is_uri</b>(3) uses a heuristic to detect if the parameter could be an NBD URI or something else (like a filename). It can be useful for program parameters that can be a URI or a file.</p> <h3>Connecting to a subprocess</h3>
<p>Some NBD servers — notably <b><a href="/docs/linux/man/1-nbdkit/">nbdkit</a></b>(1) with the <i>-s</i> parameter, and <b><a href="/docs/linux/man/1-nbd-server/">nbd-server</a></b>(1) with the port parameter set to 0 — can also accept a single NBD connection on stdin/stdout. You can run these servers as a subprocess of your main program using <b>nbd_connect_command</b>(3). This example creates a 1G writable RAM disk:</p>

<pre> char *argv[] = { &quot;nbdkit&quot;, &quot;-s&quot;, &quot;--exit-with-parent&quot;,
                            &quot;memory&quot;, &quot;1G&quot;, NULL };
 nbd_connect_command (nbd, argv);
</pre>
<p>When the handle is closed the nbdkit subprocess is killed, which in this case means the RAM disk is discarded, so this is useful for testing.</p> <h3>Connecting to a subprocess using systemd socket activation</h3>
<p>Some NBD servers — notably <b><a href="/docs/linux/man/1-nbdkit/">nbdkit</a></b>(1) and <b>qemu-nbd</b>(1) — support systemd socket activation allowing libnbd to pass a socket to the subprocess. This works very similarly to <b>nbd_connect_command</b>(3) described above, but you must use <b>nbd_connect_systemd_socket_activation</b>(3) instead.</p> <h3>Connecting to any socket</h3>
<p>If none of the other nbd_connect* methods are suitable you can create a connected socket yourself and pass it to <b>nbd_connect_socket</b>(3).</p>
<p>One use for this is in fuzzing where we use <b><a href="/docs/linux/man/2-socketpair/">socketpair</a></b>(2) to create the socket, then fork, then have the test harness in the child process connected to libnbd over the socket pair (see: https://gitlab.com/nbdkit/libnbd/-/blob/master/fuzzing/libnbd-fuzz-wrapper.c).</p>
<p>Another use is to connect libnbd to an address family that it does not support natively, such as XDP or IB.</p> <h2>CONTROLLING NEGOTIATION</h2>
<p>By default, when beginning a connection, libnbd will handle all negotiation with the server, using only the configuration (eg. <b>nbd_set_export_name</b>(3) or <b>nbd_add_meta_context</b>(3)) that was requested before the connection attempt; this phase continues until <b>nbd_aio_is_connecting</b>(3) no longer returns true, at which point, either data commands are ready to use or else the connection has failed with an error.</p>
<p>But there are scenarios in which it is useful to also control the handshaking commands sent during negotiation, such as asking the server for a list of available exports prior to selecting which one to use. This is done by calling <b>nbd_set_opt_mode</b>(3) before connecting; then after requesting a connection, the state machine will pause at <b>nbd_aio_is_negotiating</b>(3) at any point that the user can decide which handshake command to send next. Note that the negotiation state is only reachable from newstyle servers; oldstyle servers cannot negotiate and will progress all the way to the ready state.</p>
<p>When the negotiating state is reached, you can initiate option commands such as <b>nbd_opt_list</b>(3) or their asynchronous equivalents, as well as alter configuration such as export name that previously had to be set before connection. Since the NBD protocol does not allow parallel negotiating commands, no cookie is involved, and you can track completion of each command when the state is no longer <b>nbd_aio_is_connecting</b>(3). If <b>nbd_opt_go</b>(3) fails but the connection is still live, you will be back in negotiation state, where you can request a different export name and try again. Exiting the negotiation state is only possible with a successful <b>nbd_opt_go</b>(3) which moves to the data phase, or <b>nbd_opt_abort</b>(3) which performs a clean shutdown of the connection by skipping the data phase.</p> <h2>EXPORTS AND FLAGS</h2>
<p>It is possible for NBD servers to serve different content on different “exports”. For this you must pass the right export name to the server. Call this API before connecting:</p>

<pre> nbd_set_export_name (nbd, &quot;export&quot;);
</pre>
<p>Note that there are some servers (like <b><a href="/docs/linux/man/1-nbdkit/">nbdkit</a></b>(1) ≤ 1.14) which ignore this, and other servers (like <b><a href="/docs/linux/man/8-qemu-nbd/">qemu-nbd</a></b>(8)) which require it to be set correctly but cannot serve different content.</p>
<p>These APIs are also available after a successful <b>nbd_opt_info</b>(3) during the negotiation phase, if you used <b>nbd_set_opt_mode</b>(3) prior to connecting.</p> <h3>Flag calls</h3>
<p>After connecting the server will send back a set of flags describing the export, such as whether it is writable and if it can support flush to permanent storage. These flags can be accessed from libnbd using APIs such as:</p>

<pre> int is_read_only = nbd_is_read_only (nbd);
 int can_flush = nbd_can_flush (nbd);
</pre>
<p>Flag calls are: <b>nbd_can_block_status_payload</b>(3), <b>nbd_can_cache</b>(3), <b>nbd_can_df</b>(3), <b>nbd_can_fast_zero</b>(3), <b>nbd_can_flush</b>(3), <b>nbd_can_fua</b>(3), <b>nbd_can_meta_context</b>(3), <b>nbd_can_multi_conn</b>(3), <b>nbd_can_trim</b>(3), <b>nbd_can_zero</b>(3), <b>nbd_is_read_only</b>(3), <b>nbd_is_rotational</b>(3).</p> <h3>Size of the export</h3>
<p>To get the size of the export in bytes, use <b>nbd_get_size</b>(3):</p>

<pre> int64_t size = nbd_get_size (nbd);
</pre> <h3>Block size constraints</h3>
<p>Some NBD servers cannot handle requests at any byte boundary. They might, for example, require all requests to be aligned to 512 byte sectors.</p>
<p>Also some servers advertise a preferred block size. This is not a requirement, but is the minimum block size that can be accessed efficiently (usually without triggering expensive read-modify-write cycles inside the server).</p>
<p>These are referred to as block size constraints and can be queried by calling <b>nbd_get_block_size</b>(3). Pay attention in particular to the &quot;LIBNBD_SIZE_MINIMUM&quot; constraint as some servers will fail requests which are smaller or not aligned to this block size with &quot;EINVAL&quot; (&quot;Invalid argument&quot;) errors.</p>
<p>For information on the server side, see &quot;.block_size&quot; in <b>nbdkit-plugin</b>(3).</p>
<p>For definitive information about block size constraints, read the NBD protocol specification.</p> <h3>Newstyle and oldstyle servers</h3>
<p>Libnbd can connect to both the simpler, old NBD protocol (before 2011) referred to now as &quot;oldstyle&quot;, or modern &quot;newstyle-fixed&quot; servers. (&quot;newstyle&quot; was only briefly available.) To find out the protocol used by the server, call <b>nbd_get_protocol</b>(3).</p> <h2>DATA COMMANDS</h2>
<p>You can read and write data from the NBD server using <b>nbd_pread</b>(3) and <b>nbd_pwrite</b>(3) or their asynchronous equivalents.</p>
<p>All data commands support a &quot;flags&quot; argument (mandatory in C, but optional in languages where it can default to 0). For convenience, the constant &quot;LIBNBD_CMD_FLAG_MASK&quot; is defined with the set of flags currently recognized by libnbd, where future NBD protocol extensions may result in additional flags being supported; but in general, specific data commands only accept a subset of known flags.</p>
<p>Libnbd defaults to performing some client-side sanity checking in each of its data commands; for example, attempts to write to a server that has advertised a read-only connection are rejected. It is possible to override aspects of this checking by using <b>nbd_set_strict_mode</b>(3).</p>
<p>Some servers also support:</p>
<dl> 
<dt>trim/discard</dt> 
<dd>If <b>nbd_can_trim</b>(3) returns true, <b>nbd_trim</b>(3) can be used to “punch holes” in the backing storage of the disk on the server. Normally (although not in every case) the holes read back as zeroes but take up no space.</dd> 
<dt>zeroing</dt> 
<dd>If <b>nbd_can_zero</b>(3) returns true, <b>nbd_zero</b>(3) can be used to efficiently zero parts of the disk without having to send large amounts of zero bytes over the network (as would be necessary if using <b>nbd_pwrite</b>(3)). <p>This is slightly different from trimming because the backing storage is still allocated. For some storage types this can make future writes more efficient and/or less likely to fail because of out of space errors.</p> </dd> 
<dt>flushing</dt> 
<dd>Some servers can commit data to permanent storage and tell you that this has happened reliably. There are two export flags associated with this: <b>nbd_can_flush</b>(3) and <b>nbd_can_fua</b>(3). <p>The <b>nbd_flush</b>(3) call (available if <b>nbd_can_flush</b>(3) returns true) flushes all pending writes to disk and does not complete until that operation has finished. It is similar to using <b><a href="/docs/linux/man/2-sync/">sync</a></b>(2) on POSIX systems.</p> <p>A more efficient way to achieve this is to set the flag &quot;LIBNBD_CMD_FLAG_FUA&quot; on write-like calls (like write, trim and zero). This flag means the call will not complete until committed to permanent storage, but it does not involve flushing the entire disk.</p> </dd> 
<dt>prefetching</dt> 
<dd>Some servers can prefetch data, making subsequent reads faster. The <b>nbd_cache</b>(3) call (available if <b>nbd_can_cache</b>(3) returns true) is used to prefetch.</dd> 
<dt>block status</dt> 
<dd>Some servers are able to provide information about the various extents within the image, via the notion of one or more meta contexts. The most common meta context is &quot;base:allocation&quot; (available in libnbd.h as &quot;LIBNBD_CONTEXT_BASE_ALLOCATION&quot;), which can be used to learn which portions of a file are allocated or read as zero. Other contexts may be available; for example, <b><a href="/docs/linux/man/8-qemu-nbd/">qemu-nbd</a></b>(8) can expose a meta context &quot;qemu:dirty-bitmap:NAME&quot; for tracking which portions of a file are tracked by a qcow2 dirty bitmap. <p>In order to utilize block status, the client must call <b>nbd_add_meta_context</b>(3) prior to connecting, for each meta context in which it is interested, then check <b>nbd_can_meta_context</b>(3) after connection to see which contexts the server actually supports. If a context is supported, the client can then use <b>nbd_block_status_64</b>(3) with a callback function that will receive an array of structs describing consecutive extents within a context. Each struct gives the length of the extent, then a bitmask description of that extent (for the &quot;base:allocation&quot; context, the bitmask may include &quot;LIBNBD_STATE_HOLE&quot; for unallocated portions of the file, and/or &quot;LIBNBD_STATE_ZERO&quot; for portions of the file known to read as zero).</p> <p>There is a full example of requesting meta context and using block status available at https://gitlab.com/nbdkit/libnbd/blob/master/interop/dirty-bitmap.c</p> </dd>
</dl> <h2>PERFORMANCE</h2> <h3>Issuing multiple in-flight requests</h3>
<p>NBD servers which properly implement the specification can handle multiple data requests in flight over the same connection at the same time. Libnbd supports this when using the low level API.</p>
<p>To use it you simply issue more requests as needed (eg. using calls like <b>nbd_aio_pread</b>(3), <b>nbd_aio_pwrite</b>(3)) without waiting for previous commands to complete. You need to be careful that requests in flight do not overlap with disk offsets of other write-like commands in flight — an overlapping read may see indeterminate data, and an overlapping write may even cause disk corruption where the resulting disk contents do not match either of the two writes.</p>
<p>Each request is identified by a unique 64 bit cookie (assigned by libnbd), allowing libnbd and callers to match replies to requests. Replies may arrive out of order. A request that is rejected client-side for failing a sanity check (such as attempting to write to a read-only server, see <b>nbd_set_strict_mode</b>(3)) will fail rather than returning a cookie, although closure cleanup is still performed.</p>
<p>Although in theory you can have an indefinite number of requests in flight at the same time, in practice it's a good idea to limit them to some number. Libnbd will queue commands in the handle even if it cannot write them to the server, so this limit is largely to prevent a backlog of commands from consuming too much memory. It is suggested to start with a limit of 64 requests in flight (per NBD connection), and measure how adjusting the limit up and down affects performance for your local configuration.</p>
<p>There is a full example using multiple in-flight requests available at https://gitlab.com/nbdkit/libnbd/blob/master/examples/threaded-reads-and-writes.c</p> <h3>Multi-conn</h3>
<p>Some NBD servers advertise “multi-conn” which means that it is safe to make multiple connections to the server and load-balance commands across all of the connections.</p>
<p>To do this you should open a single connection first and test for this feature using <b>nbd_can_multi_conn</b>(3). Without error handling it would look like this:</p>

<pre> struct nbd_handle *nbd[4];
 size_t i;
 bool supports_multi_conn;
 nbd[0] = nbd_create ();
 nbd_connect_tcp (nbd[0], &quot;server&quot;, &quot;10809&quot;);
 supports_multi_conn = nbd_can_multi_conn (nbd[0]) &gt; 0;
</pre>
<p>If multi-conn is supported then you can open further connections:</p>

<pre> if (supports_multi_conn) {
   for (i = 1; i &lt;= 3; ++i) {
     nbd[i] = nbd_create ();
     nbd_connect_tcp (nbd[i], &quot;server&quot;, &quot;10809&quot;);
   }
 }
</pre>
<p>If you are issuing multiple in-flight requests (see above) and limiting the number, then the limit should be applied to each individual NBD connection.</p> <h2>ENCRYPTION AND AUTHENTICATION</h2>
<p>The NBD protocol and libnbd supports TLS (sometimes incorrectly called “SSL”) for encryption of the data stream and authentication of clients and servers. Libnbd defaults to TLS <i>disabled</i> for maximum interoperability. To enable it on a handle you must call <b>nbd_set_tls</b>(3) before connecting.</p>
<p>To allow TLS, but fall back to unencrypted:</p>

<pre> nbd_set_tls (nbd, LIBNBD_TLS_ALLOW);
</pre>
<p>Use <b>nbd_get_tls_negotiated</b>(3) to find out if TLS negotiation was successful. Avoid &quot;LIBNBD_TLS_ALLOW&quot; if man-in-the-middle attacks are a concern.</p>
<p>The most secure mode is to require TLS and fail to connect if the server does not support it:</p>

<pre> nbd_set_tls (nbd, LIBNBD_TLS_REQUIRE);
</pre>
<p>It may also be necessary to verify that the server’s identity is correct. For some servers it may be necessary to verify to the server that the client is permitted to connect. This can be done using either X.509 certificates, or TLS Pre-Shared Keys (PSK). Certificates are more secure. PSK is far more convenient, but you must have an existing secure channel to distribute the keys.</p> <h3>Setting up X.509 using system certificate authorities (CAs)</h3>
<p>This is the default if you don’t call any other &quot;nbd_set_tls_*&quot; functions. In this case the server must have a public (eg. HTTPS) certificate which can be verified against the CAs registered on your system (eg. under <i>/etc/pki</i>).</p>
<p>To disable server name verification — which opens you up to a potential Man-In-The-Middle (MITM) attack — use:</p>

<pre> nbd_set_tls_verify_peer (nbd, false);
</pre> <h3>Setting up an X.509 certificate authority (CA)</h3>
<p>You can set up your own CA and register clients and servers with it, issuing client and server certificates which will reliably authenticate your clients and servers to each other.</p>
<p>Doing this is described in detail in the <b><a href="/docs/linux/man/1-nbdkit-tls/">nbdkit-tls</a></b>(1) manual. The only differences for libnbd are:</p>
<ul> <li>Non-root certificates must be placed in &quot;$HOME/.pki/libnbd/&quot; or &quot;$HOME/.config/pki/libnbd/&quot;</li> <li>Libnbd reads <i>client-cert.pem</i> and <i>client-key.pem</i> (instead of <i>server-cert.pem</i> and <i>server-key.pem</i>).</li> <li>If present, libnbd will also read <i>client-cert-N.pem</i> and <i>client-key-N.pem</i> for N = 0, 1, ... which can specify additional client certificate/key combinations (used mainly for hybrid PQC).</li>
</ul>
<p>Once you have set up the directory containing the certificates, call:</p>

<pre> nbd_set_tls_certificates (nbd, &quot;/path/to/directory&quot;);
</pre> <h3>Setting up Pre-Shared Keys (PSK)</h3>
<p>TLS Pre-Shared Keys are a much more convenient method of setting up TLS, and more appropriate for NBD, but you should have an existing secure method available to distribute the keys. They are therefore ideal if you want to set up an NBD service as an adjunct to an existing secure REST API.</p>
<p>Use <b><a href="/docs/linux/man/1-psktool/">psktool</a></b>(1) to create a file of &quot;username:key&quot; pairs:</p>

<pre> psktool -u username -p keys.psk
</pre>
<p>and pass this path to libnbd:</p>

<pre> nbd_set_tls_psk_file (nbd, &quot;keys.psk&quot;);
</pre>
<p>If necessary you may need to set the client username (otherwise libnbd will use your login name):</p>

<pre> nbd_set_tls_username (nbd, &quot;username&quot;);
</pre> <h2>CALLBACKS</h2>
<p>Some libnbd calls take callbacks (eg. <b>nbd_set_debug_callback</b>(3), <b>nbd_aio_pread</b>(3)). Libnbd can call these functions while processing.</p>
<p>In the C API these libnbd calls take a structure which contains the function pointer and an optional opaque &quot;void *user_data&quot; pointer:</p>

<pre> nbd_aio_pread (nbd, buf, sizeof buf, offset,
                (nbd_completion_callback) { .callback = my_fn,
                                            .user_data = my_data },
                0);
</pre>
<p>For optional callbacks, if you don't want the callback, either set &quot;.callback&quot; to &quot;NULL&quot; or use the equivalent macros (such as &quot;NBD_NULL_COMPLETION&quot;) defined in &quot;libnbd.h&quot;:</p>

<pre> nbd_aio_pread (nbd, buf, sizeof buf, offset,
                NBD_NULL_COMPLETION, 0);
</pre>
<p>From other languages the structure and opaque pointer are not needed because you can use closures to achieve the same effect.</p> <h3>Callback lifetimes</h3>
<p>You can associate an optional free function with callbacks. Libnbd will call this function when the callback will not be called again by libnbd, including in the case where the API fails.</p>
<p>This can be used to free associated &quot;user_data&quot;. For example:</p>

<pre> void *my_data = malloc (...);
 nbd_aio_pread_structured (nbd, buf, sizeof buf, offset,
                (nbd_chunk_callback) { .callback = my_fn,
                                       .user_data = my_data,
                                       .free = free },
                NBD_NULL_COMPLETION,
                0);
</pre>
<p>will call <b><a href="/docs/linux/man/3-free/">free</a></b>(3) once on &quot;my_data&quot; after the point where it is known that the &quot;chunk.callback = my_fn&quot; function can no longer be called, regardless of how many times &quot;my_fn&quot; was actually called. If both a mid-command and completion callback are supplied, the functions will be reached in this order: mid-function callbacks, completion callback, mid-function free, and finally completion free.</p>
<p>The free function is only accessible in the C API as it is not needed in garbage collected programming languages.</p> <h3>Callbacks with &quot;.callback=NULL&quot; and &quot;.free!=NULL&quot;</h3>
<p>It is possible to register a callback like this:</p>

<pre>  ...
    (nbd_completion_callback) { .callback = NULL,
                                .user_data = my_data,
                                .free = free },
  ...
</pre>
<p>The meaning of this is that the callback is never called, but the free function is still called after the last time the callback would have been called. This is useful for applying generic freeing actions when asynchronous commands are retired.</p> <h3>Callbacks and locking</h3>
<p>The callbacks are invoked at a point where the libnbd lock is held, typically during a call to &quot;nbd_aio_notify_read&quot;, &quot;nbd_aio_notify_write&quot;, &quot;nbd_aio_poll&quot;, or other call that can advance libnbd's state machine. Depending on system load, it is even possible for a callback to be reached before completion of the &quot;nbd_aio_*&quot; call that specified the callback. As such, it is unsafe for the callback to call any &quot;nbd_*&quot; APIs on the same nbd object, as it would cause deadlock.</p> <h3>Completion callbacks</h3>
<p>All of the asynchronous commands have an optional completion callback function that is used if the call to the asynchronous API reports success. The completion callback is invoked when the submitted command is eventually marked complete, after any mid-command callbacks have finished, and before any free functions. The completion callback is not reached if the asynchronous API itself fails, while free callbacks are reached regardless of the result of the initial asynchronous API.</p>
<p>When the completion callback returns 1, the command is automatically retired (there is no need to call <b>nbd_aio_command_completed</b>(3)); for any other return value, the command still needs to be manually retired (otherwise, the command will tie up resources until <b>nbd_close</b>(3) is eventually reached).</p> <h3>Callbacks with &quot;int *error&quot; parameter</h3>
<p>Some of the high-level commands (<b>nbd_pread_structured</b>(3), <b>nbd_block_status_64</b>(3)) involve the use of a callback function invoked by the state machine at appropriate points in the server's reply before the overall command is complete. These callback functions, along with all of the completion callbacks, include a parameter &quot;error&quot; which is a pointer containing the value of any error detected so far. If a callback function fails and wants to change the resulting error of the overall command visible later in the API sequence, it should assign back into &quot;error&quot; and return -1 in the C API. Assignments into &quot;error&quot; are ignored for any other return value; similarly, assigning 0 into &quot;error&quot; does not have an effect. In other language bindings, reporting callback errors is generally done by raising an exception rather than by return value.</p>
<p>Note that a mid-command callback might never be reached, such as if libnbd detects that the command was invalid to send (see <b>nbd_set_strict_mode</b>(3)) or if the server reports a failure that concludes the command. It is safe for a mid-command callback to ignore non-zero &quot;error&quot;: all the other parameters to the mid-command callback will still be valid (corresponding to the current portion of the server's reply), and the overall command will still fail (at the completion callback or <b>nbd_aio_command_completed</b>(3) for an asynchronous command, or as the result of the overall synchronous command). Returning -1 from a mid-command callback does not prevent that callback from being reached again, if the server sends more mid-command replies that warrant another use of that callback. A mid-command callback may be reached more times than expected if the server is non-compliant.</p>
<p>On the other hand, if a completion callback is supplied (only possible with asynchronous commands), it will not be called if the initial API call fails (such as attempting an asynchronous command in the wrong state - there is nothing to be completed since the command was not queued), but will otherwise be called exactly once, and the completion callback must not ignore the value pointed to by &quot;error&quot;. In particular, the content of a buffer passed to <b>nbd_aio_pread</b>(3) or <b>nbd_aio_pread_structured</b>(3) is undefined if *error is non-zero on entry to the completion callback. It is recommended that if you choose to use automatic command retirement (where the completion callback returns 1 to avoid needing to call <b>nbd_aio_command_completed</b>(3) later), your completion function should return 1 on all control paths, even when handling errors (note that with automatic retirement, assigning into &quot;error&quot; is pointless as there is no later API to see that value).</p> <h2>STATISTICS COUNTERS</h2>
<p>Libnbd tracks several statistics counters, useful for tracking how much traffic was sent over the connection. The counters track the number of plaintext bytes sent and received by the NBD protocol (not necessarily the number of bytes sent over the socket, particularly when TLS is enabled), as well as the number of protocol chunks (a group of bytes delineated by a magic number, and not the same as the number of TCP packets).</p>

<pre> printf (&quot;bytes: sent=%&quot; PRIu64 &quot; received=%&quot; PRIu64,
          nbd_stats_bytes_sent (nbd), nbd_stats_bytes_received (nbd));
 printf (&quot;chunks: sent=%&quot; PRIu64 &quot; received=%&quot; PRIu64,
          nbd_stats_chunks_sent (nbd), nbd_stats_chunks_received (nbd));
</pre> <h2>SIGNALS</h2>
<p>Libnbd does not install signal handlers. It attempts to disable &quot;SIGPIPE&quot; when writing to the NBD socket using the &quot;MSG_NOSIGNAL&quot; flag of <b><a href="/docs/linux/man/2-send/">send</a></b>(2), or the &quot;SO_NOSIGPIPE&quot; socket option, on platforms that support those.</p>
<p>On some old Linux or newer non-Linux platforms the main program may wish to register a signal handler to ignore SIGPIPE:</p>

<pre> signal (SIGPIPE, SIG_IGN);
</pre> <h2>COMPILING YOUR PROGRAM</h2>
<p>On most systems, C programs that use libnbd can be compiled like this:</p>

<pre> cc prog.c -o prog -lnbd
</pre>
<p>To detect if the libnbd library and header file is installed, the preferred method is to use <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) or <b><a href="/docs/linux/man/1-pkgconf/">pkgconf</a></b>(1):</p>

<pre> pkg-config libnbd --exists || fail libnbd is required
</pre>
<p>In case the library or header file are not installed in the usual system locations, you can compile your program like this, using pkg-config to detect the proper location of libnbd:</p>

<pre> cc prog.c -o prog `pkg-config libnbd --cflags --libs`
</pre>
<p>To compile an external project against a built copy of the libnbd source tree which hasn't been installed, see the <i>./run</i> script.</p> <h3>Autoconf projects</h3>
<p>External projects which use autoconf and need to check if libnbd is installed should use the &quot;PKG_CHECK_MODULES&quot; macro in <i>configure.ac</i> like this:</p>

<pre> PKG_CHECK_MODULES([LIBNBD], [libnbd])
</pre>
<p>This will define &quot;@LIBNBD_CFLAGS@&quot; and &quot;@LIBNBD_LIBS@&quot; which you will need to add to your <i>Makefile.am</i>.</p> <h3>CMake projects</h3>
<p>For CMake projects use:</p>

<pre> find_package(PkgConfig REQUIRED)
 pkg_check_modules(LIBNBD REQUIRED libnbd)
 target_link_libraries(prog ${LIBNBD_LIBRARIES})
 target_include_directories(prog PUBLIC ${LIBNBD_INCLUDE_DIRS})
 target_compile_options(prog PUBLIC ${LIBNBD_CFLAGS_OTHER})
</pre> <h3>Meson projects</h3>
<p>For meson projects use:</p>

<pre> nbd_dep = dependency('libnbd')
 executable('prog', 'prog.c', dependencies : [nbd_dep])
</pre> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>&quot;HOME&quot;</dt> 
<dd>Used in some situations to find TLS certificates. See <b>nbd_set_tls_certificates</b>(3).</dd> 
<dt>&quot;LIBNBD_DEBUG&quot;</dt> 
<dd>If this is set to the exact string 1 when the handle is created then debugging is enabled. See &quot;DEBUGGING MESSAGES&quot; above.</dd> 
<dt>&quot;LOGNAME&quot;</dt> 
<dd>The default TLS username. See <b>nbd_set_tls_username</b>(3).</dd>
</dl> <h2>SEE ALSO</h2> <h3>C API</h3>
<p><b>nbd_add_meta_context</b>(3), <b>nbd_aio_block_status</b>(3), <b>nbd_aio_block_status_64</b>(3), <b>nbd_aio_block_status_filter</b>(3), <b>nbd_aio_cache</b>(3), <b>nbd_aio_command_completed</b>(3), <b>nbd_aio_connect</b>(3), <b>nbd_aio_connect_command</b>(3), <b>nbd_aio_connect_socket</b>(3), <b>nbd_aio_connect_systemd_socket_activation</b>(3), <b>nbd_aio_connect_tcp</b>(3), <b>nbd_aio_connect_unix</b>(3), <b>nbd_aio_connect_uri</b>(3), <b>nbd_aio_connect_vsock</b>(3), <b>nbd_aio_disconnect</b>(3), <b>nbd_aio_flush</b>(3), <b>nbd_aio_get_direction</b>(3), <b>nbd_aio_get_fd</b>(3), <b>nbd_aio_in_flight</b>(3), <b>nbd_aio_is_closed</b>(3), <b>nbd_aio_is_connecting</b>(3), <b>nbd_aio_is_created</b>(3), <b>nbd_aio_is_dead</b>(3), <b>nbd_aio_is_negotiating</b>(3), <b>nbd_aio_is_processing</b>(3), <b>nbd_aio_is_ready</b>(3), <b>nbd_aio_notify_read</b>(3), <b>nbd_aio_notify_write</b>(3), <b>nbd_aio_opt_abort</b>(3), <b>nbd_aio_opt_extended_headers</b>(3), <b>nbd_aio_opt_go</b>(3), <b>nbd_aio_opt_info</b>(3), <b>nbd_aio_opt_list</b>(3), <b>nbd_aio_opt_list_meta_context</b>(3), <b>nbd_aio_opt_list_meta_context_queries</b>(3), <b>nbd_aio_opt_set_meta_context</b>(3), <b>nbd_aio_opt_set_meta_context_queries</b>(3), <b>nbd_aio_opt_starttls</b>(3), <b>nbd_aio_opt_structured_reply</b>(3), <b>nbd_aio_peek_command_completed</b>(3), <b>nbd_aio_pread</b>(3), <b>nbd_aio_pread_structured</b>(3), <b>nbd_aio_pwrite</b>(3), <b>nbd_aio_trim</b>(3), <b>nbd_aio_zero</b>(3), <b>nbd_block_status</b>(3), <b>nbd_block_status_64</b>(3), <b>nbd_block_status_filter</b>(3), <b>nbd_cache</b>(3), <b>nbd_can_block_status_payload</b>(3), <b>nbd_can_cache</b>(3), <b>nbd_can_df</b>(3), <b>nbd_can_fast_zero</b>(3), <b>nbd_can_flush</b>(3), <b>nbd_can_fua</b>(3), <b>nbd_can_meta_context</b>(3), <b>nbd_can_multi_conn</b>(3), <b>nbd_can_trim</b>(3), <b>nbd_can_zero</b>(3), <b>nbd_clear_debug_callback</b>(3), <b>nbd_clear_meta_contexts</b>(3), <b>nbd_close</b>(3), <b>nbd_connect_command</b>(3), <b>nbd_connect_socket</b>(3), <b>nbd_connect_systemd_socket_activation</b>(3), <b>nbd_connect_tcp</b>(3), <b>nbd_connect_unix</b>(3), <b>nbd_connect_uri</b>(3), <b>nbd_connect_vsock</b>(3), <b>nbd_connection_state</b>(3), <b>nbd_create</b>(3), <b>nbd_flush</b>(3), <b>nbd_get_block_size</b>(3), <b>nbd_get_canonical_export_name</b>(3), <b>nbd_get_debug</b>(3), <b>nbd_get_errno</b>(3), <b>nbd_get_error</b>(3), <b>nbd_get_export_description</b>(3), <b>nbd_get_export_name</b>(3), <b>nbd_get_extended_headers_negotiated</b>(3), <b>nbd_get_full_info</b>(3), <b>nbd_get_handle_name</b>(3), <b>nbd_get_handle_size</b>(3), <b>nbd_get_handshake_flags</b>(3), <b>nbd_get_meta_context</b>(3), <b>nbd_get_nr_meta_contexts</b>(3), <b>nbd_get_opt_mode</b>(3), <b>nbd_get_package_name</b>(3), <b>nbd_get_pread_initialize</b>(3), <b>nbd_get_private_data</b>(3), <b>nbd_get_protocol</b>(3), <b>nbd_get_request_block_size</b>(3), <b>nbd_get_request_extended_headers</b>(3), <b>nbd_get_request_meta_context</b>(3), <b>nbd_get_request_structured_replies</b>(3), <b>nbd_get_size</b>(3), <b>nbd_get_socket_activation_name</b>(3), <b>nbd_get_strict_mode</b>(3), <b>nbd_get_structured_replies_negotiated</b>(3), <b>nbd_get_subprocess_pid</b>(3), <b>nbd_get_tls</b>(3), <b>nbd_get_tls_hostname</b>(3), <b>nbd_get_tls_negotiated</b>(3), <b>nbd_get_tls_priority</b>(3), <b>nbd_get_tls_username</b>(3), <b>nbd_get_tls_verify_peer</b>(3), <b>nbd_get_uri</b>(3), <b>nbd_get_version</b>(3), <b>nbd_get_version_extra</b>(3), <b>nbd_is_read_only</b>(3), <b>nbd_is_rotational</b>(3), <b>nbd_is_uri</b>(3), <b>nbd_kill_subprocess</b>(3), <b>nbd_opt_abort</b>(3), <b>nbd_opt_extended_headers</b>(3), <b>nbd_opt_go</b>(3), <b>nbd_opt_info</b>(3), <b>nbd_opt_list</b>(3), <b>nbd_opt_list_meta_context</b>(3), <b>nbd_opt_list_meta_context_queries</b>(3), <b>nbd_opt_set_meta_context</b>(3), <b>nbd_opt_set_meta_context_queries</b>(3), <b>nbd_opt_starttls</b>(3), <b>nbd_opt_structured_reply</b>(3), <b>nbd_poll</b>(3), <b>nbd_poll2</b>(3), <b>nbd_pread</b>(3), <b>nbd_pread_structured</b>(3), <b>nbd_pwrite</b>(3), <b>nbd_set_debug</b>(3), <b>nbd_set_debug_callback</b>(3), <b>nbd_set_export_name</b>(3), <b>nbd_set_full_info</b>(3), <b>nbd_set_handle_name</b>(3), <b>nbd_set_handshake_flags</b>(3), <b>nbd_set_opt_mode</b>(3), <b>nbd_set_pread_initialize</b>(3), <b>nbd_set_private_data</b>(3), <b>nbd_set_request_block_size</b>(3), <b>nbd_set_request_extended_headers</b>(3), <b>nbd_set_request_meta_context</b>(3), <b>nbd_set_request_structured_replies</b>(3), <b>nbd_set_socket_activation_name</b>(3), <b>nbd_set_strict_mode</b>(3), <b>nbd_set_tls</b>(3), <b>nbd_set_tls_certificates</b>(3), <b>nbd_set_tls_hostname</b>(3), <b>nbd_set_tls_priority</b>(3), <b>nbd_set_tls_psk_file</b>(3), <b>nbd_set_tls_username</b>(3), <b>nbd_set_tls_verify_peer</b>(3), <b>nbd_set_uri_allow_local_file</b>(3), <b>nbd_set_uri_allow_tls</b>(3), <b>nbd_set_uri_allow_tls_priority</b>(3), <b>nbd_set_uri_allow_transports</b>(3), <b>nbd_shutdown</b>(3), <b>nbd_stats_bytes_received</b>(3), <b>nbd_stats_bytes_sent</b>(3), <b>nbd_stats_chunks_received</b>(3), <b>nbd_stats_chunks_sent</b>(3), <b>nbd_supports_tls</b>(3), <b>nbd_supports_uri</b>(3), <b>nbd_supports_vsock</b>(3), <b>nbd_trim</b>(3), <b>nbd_zero</b>(3).</p> <h3>Servers</h3>
<p><b><a href="/docs/linux/man/1-nbdkit/">nbdkit</a></b>(1), <b><a href="/docs/linux/man/1-nbd-server/">nbd-server</a></b>(1), <b><a href="/docs/linux/man/8-qemu-nbd/">qemu-nbd</a></b>(8).</p> <h3>Encryption tools</h3>
<p><b><a href="/docs/linux/man/1-certtool/">certtool</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-tls/">nbdkit-tls</a></b>(1), <b><a href="/docs/linux/man/1-psktool/">psktool</a></b>(1).</p> <h3>Standards</h3>
<p>https://github.com/NetworkBlockDevice/nbd/blob/master/doc/proto.md, https://github.com/NetworkBlockDevice/nbd/blob/master/doc/uri.md.</p> <h3>Release notes</h3>
<p><b>libnbd-release-notes-1.24</b>(1), <b>libnbd-release-notes-1.22</b>(1), <b>libnbd-release-notes-1.20</b>(1), <b>libnbd-release-notes-1.18</b>(1), <b>libnbd-release-notes-1.16</b>(1), <b>libnbd-release-notes-1.14</b>(1), <b>libnbd-release-notes-1.12</b>(1), <b>libnbd-release-notes-1.10</b>(1), <b>libnbd-release-notes-1.8</b>(1), <b>libnbd-release-notes-1.6</b>(1), <b>libnbd-release-notes-1.4</b>(1), <b>libnbd-release-notes-1.2</b>(1).</p> <h3>Other</h3>
<p><b>libnbd-security</b>(3), <b><a href="/docs/linux/man/1-nbdcopy/">nbdcopy</a></b>(1), <b><a href="/docs/linux/man/1-nbddiscard/">nbddiscard</a></b>(1), <b><a href="/docs/linux/man/1-nbddump/">nbddump</a></b>(1), <b><a href="/docs/linux/man/1-nbdfuse/">nbdfuse</a></b>(1), <b><a href="/docs/linux/man/1-nbdinfo/">nbdinfo</a></b>(1), <b>nbdsh</b>(1), <b>nbdublk</b>(1), <b><a href="/docs/linux/man/1-nbdzero/">nbdzero</a></b>(1), <b><a href="/docs/linux/man/1-qemu/">qemu</a></b>(1).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
