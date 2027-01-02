---
title: "IO::Event(3)"
name: "io-event"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-event/"
description: "IO::Event – Tied Filehandles for Nonblocking IO with Object Callbacks"
---

<p>IO::Event – Tied Filehandles for Nonblocking IO with Object Callbacks</p> <h2>SYNOPSIS</h2>
<pre><code> use IO::Event;
 use IO::Event 'emulate_Event';
 use IO::Event 'AnyEvent';
 my $ioe = IO::Event-&gt;new($filehandle);
 my $ioe = IO::Event::Socket::INET-&gt;new( [ARGS] )
 my $ioe = IO::Event::Socket::UNIX-&gt;new( [ARGS] )
 my $timer = IO::Event-&gt;timer(
        [after =&gt; $seconds],
        interval =&gt; $seconds,
        cb =&gt; CODE);
 my $idler = IO::Event-&gt;idle(
        [min =&gt; $seconds], 
        [max =&gt; $seconds],
        [reentrant =&gt; 0],
        cb =&gt; CODE);
 IO::Event::loop();
 IO::Event::unloop_all();</code></pre><h2>DESCRIPTION</h2>
<p>IO::Event provides a object-based callback system for handling nonblocking IO. The design goal is to provide a system that just does the right thing w/o the user needing to think about it much.</p>
<p>All APIs are kept as simple as possible yet at the same time, all functionality is accesible if needed. Simple things are easy. Hard things are possible.</p>
<p>Most of the time file handling syntax will work fine: &quot;&lt;$filehandle&gt;&quot; and &quot;print $filehandle 'stuff'&quot;.</p>
<p>IO::Event provides automatic buffering of output (with a callback to throttle). It provides automatic line-at-a-time input.</p>
<p>After initial setup, call IO::Event::loop().</p>
<p>IO::Event was originally written to use Event. IO::Event still defaults to using Event but it can now use AnyEvent or its own event loop.</p> <h2>CHOOSING AN EVENT HANDLER</h2>
<p>Until you create your first IO::Event object, you can choose which underlying event handler to use. The default is Event. To choose an event handler, use one of the following lines, import &quot;no_emulate_Event&quot;, &quot;emulate_Event&quot;, or &quot;AnyEvent&quot;.</p>

<pre> use IO::Event 'no_emulate_Event'
 use IO::Event 'emulate_Event'
 use IO::Event 'AnyEvent'
</pre>
<p>The &quot;no_emulate_Event&quot; option means: use Event. The &quot;emulate_Event&quot; option means IO::Event should use its own event loop.</p>
<p>Why?</p>
<p>You should use AnyEvent if you want to have compatibility with other event loops. You should use &quot;emulate_Event&quot; if you don't need compatibility with other event loops and you have missing-event bugs when using Event. You should use Event if it works for you.</p>
<p>The APIs are a bit different depending on which event loop you're using.</p> <h3>Event</h3>
<p>To use Event's event loop:</p>

<pre> use IO::Event 'no_emulate_Event';
</pre>
<p>or just:</p>

<pre> use IO::Event
</pre>
<p>IO::Event's definition for loop(), timer(), idle() and unloop_all() all default to the Event version unless &quot;emulate_Event&quot; or &quot;AnyEvent&quot; have been imported. This allows you to easily switch back and forth between Event's API and the others.</p> <h3>AnyEvent</h3>
<p>To use AnyEvent's select loop, import &quot;AnyEvent&quot;.</p>

<pre> use IO::Event 'AnyEvent';
</pre>
<p>You can use AnyEvent's API directly or you can use IO::Event's emulated APIs: IO::Event::loop(), IO::Event::unloop(), IO::Event::timer(), and IO::Event::idle(). These behave like Event's routines of the same name but use AnyEvent underneath.</p>
<p>During testing, using the pure-perl event loop of AnyEvent::Impl::Perl from AnyEvent version 5.271, some read events were dropped. To work around this, a synthetic read-ready event is dispatched for all connected read filehandles every two seconds. Turn this off or adjust its frequency by changing $IO::Event::AnyEvent::lost_event_hack. A numeric value is the time (in seconds) between dispatching read events. A false value turns off this performance-sapping hack.</p>
<p>AnyEvent only provides basic support for <b>idle()</b> events: it promises to invoke them &quot;every now and then&quot;.</p> <h3>&quot;emulate_Event&quot;</h3>
<p>To use IO::Event's own select loop, import &quot;emulate_Event&quot;.</p>

