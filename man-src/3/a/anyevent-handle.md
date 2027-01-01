---
title: "AnyEvent::Handle(3)"
name: "anyevent-handle"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-handle/"
description: "AnyEvent::Handle – non-blocking I/O on streaming handles via AnyEvent"
---

<p>AnyEvent::Handle – non-blocking I/O on streaming handles via AnyEvent</p> <h2>SYNOPSIS</h2>
<pre><code>   use AnyEvent;
   use AnyEvent::Handle;
   my $cv = AnyEvent-&gt;condvar;
   my $hdl; $hdl = new AnyEvent::Handle
      fh =&gt; \*STDIN,
      on_error =&gt; sub {
         my ($hdl, $fatal, $msg) = @_;
         AE::log error =&gt; $msg;
         $hdl-&gt;destroy;
         $cv-&gt;send;
      };
   # send some request line
   $hdl-&gt;push_write ("getinfo\015\012");
   # read the response line
   $hdl-&gt;push_read (line =&gt; sub {
      my ($hdl, $line) = @_;
      say "got line &lt;$line&gt;";
      $cv-&gt;send;
   });
   $cv-&gt;recv;</code></pre><h2>DESCRIPTION</h2>
<p>This is a helper module to make it easier to do event-based I/O on stream-based filehandles (sockets, pipes, and other stream things). Specifically, it doesn't work as expected on files, packet-based sockets or similar things.</p>
<p>The AnyEvent::Intro tutorial contains some well-documented AnyEvent::Handle examples.</p>
<p>In the following, where the documentation refers to &quot;bytes&quot;, it means characters. As sysread and syswrite are used for all I/O, their treatment of characters applies to this module as well.</p>
<p>At the very minimum, you should specify &quot;fh&quot; or &quot;connect&quot;, and the &quot;on_error&quot; callback.</p>
<p>All callbacks will be invoked with the handle object as their first argument.</p> <h2>METHODS</h2>
<dl> 
<dt>$handle = <b>new</b> AnyEvent::Handle fh =&gt; $filehandle, key =&gt; value...</dt> 
<dd>The constructor supports these arguments (all as &quot;key =&gt; value&quot; pairs).</dd>
</dl> <dl> 
<dt>fh =&gt; $filehandle [&quot;fh&quot; or &quot;connect&quot; MANDATORY]</dt> 
<dd>The filehandle this AnyEvent::Handle object will operate on. NOTE: The filehandle will be set to non-blocking mode (using &quot;AnyEvent::fh_unblock&quot;) by the constructor and needs to stay in that mode.</dd> 
<dt>connect =&gt; [$host, $service] [&quot;fh&quot; or &quot;connect&quot; MANDATORY]</dt> 
<dd>Try to connect to the specified host and service (port), using &quot;AnyEvent::Socket::tcp_connect&quot;. The $host additionally becomes the default &quot;peername&quot;. <p>You have to specify either this parameter, or &quot;fh&quot;, above.</p> <p>It is possible to push requests on the read and write queues, and modify properties of the stream, even while AnyEvent::Handle is connecting.</p> <p>When this parameter is specified, then the &quot;on_prepare&quot;, &quot;on_connect_error&quot; and &quot;on_connect&quot; callbacks will be called under the appropriate circumstances:</p> </dd>
</dl> <dl> 
<dt>on_prepare =&gt; $cb-&gt;($handle)</dt> 
<dd>This (rarely used) callback is called before a new connection is attempted, but after the file handle has been created (you can access that file handle via &quot;$handle-&gt;{fh}&quot;). It could be used to prepare the file handle with parameters required for the actual connect (as opposed to settings that can be changed when the connection is already established). <p>The return value of this callback should be the connect timeout value in seconds (or 0, or &quot;undef&quot;, or the empty list, to indicate that the default timeout is to be used).</p> </dd> 
<dt>on_connect =&gt; $cb-&gt;($handle, $host, $port, $retry-&gt;())</dt> 
<dd>This callback is called when a connection has been successfully established. <p>The peer's numeric host and port (the socket peername) are passed as parameters, together with a retry callback. At the time it is called the read and write queues, EOF status, TLS status and similar properties of the handle will have been reset.</p> <p>If, for some reason, the handle is not acceptable, calling $retry will continue with the next connection target (in case of multi-homed hosts or SRV records there can be multiple connection endpoints). The $retry callback can be invoked after the connect callback returns, i.e. one can start a handshake and then decide to retry with the next host if the handshake fails.</p> <p>In most cases, you should ignore the $retry parameter.</p> </dd> 
<dt>on_connect_error =&gt; $cb-&gt;($handle, $message)</dt> 
<dd>This callback is called when the connection could not be established. $! will contain the relevant error code, and $message a message describing it (usually the same as &quot;$!&quot;). <p>If this callback isn't specified, then &quot;on_error&quot; will be called with a fatal error instead.</p> </dd>
</dl> 
<dl> 
<dt>on_error =&gt; $cb-&gt;($handle, $fatal, $message)</dt> 
<dd>This is the error callback, which is called when, well, some error occurred, such as not being able to resolve the hostname, failure to connect, or a read error. <p>Some errors are fatal (which is indicated by $fatal being true). On fatal errors the handle object will be destroyed (by a call to &quot;-&gt; destroy&quot;) after invoking the error callback (which means you are free to examine the handle object). Examples of fatal errors are an EOF condition with active (but unsatisfiable) read watchers (&quot;EPIPE&quot;) or I/O errors. In cases where the other side can close the connection at will, it is often easiest to not report &quot;EPIPE&quot; errors in this callback.</p> <p>AnyEvent::Handle tries to find an appropriate error code for you to check against, but in some cases (TLS errors), this does not work well.</p> <p>If you report the error to the user, it is recommended to always output the $message argument in human-readable error messages (you don't need to report &quot;$!&quot; if you report $message).</p> <p>If you want to react programmatically to the error, then looking at $! and comparing it against some of the documented &quot;Errno&quot; values is usually better than looking at the $message.</p> <p>Non-fatal errors can be retried by returning, but it is recommended to simply ignore this parameter and instead abondon the handle object when this callback is invoked. Examples of non-fatal errors are timeouts &quot;ETIMEDOUT&quot;) or badly-formatted data (&quot;EBADMSG&quot;).</p> <p>On entry to the callback, the value of $! contains the operating system error code (or &quot;ENOSPC&quot;, &quot;EPIPE&quot;, &quot;ETIMEDOUT&quot;, &quot;EBADMSG&quot; or &quot;EPROTO&quot;).</p> <p>While not mandatory, it is <i>highly</i> recommended to set this callback, as you will not be notified of errors otherwise. The default just calls &quot;croak&quot;.</p> </dd> 
<dt>on_read =&gt; $cb-&gt;($handle)</dt> 
<dd>This sets the default read callback, which is called when data arrives and no read request is in the queue (unlike read queue callbacks, this callback will only be called when at least one octet of data is in the read buffer). <p>To access (and remove data from) the read buffer, use the &quot;-&gt;rbuf&quot; method or access the &quot;$handle-&gt;{rbuf}&quot; member directly. Note that you must not enlarge or modify the read buffer, you can only remove data at the beginning from it.</p> <p>You can also call &quot;-&gt;push_read (...)&quot; or any other function that modifies the read queue. Or do both. Or ...</p> <p>When an EOF condition is detected, AnyEvent::Handle will first try to feed all the remaining data to the queued callbacks and &quot;on_read&quot; before calling the &quot;on_eof&quot; callback. If no progress can be made, then a fatal error will be raised (with $! set to &quot;EPIPE&quot;).</p> <p>Note that, unlike requests in the read queue, an &quot;on_read&quot; callback doesn't mean you <i>require</i> some data: if there is an EOF and there are outstanding read requests then an error will be flagged. With an &quot;on_read&quot; callback, the &quot;on_eof&quot; callback will be invoked.</p> </dd> 
<dt>on_eof =&gt; $cb-&gt;($handle)</dt> 
<dd>Set the callback to be called when an end-of-file condition is detected, i.e. in the case of a socket, when the other side has closed the connection cleanly, and there are no outstanding read requests in the queue (if there are read requests, then an EOF counts as an unexpected connection close and will be flagged as an error). <p>For sockets, this just means that the other side has stopped sending data, you can still try to write data, and, in fact, one can return from the EOF callback and continue writing data, as only the read part has been shut down.</p> <p>If an EOF condition has been detected but no &quot;on_eof&quot; callback has been set, then a fatal error will be raised with $! set to &lt;0&gt;.</p> </dd> 
<dt>on_drain =&gt; $cb-&gt;($handle)</dt> 
<dd>This sets the callback that is called once when the write buffer becomes empty (and immediately when the handle object is created). <p>To append to the write buffer, use the &quot;-&gt;push_write&quot; method.</p> <p>This callback is useful when you don't want to put all of your write data into the queue at once, for example, when you want to write the contents of some file to the socket you might not want to read the whole file into memory and push it into the queue, but instead only read more data from the file when the write queue becomes empty.</p> </dd> 
<dt>timeout =&gt; $fractional_seconds</dt> 
 
<dt>rtimeout =&gt; $fractional_seconds</dt> 
 
<dt>wtimeout =&gt; $fractional_seconds</dt> 
<dd>If non-zero, then these enables an &quot;inactivity&quot; timeout: whenever this many seconds pass without a successful read or write on the underlying file handle (or a call to &quot;timeout_reset&quot;), the &quot;on_timeout&quot; callback will be invoked (and if that one is missing, a non-fatal &quot;ETIMEDOUT&quot; error will be raised). <p>There are three variants of the timeouts that work independently of each other, for both read and write (triggered when nothing was read <i>OR</i> written), just read (triggered when nothing was read), and just write: &quot;timeout&quot;, &quot;rtimeout&quot; and &quot;wtimeout&quot;, with corresponding callbacks &quot;on_timeout&quot;, &quot;on_rtimeout&quot; and &quot;on_wtimeout&quot;, and reset functions &quot;timeout_reset&quot;, &quot;rtimeout_reset&quot;, and &quot;wtimeout_reset&quot;.</p> <p>Note that timeout processing is active even when you do not have any outstanding read or write requests: If you plan to keep the connection idle then you should disable the timeout temporarily or ignore the timeout in the corresponding &quot;on_timeout&quot; callback, in which case AnyEvent::Handle will simply restart the timeout.</p> <p>Zero (the default) disables the corresponding timeout.</p> </dd> 
<dt>on_timeout =&gt; $cb-&gt;($handle)</dt> 
 
<dt>on_rtimeout =&gt; $cb-&gt;($handle)</dt> 
 
<dt>on_wtimeout =&gt; $cb-&gt;($handle)</dt> 
<dd>Called whenever the inactivity timeout passes. If you return from this callback, then the timeout will be reset as if some activity had happened, so this condition is not fatal in any way.</dd> 
<dt>rbuf_max =&gt; &lt;bytes&gt;</dt> 
<dd>If defined, then a fatal error will be raised (with $! set to &quot;ENOSPC&quot;) when the read buffer ever (strictly) exceeds this size. This is useful to avoid some forms of denial-of-service attacks. <p>For example, a server accepting connections from untrusted sources should be configured to accept only so-and-so much data that it cannot act on (for example, when expecting a line, an attacker could send an unlimited amount of data without a callback ever being called as long as the line isn't finished).</p> </dd> 
<dt>wbuf_max =&gt; &lt;bytes&gt;</dt> 
<dd>If defined, then a fatal error will be raised (with $! set to &quot;ENOSPC&quot;) when the write buffer ever (strictly) exceeds this size. This is useful to avoid some forms of denial-of-service attacks. <p>Although the units of this parameter is bytes, this is the <i>raw</i> number of bytes not yet accepted by the kernel. This can make a difference when you e.g. use TLS, as TLS typically makes your write data larger (but it can also make it smaller due to compression).</p> <p>As an example of when this limit is useful, take a chat server that sends chat messages to a client. If the client does not read those in a timely manner then the send buffer in the server would grow unbounded.</p> </dd> 
<dt>autocork =&gt; &lt;boolean&gt;</dt> 
<dd>When disabled (the default), &quot;push_write&quot; will try to immediately write the data to the handle if possible. This avoids having to register a write watcher and wait for the next event loop iteration, but can be inefficient if you write multiple small chunks (on the wire, this disadvantage is usually avoided by your kernel's nagle algorithm, see &quot;no_delay&quot;, but this option can save costly syscalls). <p>When enabled, writes will always be queued till the next event loop iteration. This is efficient when you do many small writes per iteration, but less efficient when you do a single write only per iteration (or when the write buffer often is full). It also increases write latency.</p> </dd> 
<dt>no_delay =&gt; &lt;boolean&gt;</dt> 
<dd>When doing small writes on sockets, your operating system kernel might wait a bit for more data before actually sending it out. This is called the Nagle algorithm, and usually it is beneficial. <p>In some situations you want as low a delay as possible, which can be accomplishd by setting this option to a true value.</p> <p>The default is your operating system's default behaviour (most likely enabled). This option explicitly enables or disables it, if possible.</p> </dd> 
<dt>keepalive =&gt; &lt;boolean&gt;</dt> 
<dd>Enables (default disable) the SO_KEEPALIVE option on the stream socket: normally, TCP connections have no time-out once established, so TCP connections, once established, can stay alive forever even when the other side has long gone. TCP keepalives are a cheap way to take down long-lived TCP connections when the other side becomes unreachable. While the default is OS-dependent, TCP keepalives usually kick in after around two hours, and, if the other side doesn't reply, take down the TCP connection some 10 to 15 minutes later. <p>It is harmless to specify this option for file handles that do not support keepalives, and enabling it on connections that are potentially long-lived is usually a good idea.</p> </dd> 
<dt>oobinline =&gt; &lt;boolean&gt;</dt> 
<dd>BSD majorly fucked up the implementation of TCP urgent data. The result is that almost no OS implements TCP according to the specs, and every OS implements it slightly differently. <p>If you want to handle TCP urgent data, then setting this flag (the default is enabled) gives you the most portable way of getting urgent data, by putting it into the stream.</p> <p>Since BSD emulation of OOB data on top of TCP's urgent data can have security implications, AnyEvent::Handle sets this flag automatically unless explicitly specified. Note that setting this flag after establishing a connection <i>may</i> be a bit too late (data loss could already have occurred on BSD systems), but at least it will protect you from most attacks.</p> </dd> 
<dt>read_size =&gt; &lt;bytes&gt;</dt> 
<dd>The initial read block size, the number of bytes this module will try to read during each loop iteration. Each handle object will consume at least this amount of memory for the read buffer as well, so when handling many connections watch out for memory requirements). See also &quot;max_read_size&quot;. Default: 2048.</dd> 
<dt>max_read_size =&gt; &lt;bytes&gt;</dt> 
<dd>The maximum read buffer size used by the dynamic adjustment algorithm: Each time AnyEvent::Handle can read &quot;read_size&quot; bytes in one go it will double &quot;read_size&quot; up to the maximum given by this option. Default: 131072 or &quot;read_size&quot;, whichever is higher.</dd> 
<dt>low_water_mark =&gt; &lt;bytes&gt;</dt> 
<dd>Sets the number of bytes (default: 0) that make up an &quot;empty&quot; write buffer: If the buffer reaches this size or gets even samller it is considered empty. <p>Sometimes it can be beneficial (for performance reasons) to add data to the write buffer before it is fully drained, but this is a rare case, as the operating system kernel usually buffers data as well, so the default is good in almost all cases.</p> </dd> 
<dt>linger =&gt; &lt;seconds&gt;</dt> 
<dd>If this is non-zero (default: 3600), the destructor of the AnyEvent::Handle object will check whether there is still outstanding write data and will install a watcher that will write this data to the socket. No errors will be reported (this mostly matches how the operating system treats outstanding data at socket close time). <p>This will not work for partial TLS data that could not be encoded yet. This data will be lost. Calling the &quot;stoptls&quot; method in time might help.</p> </dd> 
<dt>peername =&gt; $string</dt> 
<dd>A string used to identify the remote site - usually the DNS hostname (<i>not</i> IDN!) used to create the connection, rarely the IP address. <p>Apart from being useful in error messages, this string is also used in TLS peername verification (see &quot;verify_peername&quot; in AnyEvent::TLS). This verification will be skipped when &quot;peername&quot; is not specified or is &quot;undef&quot;.</p> </dd> 
<dt>tls =&gt; &quot;accept&quot; | &quot;connect&quot; | Net::SSLeay::SSL object</dt> 
<dd>When this parameter is given, it enables TLS (SSL) mode, that means AnyEvent will start a TLS handshake as soon as the connection has been established and will transparently encrypt/decrypt data afterwards. <p>All TLS protocol errors will be signalled as &quot;EPROTO&quot;, with an appropriate error message.</p> <p>TLS mode requires Net::SSLeay to be installed (it will be loaded automatically when you try to create a TLS handle): this module doesn't have a dependency on that module, so if your module requires it, you have to add the dependency yourself. If Net::SSLeay cannot be loaded or is too old, you get an &quot;EPROTO&quot; error.</p> <p>Unlike TCP, TLS has a server and client side: for the TLS server side, use &quot;accept&quot;, and for the TLS client side of a connection, use &quot;connect&quot; mode.</p> <p>You can also provide your own TLS connection object, but you have to make sure that you call either &quot;Net::SSLeay::set_connect_state&quot; or &quot;Net::SSLeay::set_accept_state&quot; on it before you pass it to AnyEvent::Handle. Also, this module will take ownership of this connection object.</p> <p>At some future point, AnyEvent::Handle might switch to another TLS implementation, then the option to use your own session object will go away.</p> <p><b>IMPORTANT:</b> since Net::SSLeay &quot;objects&quot; are really only integers, passing in the wrong integer will lead to certain crash. This most often happens when one uses a stylish &quot;tls =&gt; 1&quot; and is surprised about the segmentation fault.</p> <p>Use the &quot;-&gt;starttls&quot; method if you need to start TLS negotiation later.</p> </dd> 
<dt>tls_ctx =&gt; $anyevent_tls</dt> 
<dd>Use the given &quot;AnyEvent::TLS&quot; object to create the new TLS connection (unless a connection object was specified directly). If this parameter is missing (or &quot;undef&quot;), then AnyEvent::Handle will use &quot;AnyEvent::Handle::TLS_CTX&quot;. <p>Instead of an object, you can also specify a hash reference with &quot;key =&gt; value&quot; pairs. Those will be passed to AnyEvent::TLS to create a new TLS context object.</p> </dd> 
<dt>on_starttls =&gt; $cb-&gt;($handle, $success[, $error_message])</dt> 
<dd>This callback will be invoked when the TLS/SSL handshake has finished. If $success is true, then the TLS handshake succeeded, otherwise it failed (&quot;on_stoptls&quot; will not be called in this case). <p>The session in &quot;$handle-&gt;{tls}&quot; can still be examined in this callback, even when the handshake was not successful.</p> <p>TLS handshake failures will not cause &quot;on_error&quot; to be invoked when this callback is in effect, instead, the error message will be passed to &quot;on_starttls&quot;.</p> <p>Without this callback, handshake failures lead to &quot;on_error&quot; being called as usual.</p> <p>Note that you cannot just call &quot;starttls&quot; again in this callback. If you need to do that, start an zero-second timer instead whose callback can then call &quot;-&gt;starttls&quot; again.</p> </dd> 
<dt>on_stoptls =&gt; $cb-&gt;($handle)</dt> 
<dd>When a SSLv3/TLS shutdown/close notify/EOF is detected and this callback is set, then it will be invoked after freeing the TLS session. If it is not, then a TLS shutdown condition will be treated like a normal EOF condition on the handle. <p>The session in &quot;$handle-&gt;{tls}&quot; can still be examined in this callback.</p> <p>This callback will only be called on TLS shutdowns, not when the underlying handle signals EOF.</p> </dd> 
<dt>json =&gt; JSON, JSON::PP or JSON::XS object</dt> 
<dd>This is the json coder object used by the &quot;json&quot; read and write types. <p>If you don't supply it, then AnyEvent::Handle will create and use a suitable one (on demand), which will write and expect UTF-8 encoded JSON texts (either using JSON::XS or JSON). The written texts are guaranteed not to contain any newline character.</p> <p>For security reasons, this encoder will likely <i>not</i> handle numbers and strings, only arrays and objects/hashes. The reason is that originally JSON was self-delimited, but Dougles Crockford thought it was a splendid idea to redefine JSON incompatibly, so this is no longer true.</p> <p>For protocols that used back-to-back JSON texts, this might lead to run-ins, where two or more JSON texts will be interpreted as one JSON text.</p> <p>For this reason, if the default encoder uses JSON::XS, it will default to not allowing anything but arrays and objects/hashes, at least for the foreseeable future (it will change at some point). This might or might not be true for the JSON module, so this might cause a security issue.</p> <p>If you depend on either behaviour, you should create your own json object and pass it in explicitly.</p> </dd> 
<dt>cbor =&gt; CBOR::XS object</dt> 
<dd>This is the cbor coder object used by the &quot;cbor&quot; read and write types. <p>If you don't supply it, then AnyEvent::Handle will create and use a suitable one (on demand), which will write CBOR without using extensions, if possible.</p> <p>Note that you are responsible to depend on the CBOR::XS module if you want to use this functionality, as AnyEvent does not have a dependency on it itself.</p> </dd>
</dl> 
<dl> 
<dt>$fh = $handle-&gt;fh</dt> 
<dd>This method returns the file handle used to create the AnyEvent::Handle object.</dd> 
<dt>$handle-&gt;on_error ($cb)</dt> 
<dd>Replace the current &quot;on_error&quot; callback (see the &quot;on_error&quot; constructor argument).</dd> 
<dt>$handle-&gt;on_eof ($cb)</dt> 
<dd>Replace the current &quot;on_eof&quot; callback (see the &quot;on_eof&quot; constructor argument).</dd> 
<dt>$handle-&gt;on_timeout ($cb)</dt> 
 
<dt>$handle-&gt;on_rtimeout ($cb)</dt> 
 
<dt>$handle-&gt;on_wtimeout ($cb)</dt> 
<dd>Replace the current &quot;on_timeout&quot;, &quot;on_rtimeout&quot; or &quot;on_wtimeout&quot; callback, or disables the callback (but not the timeout) if $cb = &quot;undef&quot;. See the &quot;timeout&quot; constructor argument and method.</dd> 
<dt>$handle-&gt;autocork ($boolean)</dt> 
<dd>Enables or disables the current autocork behaviour (see &quot;autocork&quot; constructor argument). Changes will only take effect on the next write.</dd> 
<dt>$handle-&gt;no_delay ($boolean)</dt> 
<dd>Enables or disables the &quot;no_delay&quot; setting (see constructor argument of the same name for details).</dd> 
<dt>$handle-&gt;keepalive ($boolean)</dt> 
<dd>Enables or disables the &quot;keepalive&quot; setting (see constructor argument of the same name for details).</dd> 
<dt>$handle-&gt;oobinline ($boolean)</dt> 
<dd>Enables or disables the &quot;oobinline&quot; setting (see constructor argument of the same name for details).</dd> 
<dt>$handle-&gt;on_starttls ($cb)</dt> 
<dd>Replace the current &quot;on_starttls&quot; callback (see the &quot;on_starttls&quot; constructor argument).</dd> 
<dt>$handle-&gt;on_stoptls ($cb)</dt> 
<dd>Replace the current &quot;on_stoptls&quot; callback (see the &quot;on_stoptls&quot; constructor argument).</dd> 
<dt>$handle-&gt;rbuf_max ($max_octets)</dt> 
<dd>Configures the &quot;rbuf_max&quot; setting (&quot;undef&quot; disables it).</dd> 
<dt>$handle-&gt;wbuf_max ($max_octets)</dt> 
<dd>Configures the &quot;wbuf_max&quot; setting (&quot;undef&quot; disables it).</dd> 
<dt>$handle-&gt;timeout ($seconds)</dt> 
 
<dt>$handle-&gt;rtimeout ($seconds)</dt> 
 
<dt>$handle-&gt;wtimeout ($seconds)</dt> 
<dd>Configures (or disables) the inactivity timeout. <p>The timeout will be checked instantly, so this method might destroy the handle before it returns.</p> </dd> 
<dt>$handle-&gt;timeout_reset</dt> 
 
<dt>$handle-&gt;rtimeout_reset</dt> 
 
<dt>$handle-&gt;wtimeout_reset</dt> 
<dd>Reset the activity timeout, as if data was received or sent. <p>These methods are cheap to call.</p> </dd>
</dl> <h3>WRITE QUEUE</h3>
<p>AnyEvent::Handle manages two queues per handle, one for writing and one for reading.</p>
<p>The write queue is very simple: you can add data to its end, and AnyEvent::Handle will automatically try to get rid of it for you.</p>
<p>When data could be written and the write buffer is shorter then the low water mark, the &quot;on_drain&quot; callback will be invoked once.</p>
<dl> 
<dt>$handle-&gt;on_drain ($cb)</dt> 
<dd>Sets the &quot;on_drain&quot; callback or clears it (see the description of &quot;on_drain&quot; in the constructor). <p>This method may invoke callbacks (and therefore the handle might be destroyed after it returns).</p> </dd> 
<dt>$handle-&gt;push_write ($data)</dt> 
<dd>Queues the given scalar to be written. You can push as much data as you want (only limited by the available memory and &quot;wbuf_max&quot;), as &quot;AnyEvent::Handle&quot; buffers it independently of the kernel. <p>This method may invoke callbacks (and therefore the handle might be destroyed after it returns).</p> </dd> 
<dt>$handle-&gt;push_write (type =&gt; @args)</dt> 
<dd>Instead of formatting your data yourself, you can also let this module do the job by specifying a type and type-specific arguments. You can also specify the (fully qualified) name of a package, in which case AnyEvent tries to load the package and then expects to find the &quot;anyevent_write_type&quot; function inside (see &quot;custom write types&quot;, below). <p>Predefined types are (if you have ideas for additional types, feel free to drop by and tell us):</p> </dd>
</dl> <dl> 
<dt>netstring =&gt; $string</dt> 
<dd>Formats the given value as netstring (http://cr.yp.to/proto/netstrings.txt, this is not a recommendation to use them).</dd> 
<dt>packstring =&gt; $format, $data</dt> 
<dd>An octet string prefixed with an encoded length. The encoding $format uses the same format as a Perl &quot;pack&quot; format, but must specify a single integer only (only one of &quot;cCsSlLqQiInNvVjJw&quot; is allowed, plus an optional &quot;!&quot;, &quot;&lt;&quot; or &quot;&gt;&quot; modifier).</dd> 
<dt>json =&gt; $array_or_hashref</dt> 
<dd>Encodes the given hash or array reference into a JSON object. Unless you provide your own JSON object, this means it will be encoded to JSON text in UTF-8. <p>The default encoder might or might not handle every type of JSON value - it might be limited to arrays and objects for security reasons. See the &quot;json&quot; constructor attribute for more details.</p> <p>JSON objects (and arrays) are self-delimiting, so if you only use arrays and hashes, you can write JSON at one end of a handle and read them at the other end without using any additional framing.</p> <p>The JSON text generated by the default encoder is guaranteed not to contain any newlines: While this module doesn't need delimiters after or between JSON texts to be able to read them, many other languages depend on them.</p> <p>A simple RPC protocol that interoperates easily with other languages is to send JSON arrays (or objects, although arrays are usually the better choice as they mimic how function argument passing works) and a newline after each JSON text:</p>  <pre>   $handle-&gt;push_write (json =&gt; [&quot;method&quot;, &quot;arg1&quot;, &quot;arg2&quot;]); # whatever
   $handle-&gt;push_write (&quot;\012&quot;);
    </pre> <p>An AnyEvent::Handle receiver would simply use the &quot;json&quot; read type and rely on the fact that the newline will be skipped as leading whitespace:</p>  <pre>   $handle-&gt;push_read (json =&gt; sub { my $array = $_[1]; ... });
    </pre> <p>Other languages could read single lines terminated by a newline and pass this line into their JSON decoder of choice.</p> </dd> 
<dt>cbor =&gt; $perl_scalar</dt> 
<dd>Encodes the given scalar into a CBOR value. Unless you provide your own CBOR::XS object, this means it will be encoded to a CBOR string not using any extensions, if possible. <p>CBOR values are self-delimiting, so you can write CBOR at one end of a handle and read them at the other end without using any additional framing.</p> <p>A simple nd very very fast RPC protocol that interoperates with other languages is to send CBOR and receive CBOR values (arrays are recommended):</p>  <pre>   $handle-&gt;push_write (cbor =&gt; [&quot;method&quot;, &quot;arg1&quot;, &quot;arg2&quot;]); # whatever
    </pre> <p>An AnyEvent::Handle receiver would simply use the &quot;cbor&quot; read type:</p>  <pre>   $handle-&gt;push_read (cbor =&gt; sub { my $array = $_[1]; ... });
    </pre> </dd> 
<dt>storable =&gt; $reference</dt> 
<dd>Freezes the given reference using Storable and writes it to the handle. Uses the &quot;nfreeze&quot; format.</dd>
</dl> 
<dl> 
<dt>$handle-&gt;push_shutdown</dt> 
<dd>Sometimes you know you want to close the socket after writing your data before it was actually written. One way to do that is to replace your &quot;on_drain&quot; handler by a callback that shuts down the socket (and set &quot;low_water_mark&quot; to 0). This method is a shorthand for just that, and replaces the &quot;on_drain&quot; callback with:  <pre>   sub { shutdown $_[0]{fh}, 1 }
    </pre> <p>This simply shuts down the write side and signals an EOF condition to the the peer.</p> <p>You can rely on the normal read queue and &quot;on_eof&quot; handling afterwards. This is the cleanest way to close a connection.</p> <p>This method may invoke callbacks (and therefore the handle might be destroyed after it returns).</p> </dd> 
<dt>custom write types - Package::anyevent_write_type $handle, @args</dt> 
<dd>Instead of one of the predefined types, you can also specify the name of a package. AnyEvent will try to load the package and then expects to find a function named &quot;anyevent_write_type&quot; inside. If it isn't found, it progressively tries to load the parent package until it either finds the function (good) or runs out of packages (bad). <p>Whenever the given &quot;type&quot; is used, &quot;push_write&quot; will the function with the handle object and the remaining arguments.</p> <p>The function is supposed to return a single octet string that will be appended to the write buffer, so you can mentally treat this function as a &quot;arguments to on-the-wire-format&quot; converter.</p> <p>Example: implement a custom write type &quot;join&quot; that joins the remaining arguments using the first one.</p>  <pre>   $handle-&gt;push_write (My::Type =&gt; &quot; &quot;, 1,2,3);
   # uses the following package, which can be defined in the &quot;My::Type&quot; or in
   # the &quot;My&quot; modules to be auto-loaded, or just about anywhere when the
   # My::Type::anyevent_write_type is defined before invoking it.
   package My::Type;
   sub anyevent_write_type {
      my ($handle, $delim, @args) = @_;
      join $delim, @args
   }
    </pre> </dd>
</dl> <h3>READ QUEUE</h3>
<p>AnyEvent::Handle manages two queues per handle, one for writing and one for reading.</p>
<p>The read queue is more complex than the write queue. It can be used in two ways, the &quot;simple&quot; way, using only &quot;on_read&quot; and the &quot;complex&quot; way, using a queue.</p>
<p>In the simple case, you just install an &quot;on_read&quot; callback and whenever new data arrives, it will be called. You can then remove some data (if enough is there) from the read buffer (&quot;$handle-&gt;rbuf&quot;). Or you can leave the data there if you want to accumulate more (e.g. when only a partial message has been received so far), or change the read queue with e.g. &quot;push_read&quot;.</p>
<p>In the more complex case, you want to queue multiple callbacks. In this case, AnyEvent::Handle will call the first queued callback each time new data arrives (also the first time it is queued) and remove it when it has done its job (see &quot;push_read&quot;, below).</p>
<p>This way you can, for example, push three line-reads, followed by reading a chunk of data, and AnyEvent::Handle will execute them in order.</p>
<p>Example 1: EPP protocol parser. EPP sends 4 byte length info, followed by the specified number of bytes which give an XML datagram.</p>

<pre>   # in the default state, expect some header bytes
   $handle-&gt;on_read (sub {
      # some data is here, now queue the length-header-read (4 octets)
      shift-&gt;unshift_read (chunk =&gt; 4, sub {
         # header arrived, decode
         my $len = unpack &quot;N&quot;, $_[1];
         # now read the payload
         shift-&gt;unshift_read (chunk =&gt; $len, sub {
            my $xml = $_[1];
            # handle xml
         });
      });
   });
</pre>
<p>Example 2: Implement a client for a protocol that replies either with &quot;OK&quot; and another line or &quot;ERROR&quot; for the first request that is sent, and 64 bytes for the second request. Due to the availability of a queue, we can just pipeline sending both requests and manipulate the queue as necessary in the callbacks.</p>
<p>When the first callback is called and sees an &quot;OK&quot; response, it will &quot;unshift&quot; another line-read. This line-read will be queued <i>before</i> the 64-byte chunk callback.</p>

<pre>   # request one, returns either &quot;OK + extra line&quot; or &quot;ERROR&quot;
   $handle-&gt;push_write (&quot;request 1\015\012&quot;);
   # we expect &quot;ERROR&quot; or &quot;OK&quot; as response, so push a line read
   $handle-&gt;push_read (line =&gt; sub {
      # if we got an &quot;OK&quot;, we have to _prepend_ another line,
      # so it will be read before the second request reads its 64 bytes
      # which are already in the queue when this callback is called
      # we don't do this in case we got an error
      if ($_[1] eq &quot;OK&quot;) {
         $_[0]-&gt;unshift_read (line =&gt; sub {
            my $response = $_[1];
            ...
         });
      }
   });
   # request two, simply returns 64 octets
   $handle-&gt;push_write (&quot;request 2\015\012&quot;);
   # simply read 64 bytes, always
   $handle-&gt;push_read (chunk =&gt; 64, sub {
      my $response = $_[1];
      ...
   });
</pre>
<dl> 
<dt>$handle-&gt;on_read ($cb)</dt> 
<dd>This replaces the currently set &quot;on_read&quot; callback, or clears it (when the new callback is &quot;undef&quot;). See the description of &quot;on_read&quot; in the constructor. <p>This method may invoke callbacks (and therefore the handle might be destroyed after it returns).</p> </dd> 
<dt>$handle-&gt;rbuf</dt> 
<dd>Returns the read buffer (as a modifiable lvalue). You can also access the read buffer directly as the &quot;-&gt;{rbuf}&quot; member, if you want (this is much faster, and no less clean). <p>The only operation allowed on the read buffer (apart from looking at it) is removing data from its beginning. Otherwise modifying or appending to it is not allowed and will lead to hard-to-track-down bugs.</p> <p>NOTE: The read buffer should only be used or modified in the &quot;on_read&quot; callback or when &quot;push_read&quot; or &quot;unshift_read&quot; are used with a single callback (i.e. untyped). Typed &quot;push_read&quot; and &quot;unshift_read&quot; methods will manage the read buffer on their own.</p> </dd> 
<dt>$handle-&gt;push_read ($cb)</dt> 
 
<dt>$handle-&gt;unshift_read ($cb)</dt> 
<dd>Append the given callback to the end of the queue (&quot;push_read&quot;) or prepend it (&quot;unshift_read&quot;). <p>The callback is called each time some additional read data arrives.</p> <p>It must check whether enough data is in the read buffer already.</p> <p>If not enough data is available, it must return the empty list or a false value, in which case it will be called repeatedly until enough data is available (or an error condition is detected).</p> <p>If enough data was available, then the callback must remove all data it is interested in (which can be none at all) and return a true value. After returning true, it will be removed from the queue.</p> <p>These methods may invoke callbacks (and therefore the handle might be destroyed after it returns).</p> </dd> 
<dt>$handle-&gt;push_read (type =&gt; @args, $cb)</dt> 
 
<dt>$handle-&gt;unshift_read (type =&gt; @args, $cb)</dt> 
<dd>Instead of providing a callback that parses the data itself you can chose between a number of predefined parsing formats, for chunks of data, lines etc. You can also specify the (fully qualified) name of a package, in which case AnyEvent tries to load the package and then expects to find the &quot;anyevent_read_type&quot; function inside (see &quot;custom read types&quot;, below). <p>Predefined types are (if you have ideas for additional types, feel free to drop by and tell us):</p> </dd>
</dl> <dl> 
<dt>chunk =&gt; $octets, $cb-&gt;($handle, $data)</dt> 
<dd>Invoke the callback only once $octets bytes have been read. Pass the data read to the callback. The callback will never be called with less data. <p>Example: read 2 bytes.</p>  <pre>   $handle-&gt;push_read (chunk =&gt; 2, sub {
      say &quot;yay &quot; . unpack &quot;H*&quot;, $_[1];
   });
    </pre> </dd> 
<dt>line =&gt; [$eol, ]$cb-&gt;($handle, $line, $eol)</dt> 
<dd>The callback will be called only once a full line (including the end of line marker, $eol) has been read. This line (excluding the end of line marker) will be passed to the callback as second argument ($line), and the end of line marker as the third argument ($eol). <p>The end of line marker, $eol, can be either a string, in which case it will be interpreted as a fixed record end marker, or it can be a regex object (e.g. created by &quot;qr&quot;), in which case it is interpreted as a regular expression.</p> <p>The end of line marker argument $eol is optional, if it is missing (NOT undef), then &quot;qr|\015?\012|&quot; is used (which is good for most internet protocols).</p> <p>Partial lines at the end of the stream will never be returned, as they are not marked by the end of line marker.</p> </dd> 
<dt>regex =&gt; $accept[, $reject[, $skip], $cb-&gt;($handle, $data)</dt> 
<dd>Makes a regex match against the regex object $accept and returns everything up to and including the match. All the usual regex variables ($1, %+ etc.) from the regex match are available in the callback. <p>Example: read a single line terminated by '\n'.</p>  <pre>   $handle-&gt;push_read (regex =&gt; qr&lt;\n&gt;, sub { ... });
    </pre> <p>If $reject is given and not undef, then it determines when the data is to be rejected: it is matched against the data when the $accept regex does not match and generates an &quot;EBADMSG&quot; error when it matches. This is useful to quickly reject wrong data (to avoid waiting for a timeout or a receive buffer overflow).</p> <p>Example: expect a single decimal number followed by whitespace, reject anything else (not the use of an anchor).</p>  <pre>   $handle-&gt;push_read (regex =&gt; qr&lt;^[0-9]+\s&gt;, qr&lt;[^0-9]&gt;, sub { ... });
    </pre> <p>If $skip is given and not &quot;undef&quot;, then it will be matched against the receive buffer when neither $accept nor $reject match, and everything preceding and including the match will be accepted unconditionally. This is useful to skip large amounts of data that you know cannot be matched, so that the $accept or $reject regex do not have to start matching from the beginning. This is purely an optimisation and is usually worth it only when you expect more than a few kilobytes.</p> <p>Example: expect a http header, which ends at &quot;\015\012\015\012&quot;. Since we expect the header to be very large (it isn't in practice, but...), we use a skip regex to skip initial portions. The skip regex is tricky in that it only accepts something not ending in either \015 or \012, as these are required for the accept regex.</p>  <pre>   $handle-&gt;push_read (regex =&gt;
      qr&lt;\015\012\015\012&gt;,
      undef, # no reject
      qr&lt;^.*[^\015\012]&gt;,
      sub { ... });
    </pre> </dd> 
<dt>netstring =&gt; $cb-&gt;($handle, $string)</dt> 
<dd>A netstring (http://cr.yp.to/proto/netstrings.txt, this is not an endorsement). <p>Throws an error with $! set to EBADMSG on format violations.</p> </dd> 
<dt>packstring =&gt; $format, $cb-&gt;($handle, $string)</dt> 
<dd>An octet string prefixed with an encoded length. The encoding $format uses the same format as a Perl &quot;pack&quot; format, but must specify a single integer only (only one of &quot;cCsSlLqQiInNvVjJw&quot; is allowed, plus an optional &quot;!&quot;, &quot;&lt;&quot; or &quot;&gt;&quot; modifier). <p>For example, DNS over TCP uses a prefix of &quot;n&quot; (2 octet network order), EPP uses a prefix of &quot;N&quot; (4 octtes).</p> <p>Example: read a block of data prefixed by its length in BER-encoded format (very efficient).</p>  <pre>   $handle-&gt;push_read (packstring =&gt; &quot;w&quot;, sub {
      my ($handle, $data) = @_;
   });
    </pre> </dd> 
<dt>json =&gt; $cb-&gt;($handle, $hash_or_arrayref)</dt> 
<dd>Reads a JSON object or array, decodes it and passes it to the callback. When a parse error occurs, an &quot;EBADMSG&quot; error will be raised. <p>If a &quot;json&quot; object was passed to the constructor, then that will be used for the final decode, otherwise it will create a JSON::XS or JSON::PP coder object expecting UTF-8.</p> <p>This read type uses the incremental parser available with JSON version 2.09 (and JSON::XS version 2.2) and above.</p> <p>Since JSON texts are fully self-delimiting, the &quot;json&quot; read and write types are an ideal simple RPC protocol: just exchange JSON datagrams. See the &quot;json&quot; write type description, above, for an actual example.</p> </dd> 
<dt>cbor =&gt; $cb-&gt;($handle, $scalar)</dt> 
<dd>Reads a CBOR value, decodes it and passes it to the callback. When a parse error occurs, an &quot;EBADMSG&quot; error will be raised. <p>If a CBOR::XS object was passed to the constructor, then that will be used for the final decode, otherwise it will create a CBOR coder without enabling any options.</p> <p>You have to provide a dependency to CBOR::XS on your own: this module will load the CBOR::XS module, but AnyEvent does not depend on it itself.</p> <p>Since CBOR values are fully self-delimiting, the &quot;cbor&quot; read and write types are an ideal simple RPC protocol: just exchange CBOR datagrams. See the &quot;cbor&quot; write type description, above, for an actual example.</p> </dd> 
<dt>storable =&gt; $cb-&gt;($handle, $ref)</dt> 
<dd>Deserialises a Storable frozen representation as written by the &quot;storable&quot; write type (BER-encoded length prefix followed by nfreeze'd data). <p>Raises &quot;EBADMSG&quot; error if the data could not be decoded.</p> </dd> 
<dt>tls_detect =&gt; $cb-&gt;($handle, $detect, $major, $minor)</dt> 
<dd>Checks the input stream for a valid SSL or TLS handshake TLSPaintext record without consuming anything. Only SSL version 3 or higher is handled, up to the fictituous protocol 4.x (but both SSL3+ and SSL2-compatible framing is supported). <p>If it detects that the input data is likely TLS, it calls the callback with a true value for $detect and the (on-wire) TLS version as second and third argument ($major is 3, and $minor is 0..4 for SSL 3.0, TLS 1.0, 1.1, 1.2 and 1.3, respectively). If it detects the input to be definitely not TLS, it calls the callback with a false value for $detect.</p> <p>The callback could use this information to decide whether or not to start TLS negotiation.</p> <p>In all cases the data read so far is passed to the following read handlers.</p> <p>Usually you want to use the &quot;tls_autostart&quot; read type instead.</p> <p>If you want to design a protocol that works in the presence of TLS dtection, make sure that any non-TLS data doesn't start with the octet 22 (ASCII SYN, 16 hex) or 128-255 (i.e. highest bit set). The checks this read type does are a bit more strict, but might losen in the future to accommodate protocol changes.</p> <p>This read type does not rely on AnyEvent::TLS (and thus, not on Net::SSLeay).</p> </dd> 
<dt>tls_autostart =&gt; [$tls_ctx, ]$tls</dt> 
<dd>Tries to detect a valid SSL or TLS handshake. If one is detected, it tries to start tls by calling &quot;starttls&quot; with the given arguments. <p>In practise, $tls must be &quot;accept&quot;, or a Net::SSLeay context that has been configured to accept, as servers do not normally send a handshake on their own and ths cannot be detected in this way.</p> <p>See &quot;tls_detect&quot; above for more details.</p> <p>Example: give the client a chance to start TLS before accepting a text line.</p>  <pre>   $hdl-&gt;push_read (tls_autostart =&gt; &quot;accept&quot;);
   $hdl-&gt;push_read (line =&gt; sub {
      print &quot;received &quot;, ($_[0]{tls} ? &quot;encrypted&quot; : &quot;cleartext&quot;), &quot; &lt;$_[1]&gt;\n&quot;;
   });
    </pre> </dd>
</dl> 
<dl> 
<dt>custom read types - Package::anyevent_read_type $handle, $cb, @args</dt> 
<dd>Instead of one of the predefined types, you can also specify the name of a package. AnyEvent will try to load the package and then expects to find a function named &quot;anyevent_read_type&quot; inside. If it isn't found, it progressively tries to load the parent package until it either finds the function (good) or runs out of packages (bad). <p>Whenever this type is used, &quot;push_read&quot; will invoke the function with the handle object, the original callback and the remaining arguments.</p> <p>The function is supposed to return a callback (usually a closure) that works as a plain read callback (see &quot;-&gt;push_read ($cb)&quot;), so you can mentally treat the function as a &quot;configurable read type to read callback&quot; converter.</p> <p>It should invoke the original callback when it is done reading (remember to pass $handle as first argument as all other callbacks do that, although there is no strict requirement on this).</p> <p>For examples, see the source of this module (<i>perldoc -m</i> <i>AnyEvent::Handle</i>, search for &quot;register_read_type&quot;)).</p> </dd> 
<dt>$handle-&gt;stop_read</dt> 
 
<dt>$handle-&gt;start_read</dt> 
<dd>In rare cases you actually do not want to read anything from the socket. In this case you can call &quot;stop_read&quot;. Neither &quot;on_read&quot; nor any queued callbacks will be executed then. To start reading again, call &quot;start_read&quot;. <p>Note that AnyEvent::Handle will automatically &quot;start_read&quot; for you when you change the &quot;on_read&quot; callback or push/unshift a read callback, and it will automatically &quot;stop_read&quot; for you when neither &quot;on_read&quot; is set nor there are any read requests in the queue.</p> <p>In older versions of this module (&lt;= 5.3), these methods had no effect, as TLS does not support half-duplex connections. In current versions they work as expected, as this behaviour is required to avoid certain resource attacks, where the program would be forced to read (and buffer) arbitrary amounts of data before being able to send some data. The drawback is that some readings of the the SSL/TLS specifications basically require this attack to be working, as SSL/TLS implementations might stall sending data during a rehandshake.</p> <p>As a guideline, during the initial handshake, you should not stop reading, and as a client, it might cause problems, depending on your application.</p> </dd> 
<dt>$handle-&gt;starttls ($tls[, $tls_ctx])</dt> 
<dd>Instead of starting TLS negotiation immediately when the AnyEvent::Handle object is created, you can also do that at a later time by calling &quot;starttls&quot;. See the &quot;tls&quot; constructor argument for general info. <p>Starting TLS is currently an asynchronous operation - when you push some write data and then call &quot;-&gt;starttls&quot; then TLS negotiation will start immediately, after which the queued write data is then sent. This might change in future versions, so best make sure you have no outstanding write data when calling this method.</p> <p>The first argument is the same as the &quot;tls&quot; constructor argument (either &quot;connect&quot;, &quot;accept&quot; or an existing Net::SSLeay object).</p> <p>The second argument is the optional &quot;AnyEvent::TLS&quot; object that is used when AnyEvent::Handle has to create its own TLS connection object, or a hash reference with &quot;key =&gt; value&quot; pairs that will be used to construct a new context.</p> <p>The TLS connection object will end up in &quot;$handle-&gt;{tls}&quot;, the TLS context in &quot;$handle-&gt;{tls_ctx}&quot; after this call and can be used or changed to your liking. Note that the handshake might have already started when this function returns.</p> <p>Due to bugs in OpenSSL, it might or might not be possible to do multiple handshakes on the same stream. It is best to not attempt to use the stream after stopping TLS.</p> <p>This method may invoke callbacks (and therefore the handle might be destroyed after it returns).</p> </dd> 
<dt>$handle-&gt;stoptls</dt> 
<dd>Shuts down the SSL connection - this makes a proper EOF handshake by sending a close notify to the other side, but since OpenSSL doesn't support non-blocking shut downs, it is not guaranteed that you can re-use the stream afterwards. <p>This method may invoke callbacks (and therefore the handle might be destroyed after it returns).</p> </dd> 
<dt>$handle-&gt;resettls</dt> 
<dd>This rarely-used method simply resets and TLS state on the handle, usually causing data loss. <p>One case where it may be useful is when you want to skip over the data in the stream but you are not interested in interpreting it, so data loss is no concern.</p> </dd> 
<dt>$handle-&gt;destroy</dt> 
<dd>Shuts down the handle object as much as possible - this call ensures that no further callbacks will be invoked and as many resources as possible will be freed. Any method you will call on the handle object after destroying it in this way will be silently ignored (and it will return the empty list). <p>Normally, you can just &quot;forget&quot; any references to an AnyEvent::Handle object and it will simply shut down. This works in fatal error and EOF callbacks, as well as code outside. It does <i>NOT</i> work in a read or write callback, so when you want to destroy the AnyEvent::Handle object from within such an callback. You <i>MUST</i> call &quot;-&gt;destroy&quot; explicitly in that case.</p> <p>Destroying the handle object in this way has the advantage that callbacks will be removed as well, so if those are the only reference holders (as is common), then one doesn't need to do anything special to break any reference cycles.</p> <p>The handle might still linger in the background and write out remaining data, as specified by the &quot;linger&quot; option, however.</p> </dd> 
<dt>$handle-&gt;destroyed</dt> 
<dd>Returns false as long as the handle hasn't been destroyed by a call to &quot;-&gt;destroy&quot;, true otherwise. <p>Can be useful to decide whether the handle is still valid after some callback possibly destroyed the handle. For example, &quot;-&gt;push_write&quot;, &quot;-&gt;starttls&quot; and other methods can call user callbacks, which in turn can destroy the handle, so work can be avoided by checking sometimes:</p>  <pre>   $hdl-&gt;starttls (&quot;accept&quot;);
   return if $hdl-&gt;destroyed;
   $hdl-&gt;push_write (...
    </pre> <p>Note that the call to &quot;push_write&quot; will silently be ignored if the handle has been destroyed, so often you can just ignore the possibility of the handle being destroyed.</p> </dd> 
<dt>AnyEvent::Handle::TLS_CTX</dt> 
<dd>This function creates and returns the AnyEvent::TLS object used by default for TLS mode. <p>The context is created by calling AnyEvent::TLS without any arguments.</p> </dd>
</dl> <h2>NONFREQUENTLY ASKED QUESTIONS</h2>
<dl> 
<dt>I &quot;undef&quot; the AnyEvent::Handle reference inside my callback and still get further invocations!</dt> 
<dd>That's because AnyEvent::Handle keeps a reference to itself when handling read or write callbacks. <p>It is only safe to &quot;forget&quot; the reference inside EOF or error callbacks, from within all other callbacks, you need to explicitly call the &quot;-&gt;destroy&quot; method.</p> </dd> 
<dt>Why is my &quot;on_eof&quot; callback never called?</dt> 
<dd>Probably because your &quot;on_error&quot; callback is being called instead: When you have outstanding requests in your read queue, then an EOF is considered an error as you clearly expected some data. <p>To avoid this, make sure you have an empty read queue whenever your handle is supposed to be &quot;idle&quot; (i.e. connection closes are O.K.). You can set an &quot;on_read&quot; handler that simply pushes the first read requests in the queue.</p> <p>See also the next question, which explains this in a bit more detail.</p> </dd> 
<dt>How can I serve requests in a loop?</dt> 
<dd>Most protocols consist of some setup phase (authentication for example) followed by a request handling phase, where the server waits for requests and handles them, in a loop. <p>There are two important variants: The first (traditional, better) variant handles requests until the server gets some QUIT command, causing it to close the connection first (highly desirable for a busy TCP server). A client dropping the connection is an error, which means this variant can detect an unexpected detection close.</p> <p>To handle this case, always make sure you have a non-empty read queue, by pushing the &quot;read request start&quot; handler on it:</p>  <pre>   # we assume a request starts with a single line
   my @start_request; @start_request = (line =&gt; sub {
      my ($hdl, $line) = @_;
      ... handle request
      # push next request read, possibly from a nested callback
      $hdl-&gt;push_read (@start_request);
   });
   # auth done, now go into request handling loop
   # now push the first @start_request
   $hdl-&gt;push_read (@start_request);
    </pre> <p>By always having an outstanding &quot;push_read&quot;, the handle always expects some data and raises the &quot;EPIPE&quot; error when the connction is dropped unexpectedly.</p> <p>The second variant is a protocol where the client can drop the connection at any time. For TCP, this means that the server machine may run out of sockets easier, and in general, it means you cannot distinguish a protocl failure/client crash from a normal connection close. Nevertheless, these kinds of protocols are common (and sometimes even the best solution to the problem).</p> <p>Having an outstanding read request at all times is possible if you ignore &quot;EPIPE&quot; errors, but this doesn't help with when the client drops the connection during a request, which would still be an error.</p> <p>A better solution is to push the initial request read in an &quot;on_read&quot; callback. This avoids an error, as when the server doesn't expect data (i.e. is idly waiting for the next request, an EOF will not raise an error, but simply result in an &quot;on_eof&quot; callback. It is also a bit slower and simpler:</p>  <pre>   # auth done, now go into request handling loop
   $hdl-&gt;on_read (sub {
      my ($hdl) = @_;
      # called each time we receive data but the read queue is empty
      # simply start read the request
      $hdl-&gt;push_read (line =&gt; sub {
         my ($hdl, $line) = @_;
         ... handle request
         # do nothing special when the request has been handled, just
         # let the request queue go empty.
      });
   });
    </pre> </dd> 
<dt>I get different callback invocations in TLS mode/Why can't I pause reading?</dt> 
<dd>Unlike, say, TCP, TLS connections do not consist of two independent communication channels, one for each direction. Or put differently, the read and write directions are not independent of each other: you cannot write data unless you are also prepared to read, and vice versa. <p>This means that, in TLS mode, you might get &quot;on_error&quot; or &quot;on_eof&quot; callback invocations when you are not expecting any read data - the reason is that AnyEvent::Handle always reads in TLS mode.</p> <p>During the connection, you have to make sure that you always have a non-empty read-queue, or an &quot;on_read&quot; watcher. At the end of the connection (or when you no longer want to use it) you can call the &quot;destroy&quot; method.</p> </dd> 
<dt>How do I read data until the other side closes the connection?</dt> 
<dd>If you just want to read your data into a perl scalar, the easiest way to achieve this is by setting an &quot;on_read&quot; callback that does nothing, clearing the &quot;on_eof&quot; callback and in the &quot;on_error&quot; callback, the data will be in &quot;$_[0]{rbuf}&quot;:  <pre>   $handle-&gt;on_read (sub { });
   $handle-&gt;on_eof (undef);
   $handle-&gt;on_error (sub {
      my $data = delete $_[0]{rbuf};
   });
    </pre> <p>Note that this example removes the &quot;rbuf&quot; member from the handle object, which is not normally allowed by the API. It is expressly permitted in this case only, as the handle object needs to be destroyed afterwards.</p> <p>The reason to use &quot;on_error&quot; is that TCP connections, due to latencies and packets loss, might get closed quite violently with an error, when in fact all data has been received.</p> <p>It is usually better to use acknowledgements when transferring data, to make sure the other side hasn't just died and you got the data intact. This is also one reason why so many internet protocols have an explicit QUIT command.</p> </dd> 
<dt>I don't want to destroy the handle too early - how do I wait until all data has been written?</dt> 
<dd>After writing your last bits of data, set the &quot;on_drain&quot; callback and destroy the handle in there - with the default setting of &quot;low_water_mark&quot; this will be called precisely when all data has been written to the socket:  <pre>   $handle-&gt;push_write (...);
   $handle-&gt;on_drain (sub {
      AE::log debug =&gt; &quot;All data submitted to the kernel.&quot;;
      undef $handle;
   });
    </pre> <p>If you just want to queue some data and then signal EOF to the other side, consider using &quot;-&gt;push_shutdown&quot; instead.</p> </dd> 
<dt>I want to contact a TLS/SSL server, I don't care about security.</dt> 
<dd>If your TLS server is a pure TLS server (e.g. HTTPS) that only speaks TLS, connect to it and then create the AnyEvent::Handle with the &quot;tls&quot; parameter:  <pre>   tcp_connect $host, $port, sub {
      my ($fh) = @_;
      my $handle = new AnyEvent::Handle
         fh  =&gt; $fh,
         tls =&gt; &quot;connect&quot;,
         on_error =&gt; sub { ... };
      $handle-&gt;push_write (...);
   };
    </pre> </dd> 
<dt>I want to contact a TLS/SSL server, I do care about security.</dt> 
<dd>Then you should additionally enable certificate verification, including peername verification, if the protocol you use supports it (see AnyEvent::TLS, &quot;verify_peername&quot;). <p>E.g. for HTTPS:</p>  <pre>   tcp_connect $host, $port, sub {
      my ($fh) = @_;
       my $handle = new AnyEvent::Handle
          fh       =&gt; $fh,
          peername =&gt; $host,
          tls      =&gt; &quot;connect&quot;,
          tls_ctx  =&gt; { verify =&gt; 1, verify_peername =&gt; &quot;https&quot; },
          ...
    </pre> <p>Note that you must specify the hostname you connected to (or whatever &quot;peername&quot; the protocol needs) as the &quot;peername&quot; argument, otherwise no peername verification will be done.</p> <p>The above will use the system-dependent default set of trusted CA certificates. If you want to check against a specific CA, add the &quot;ca_file&quot; (or &quot;ca_cert&quot;) arguments to &quot;tls_ctx&quot;:</p>  <pre>       tls_ctx  =&gt; {
          verify          =&gt; 1,
          verify_peername =&gt; &quot;https&quot;,
          ca_file         =&gt; &quot;my-ca-cert.pem&quot;,
       },
    </pre> </dd> 
<dt>I want to create a TLS/SSL server, how do I do that?</dt> 
<dd>Well, you first need to get a server certificate and key. You have three options: a) ask a CA (buy one, use cacert.org etc.) b) create a self-signed certificate (cheap. check the search engine of your choice, there are many tutorials on the net) or c) make your own CA (tinyca2 is a nice program for that purpose). <p>Then create a file with your private key (in PEM format, see AnyEvent::TLS), followed by the certificate (also in PEM format). The file should then look like this:</p>  <pre>   -----BEGIN RSA PRIVATE KEY-----
   ...header data
   ... lots of base64'y-stuff
   -----END RSA PRIVATE KEY-----
   -----BEGIN CERTIFICATE-----
   ... lots of base64'y-stuff
   -----END CERTIFICATE-----
    </pre> <p>The important bits are the &quot;PRIVATE KEY&quot; and &quot;CERTIFICATE&quot; parts. Then specify this file as &quot;cert_file&quot;:</p>  <pre>   tcp_server undef, $port, sub {
      my ($fh) = @_;
      my $handle = new AnyEvent::Handle
         fh       =&gt; $fh,
         tls      =&gt; &quot;accept&quot;,
         tls_ctx  =&gt; { cert_file =&gt; &quot;my-server-keycert.pem&quot; },
         ...
    </pre> <p>When you have intermediate CA certificates that your clients might not know about, just append them to the &quot;cert_file&quot;.</p> </dd>
</dl> <h2>SUBCLASSING AnyEvent::Handle</h2>
<p>In many cases, you might want to subclass AnyEvent::Handle.</p>
<p>To make this easier, a given version of AnyEvent::Handle uses these conventions:</p>
<ul> <li>all constructor arguments become object members. <p>At least initially, when you pass a &quot;tls&quot;-argument to the constructor it will end up in &quot;$handle-&gt;{tls}&quot;. Those members might be changed or mutated later on (for example &quot;tls&quot; will hold the TLS connection object).</p> </li> <li>other object member names are prefixed with an &quot;_&quot;. <p>All object members not explicitly documented (internal use) are prefixed with an underscore character, so the remaining non-&quot;_&quot;-namespace is free for use for subclasses.</p> </li> <li>all members not documented here and not prefixed with an underscore are free to use in subclasses. <p>Of course, new versions of AnyEvent::Handle may introduce more &quot;public&quot; member variables, but that's just life. At least it is documented.</p> </li>
</ul> <h2>AUTHOR</h2>
<p>Robin Redeker &quot;&lt;elmex at ta-sa.org&gt;&quot;, Marc Lehmann &lt;schmorp@schmorp.de&gt;.</p>