<pre> use IO::Event 'emulate_Event';
</pre>
<p>IO::Event does not provide a complete emulation of everything that Event does. It provides the full timer API:</p>

<pre> my $timer = IO::Event::timer( [ARGS] )
</pre>
<p>instead of</p>

<pre> my $timer = Event::timer( [ARGS] )
</pre>
<p>However it does not provide timer events on filehandles, nor does it provide events for signals, or variable accesses.</p>
<p>Use IO::Event::loop() instead of Event::loop(). Use IO::Event::unloop_all() instead of Event::unloop_all(). Use IO::Event::idle() instead of Event::idle(). It does not provide any other methods or functions from Event. If you need them, please send a patch.</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>IO::Event-&gt;new($filehandle, [ $handler, [ $options ]])</dt> 
<dd>The basic &quot;new&quot; constructor takes a filehandle and returns a psuedo-filehandle. Treat the IO::Event object as a filehandle. Do not use the original filehandle without good reason (let us know if you find a good reason so we can fix the problem). <p>The handler is the class or object where you provide callback functions to handle IO events. It defaults to the package of the calling context.</p> <p>If present, $options is a hash reference with the following possible keys:</p> </dd>
</dl> <dl> 
<dt>description</dt> 
<dd>A text description of this filehandle. Used for debugging and error messages.</dd> 
<dt>read_only</dt> 
<dd>Set to true if this is a read-only filehandle. Do not accept output.</dd> 
<dt>write_only</dt> 
<dd>Set to true if this is a write-only filehandle. Do not attept to read.</dd> 
<dt>autoread</dt> 
<dd>Set to 0 if this should not be an auto-read filehandle.</dd>
</dl> 
<dl> 
<dt>IO::Event::Socket::INET-&gt;new( [ARGS] )</dt> 
<dd>This constructor uses IO::Socket::INET-&gt;<b>new()</b> to create a socket using the ARGS provided. It returns an IO::Event object. <p>The handler defaults as above or can be set with an additional pseudo-parameter for IO::Socket::UNIX-&gt;<b>new()</b>: &quot;Handler&quot;. A description for the socket can be provided with an additional psuedo-parameter: &quot;Description&quot;.</p> </dd> 
<dt>IO::Event::Socket::UNIX-&gt;new( [ARGS] )</dt> 
<dd>This constructor uses IO::Socket::UNIX-&gt;<b>new()</b> to create a socket using the ARGS provided. It returns an IO::Event object. <p>The handler defaults as above or can be set with an additional pseudo-parameter for IO::Socket::UNIX-&gt;<b>new()</b>: &quot;Handler&quot;. A description for the socket can be provided with an additional psuedo-parameter: &quot;Description&quot;.</p> </dd>
</dl> <h2>MANDATORY HANDLERS</h2>
<p>These handler methods must be available in the handler object/class if the situation in which they would be called arises.</p>
<dl> 
<dt>ie_input($handler, $ioe, $input_buffer_reference)</dt> 
<dd>Invoked when there is fresh data in the input buffer. The input can be retrieved via directly reading it from $$input_buffer_reference or via read() from the $ioe filehandle, or by using a variety of standard methods for getting data:  <pre>        &lt;$ioe&gt;                  like IO::Handle
        $ioe-&gt;get()             like Data::LineBuffer
        $ioe-&gt;read()            like IO::Handle
        $ioe-&gt;sysread()         like IO::Handle
        $ioe-&gt;getline()         like IO::Handle
        $ioe-&gt;getlines()        like IO::Handle
        $ioe-&gt;getsome()         see below
        $ioe-&gt;ungets()          like FileHandle::Unget
    </pre> <p>At end-of-file, ie_input will only be invoked once. There may or may not be data in the input buffer.</p> </dd> 
<dt>ie_connection($handler, $ioe)</dt> 
<dd>Invoked when a <b>listen()</b>ing socket is ready to <b>accept()</b>. It should call accept:  <pre>        sub ie_connection
        {
                my ($pkg, $ioe) = @_;
                my $newfh = $ioe-&gt;accept()
        }
    </pre> </dd> 
<dt>ie_read_ready($handler, $ioe, $underlying_file_handle)</dt> 
<dd>If autoreading is turned off then this will be invoked.</dd> 
<dt>ie_werror($handler, $ioe, $output_buffer_reference)</dt> 
<dd>A write error has occured when trying to drain the write buffer. Provide an empty subroutine if you don't care.</dd>
</dl> <h2>OPTIONAL HANDLERS</h2>
<p>These handler methods will be called if they are defined but it is not required that they be defined.</p>
<dl> 
<dt>ie_eof($handler, $ioe, $input_buffer_reference)</dt> 
<dd>This is invoked when the read-side of the filehandle has been closed by its source.</dd> 
<dt>ie_output</dt> 
<dd>This is invoked when data has just been written to the underlying filehandle.</dd> 
<dt>ie_outputdone</dt> 
<dd>This is invoked when all pending data has just been written to the underlying filehandle.</dd> 
<dt>ie_connected</dt> 
<dd>This is invoked when a connect() completes.</dd> 
<dt>ie_connect_failed($handler, $ioe, $error_code)</dt> 
<dd>This is invoked when a connect() fails. For a timeout, the error code will be ETIMEOUT.</dd> 
<dt>ie_died($handler, $ioe, $method, $@)</dt> 
<dd>If another handler calls &quot;die&quot; then ie_died will be called with the IO::Event object, the name of the method just invoked, and the die string. If no <b>ie_died()</b> callback exists then execution will terminate.</dd> 
<dt>ie_timer</dt> 
<dd>This is invoked for timer events.</dd> 
<dt>ie_exception</dt> 
<dd>Invoked when an exceptional condition arises on the underlying filehandle</dd> 
<dt>ie_outputoverflow($handler, $ioe, $overflowing, $output_buffer_reference)</dt> 
<dd>Invoked when there is too much output data and the output buffers are overflowing. You can take some action to generate less output. This will be invoked exactly once (with $overflowing == 1) when there is too much data in the buffer and then exactly once again (with $overflowing == 0) when there is no longer too much data in the buffer.</dd>
</dl> <h2>METHODS</h2>
<p>In addition to methods described in detail below, the following methods behave like their &quot;IO&quot; (mostly &quot;IO::Socket&quot;) counterparts (except for being mostly non-blocking...):</p>

<pre>        connect
        listen
        open
        read
        sysread
        syswrite
        print
        eof
        shutdown
</pre>
<p>Through AUTOLOAD (see the SUBSTITUTED METHODS section) methods are passed to underlying &quot;Event&quot; objects:</p>

<pre>        loop
        unloop
        and many more...
</pre>
<p>Through AUTOLOAD (see the SUBSTITUTED METHODS section) methods are passed to underlying &quot;IO&quot; objects:</p>

<pre>        fileno
        stat
        truncate
        error
        opened
        untaint
        and many more...
</pre>
<p>IO::Event defines its own methods too:</p>
<dl> 
<dt>-&gt;accept($handler, %options)</dt> 
<dd><b>accept()</b> is nearly identical to the normal <b>IO::Socket::accept()</b> method except that instead of optionally passing a class specifier for the new socket, you optionally pass a handler object or class. The returned filehandle is an IO::Event object. <p>Supported options:</p> </dd>
</dl> <dl> 
<dt>description</dt> 
<dd>Sets the description for the new socket</dd> 
<dt>autoread</dt> 
<dd>Set to 0 if you do not want auto-read</dd>
</dl> 
<dl> 
<dt>-&gt;can_read($amount)</dt> 
<dd>Returns true if $amount bytes worth of input is available for reading. Note: this does not return true at EOF so be careful not to hang forever at EOF.</dd> 
<dt>-&gt;getsome($amount)</dt> 
<dd>Returns $amount bytes worth of input or undef if the request can't be filled. Returns what it can at EOF.</dd> 
<dt>-&gt;<b>get()</b></dt> 
<dd><b>get()</b> is like <b>getline()</b> except that it pre-<b>chomp()</b>s the results and assumes the input_record_separator is &quot;\n&quot;. This is like <b>get()</b> from Data::LineBuffer.</dd> 
<dt>-&gt;<b>unget()</b></dt> 
<dd>Push <b>chomp()</b>ed lines back into the input buffer. This is like <b>unget()</b> from Data::LineBuffer.</dd> 
<dt>-&gt;<b>ungetline()</b>, -&gt;<b>xungetc()</b>, -&gt;<b>ungets()</b></dt> 
<dd>This is what <b>ungetc()</b> should be: it pushes a string back into the input buffer. This is unlike IO::Handle-&gt;ungetc which takes an ordinal and pushes one character back into the the input buffer. This is like FileHandle::Unget.</dd> 
<dt>-&gt;handler($new_handler)</dt> 
<dd>Sets the handler object/class if $new_handler is provided. Returns the old handler.</dd> 
<dt>-&gt;<b>filehandle()</b></dt> 
<dd>Returns the underlying &quot;IO::Handle&quot;.</dd> 
<dt>-&gt;<b>event()</b></dt> 
<dd>Returns the underling &quot;Event&quot;.</dd> 
<dt>-&gt;listener($listening)</dt> 
<dd>Used to note that a filehandle is being used to listen for connections (instead of receiving data). A passed parameter of 0 does the opposite. Returns the old value. This is mostly used internally in IO::Event.</dd> 
<dt>-&gt;input_record_separator($new_sep)</dt> 
<dd>IO::Handle doesn't allow input_record_separator's on a per filehandle basis. IO::Event does. If you don't ever set a filehandle's input record separator, then it contineously defaults to the current value of $/. If you set it, then it will use your value and never look at $/ again.</dd> 
<dt>-&gt;readevents($readevents)</dt> 
<dd>Get/set listening for read-ready events on the underlying filehandle. This could be used by ie_outputoverflow to control input flows.</dd> 
<dt>-&gt;output_bufsize($output_bufsize)</dt> 
<dd>Get/set the size of the output buffer.</dd> 
<dt>-&gt;autoread($autoread)</dt> 
<dd>Get/set automatic reading if data when data can be read. Without autoread turned on, the input buffer ins't filled and none of the read methods will work. The point of this is for working with non-data filehandles. This is an experts-only method that kinda defeats the purpose of this module. This would be necessary using <b>recv()</b> to get data.</dd> 
<dt>-&gt;<b>drain()</b></dt> 
<dd>Used to start looking for write-ready events on the underlying filehandle. In normal operation this is handled automatically. Deprecated: use writeevents(1) instead.</dd> 
<dt>-&gt;reentrant($reentrant)</dt> 
<dd>Get/set reentrant callbacks. By default, IO::Event avoids making reentrant callbacks. This is good because your code is less likely to break. This is bad because you won't learn about things right away. For example, you will not learn the the output buffer is overflowing during <b>print()</b>. You'll have to wait for the output buffer to begin draining to find out. This could be a problem.</dd> 
<dt>-&gt;<b>close()</b></dt> 
<dd>If there is output buffered, close will be delayed until the output buffer drains.</dd> 
<dt>-&gt;forceclose</dt> 
<dd>Close close immediately, even if there is output buffered.</dd> 
<dt>-&gt;ie_desc([new description])</dt> 
<dd>Returns (and sets) the text description of the filehandle. For debugging.</dd>
</dl> <h2>TIMER API</h2>
<p>The following timer construction arguments are supported by IO::Event's emulated event loop and IO::Event's API on top of AnyEvent:</p>
<dl> 
<dt>cb</dt> 
<dd>A callback to invoke when the timer goes off. The callback can either be a CODE reference or an array reference. If it's an array reference, the array should be a two element tuple: the first element is an object and the second object is a method to invoke on the object. The only argument to the method call a reference to the timer object:  <pre> my ($object, $method) = @{$timer-&gt;{cb}}
 $object-&gt;$method($timer)
    </pre> </dd> 
<dt>at</dt> 
<dd>A time at which to invoke the callback.</dd> 
<dt>interval</dt> 
<dd>An interval, in seconds between repeat invocations of the callback.</dd> 
<dt>after</dt> 
<dd>The interval until the first invocation of the callback. After that, invoke every <i>interval</i>.</dd>
</dl>
<p>The following methods (from Event) are supported on timer objects: <b>start()</b>, <b>again()</b>, <b>now()</b>, <b>stop()</b>, <b>cancel()</b>, <b>is_cancelled()</b>, <b>is_running()</b>, <b>is_suspended()</b>, pending.</p> <h2>IDLE API</h2>
<p>The following idle construction arguments are supported by IO::Event's emulated event loop and IO::Event's API on top of AnyEvent:</p>
<dl> 
<dt>cb</dt> 
<dd>A callback to invoke when the event loop is idle. The callback can either be a CODE reference or an array reference. If it's an array reference, the array should be a two element tuple: the first element is an object and the second object is a method to invoke on the object.  <pre> my ($object, $method) = @{$timer-&gt;{cb}}
 $object-&gt;$method();
    </pre> </dd> 
<dt>min</dt> 
<dd>The minimum time between invocations of the callback.</dd> 
<dt>max</dt> 
<dd>The maximum time between invocations of the callback.</dd>
</dl>
<p>The following methods (from Event) are supported on idle objects: <b>start()</b>, <b>again()</b>, <b>now()</b>, <b>stop()</b>, <b>cancel()</b>, <b>is_cancelled()</b>, <b>is_running()</b>, <b>is_suspended()</b>, pending.</p> <h2>SUBSTITUED METHODS</h2>
<p>Any method invocations that fail because the method isn't defined in IO::Event will by tried twice more: once using trying for a method on the inner (hidden) filehandle and once more trying for a method on the Event object that's used to create the select loop for this module.</p>
<p>This dispatch is now deprecated with the choice of event handlers.</p> <h2>EXAMPLE SERVER</h2>
<pre>        # This is a tcp line echo server
        my $listener = IO::Event::Socket::INET-&gt;new(
                Listen =&gt; 10,
                Proto =&gt; 'tcp',
                LocalPort =&gt; 2821,
        );
        Event::loop();
        sub ie_connection
        {
                my ($pkg, $lstnr) = @_;
                my $client = $lstnr-&gt;accept();
                printf &quot;accepted connection from %s:%s\n&quot;,
                        $client-&gt;peerhost, $client-&gt;peerport;
        }
        sub ie_input
        {
                my ($pkg, $client, $ibufref) = @_;
                print $client &lt;$client&gt;;
        }
</pre> <h2>SYSREAD and EOF</h2>
<p><b>sysread()</b> is incompatible with <b>eof()</b> because <b>eof()</b> uses <b>getc()</b>. Most of the time this isn't a problem. In other words, some of the time this is a problem: lines go missing.</p>
<p>For this reason, IO::Event never uses <b>sysread()</b>. In fact, if you ask it to do a <b>sysread()</b> it does a <b>read()</b> for you instead.</p>
<p>On the other hand, at the current time no problems with syswrite have come to light and IO::Event uses syswrite and never any other form of write/print etc.</p> <h2>DESTRUCTION</h2>
<p>IO::Event keeps copies of all of its registered filehandles. If you want to close a filehandle, you'll need to actually call close on it.</p> <h2>DATA STRUCTURE</h2>
<p>The filehandle object itself is a funny kind of hash reference. If you want to use it to store your own data, you can. Please don't use hash keys that begin &quot;ie_&quot; or &quot;io_&quot; as those are the prefixes used by &quot;IO::Event&quot; and &quot;IO::Socket&quot;.</p>
<p>The syntax is kinda funny:</p>

<pre>        ${*$filehandle}{'your_hash_key'}
</pre> <h2>SEE ALSO</h2>
<p>For a different API on top of IO::Event, see IO::Event::Callback. It uses IO::Event but provides a simpler and perhaps easier-to-use API.</p>
<p>The following perl modules do something that is kinda similar to what is being done here:</p>
<p>AnyEvent::Handle, AnyEvent::AIO, IO::AIO, IO::Multiplex, IO::NonBlocking, IO::Select Event, POE, POE::Component::Server::TCP, Net::Socket::NonBlock, Net::Server::Multiplex, NetServer::Generic</p>
<p>The API borrows most heavily from IO::Multiplex. IO::Event uses Event.pm and thus can be used in programs that are already using Event or POE.</p>
<p>Since the original writing of IO::Event, AnyEvent has been released and now AnyEvent::AIO and &lt;AnyEvent:Handle&gt; should be considered the only good alternatives to IO::Event.</p>
<p>For an example program using IO::Event, see IO::Event::rinetd which used to be included in this package.</p> <h2>BUGS</h2>
<p>The test suite only covers 40% of the code. The module is used by its author and seems solid.</p> <h2>LICENSE</h2>
<p>Copyright (C) 2002-2009 David Muir Sharnoff &lt;muir@idiom.org&gt;. Copyright (C) 2011-2013 Google, Inc. This module may be used/copied/etc on the same terms as Perl itself.</p>
<p>This module is packaged for Fedora by Emmanuel Seyman &lt;emmanuel@seyman.fr&gt;</p>
