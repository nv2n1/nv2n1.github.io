---
title: "POE::Wheel::ReadWrite(3)"
name: "poe-wheel-readwrite"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-wheel-readwrite/"
description: "POE::Wheel::ReadWrite – non-blocking buffered I/O mix-in for POE::Session"
---

<p>POE::Wheel::ReadWrite – non-blocking buffered I/O mix-in for POE::Session</p> <h2>SYNOPSIS</h2>
<pre><code>  #!perl
  use warnings;
  use strict;
  use IO::Socket::INET;
  use POE qw(Wheel::ReadWrite);
  POE::Session-&gt;create(
    inline_states =&gt; {
      _start =&gt; sub {
        # Note: IO::Socket::INET will block.  We recommend
        # POE::Wheel::SocketFactory or POE::Component::Client::TCP if
        # blocking is contraindicated.
        $_[HEAP]{client} = POE::Wheel::ReadWrite-&gt;new(
          Handle =&gt; IO::Socket::INET-&gt;new(
            PeerHost =&gt; 'www.yahoo.com',
            PeerPort =&gt; 80,
          ),
          InputEvent =&gt; 'on_remote_data',
          ErrorEvent =&gt; 'on_remote_fail',
        );
        print "Connected.  Sending request...\n";
        $_[HEAP]{client}-&gt;put(
          "GET / HTTP/0.9",
          "Host: www.yahoo.com",
          "",
        );
      },
      on_remote_data =&gt; sub {
        print "Received: $_[ARG0]\n";
      },
      on_remote_fail =&gt; sub {
        print "Connection failed or ended.  Shutting down...\n";
        delete $_[HEAP]{client};
      },
    },
  );
  POE::Kernel-&gt;run();
  exit;</code></pre><h2>DESCRIPTION</h2>
<p>POE::Wheel::ReadWrite encapsulates a common design pattern: dealing with buffered I/O in a non-blocking, event driven fashion.</p>
<p>The pattern goes something like this:</p>
<p>Given a filehandle, watch it for incoming data. When notified of incoming data, read it, buffer it, and parse it according to some low-level protocol (such as line-by-line). Generate higher-level &quot;here be lines&quot; events, one per parsed line.</p>
<p>In the other direction, accept whole chunks of data (such as lines) for output. Reformat them according to some low-level protocol (such as by adding newlines), and buffer them for output. Flush the buffered data when the filehandle is ready to transmit it.</p> <h2>PUBLIC METHODS</h2> <h3>Constructor</h3>
<p>POE::Wheel subclasses tend to perform a lot of setup so that they run lighter and faster. POE::Wheel::ReadWrite's constructor is no exception.</p>
<p><i>new</i></p>
<p><b>new()</b> creates and returns a new POE:Wheel::ReadWrite instance. Under most circumstances, the wheel will continue to read/write to one or more filehandles until it's destroyed.</p>
<p>Handle</p>
<p>Handle defines the filehandle that a POE::Wheel::ReadWrite object will read from and write to. The &quot;SYNOPSIS&quot; includes an example using Handle.</p>
<p>A single POE::Wheel::ReadWrite object can read from and write to different filehandles. See &quot;InputHandle&quot; for more information and an example.</p>
<p>InputHandle</p>
<p>InputHandle and OutputHandle may be used to specify different handles for input and output. For example, input may be from STDIN and output may go to STDOUT:</p>

<pre>  $_[HEAP]{console} = POE::Wheel::ReadWrite-&gt;new(
    InputHandle =&gt; \*STDIN,
    OutputHandle =&gt; \*STDOUT,
    InputEvent =&gt; &quot;console_input&quot;,
  );
</pre>
<p>InputHandle and OutputHandle may not be used with Handle.</p>
<p>OutputHandle</p>
<p>InputHandle and OutputHandle may be used to specify different handles for input and output. Please see &quot;InputHandle&quot; for more information and an example.</p>
<p>Driver</p>
<p>Driver specifies how POE::Wheel::ReadWrite will actually read from and write to its filehandle or filehandles. Driver must be an object that inherits from POE::Driver.</p>
<p>POE::Driver::SysRW, which implements <b>sysread()</b> and <b>syswrite()</b>, is the default. It's used in nearly all cases, so there's no point in specifying it.</p>
<p>Filter</p>
<p>Filter is the parser that POE::Wheel::ReadWrite will used to recognize input data and the serializer it uses to prepare data for writing. It defaults to a new POE::Filter::Line instance since many network protocols are line based.</p>
<p>InputFilter</p>
<p>InputFilter and OutputFilter may be used to specify different filters for input and output.</p>
<p>OutputFilter</p>
<p>InputFilter and OutputFilter may be used to specify different filters for input and output. Please see &quot;InputFilter&quot; for more information and an example.</p>
<p>InputEvent</p>
<p>InputEvent specifies the name of the event that will be sent for every complete input unit (as parsed by InputFilter or Filter).</p>
<p>Every input event includes two parameters:</p>
<p>&quot;ARG0&quot; contains the parsed input unit, and &quot;ARG1&quot; contains the unique ID for the POE::Wheel::ReadWrite object that generated the event.</p>
<p>InputEvent is optional. If omitted, the POE::Wheel::ReadWrite object will not watch its Handle or InputHandle for input, and no input events will be generated.</p>
<p>A sample InputEvent handler:</p>

<pre>  sub handle_input {
    my ($heap, $input, $wheel_id) = @_[HEAP, ARG0, ARG1];
    print &quot;Echoing input from wheel $wheel_id: $input\n&quot;;
    $heap-&gt;{wheel}-&gt;put($input); # Put... the input... beck!
  }
</pre>
<p>FlushedEvent</p>
<p>FlushedEvent specifies the event that a POE::Wheel::ReadWrite object will emit whenever its output buffer transitions from containing data to becoming empty.</p>
<p>FlushedEvent comes with a single parameter: &quot;ARG0&quot; contains the unique ID for the POE::Wheel::ReadWrite object that generated the event. This may be used to match the event to a particular wheel.</p>
<p>&quot;Flushed&quot; events are often used to shut down I/O after a &quot;goodbye&quot; message has been sent. For example, the following <b>input_handler()</b> responds to &quot;quit&quot; by instructing the wheel to say &quot;Goodbye.&quot; and then to send a &quot;shutdown&quot; event when that has been flushed to the socket.</p>

<pre>  sub handle_input {
    my ($input, $wheel_id) = @_[ARG0, ARG1];
    my $wheel = $_[HEAP]{wheel}{$wheel_id};
    if ($input eq &quot;quit&quot;) {
      $wheel-&gt;event( FlushedEvent =&gt; &quot;shutdown&quot; );
      $wheel-&gt;put(&quot;Goodbye.&quot;);
    }
    else {
      $wheel-&gt;put(&quot;Echo: $input&quot;);
    }
  }
</pre>
<p>Here's the shutdown handler. It just destroys the wheel to end the connection:</p>

<pre>  sub handle_flushed {
    my $wheel_id = $_[ARG0];
    delete $_[HEAP]{wheel}{$wheel_id};
  }
</pre>
<p>ErrorEvent</p>
<p>ErrorEvent names the event that a POE::Wheel::ReadWrite object will emit whenever an error occurs. Every ErrorEvent includes four parameters:</p>
<p>&quot;ARG0&quot; describes what failed, either &quot;read&quot; or &quot;write&quot;. It doesn't name a particular function since POE::Wheel::ReadWrite delegates actual reading and writing to a POE::Driver object.</p>
<p>&quot;ARG1&quot; and &quot;ARG2&quot; hold numeric and string values for $! at the time of failure. Applicatin code cannot test $! directly since its value may have changed between the time of the error and the time the error event is dispatched.</p>
<p>&quot;ARG3&quot; contains the wheel's unique ID. The wheel's ID is used to differentiate between many wheels managed by a single session.</p>
<p>ErrorEvent may also indicate EOF on a FileHandle by returning operation &quot;read&quot; error 0. For sockets, this means the remote end has closed the connection.</p>
<p>A sample ErrorEvent handler:</p>

<pre>  sub error_state {
    my ($operation, $errnum, $errstr, $id) = @_[ARG0..ARG3];
    if ($operation eq &quot;read&quot; and $errnum == 0) {
      print &quot;EOF from wheel $id\n&quot;;
    }
    else {
      warn &quot;Wheel $id encountered $operation error $errnum: $errstr\n&quot;;
    }
    delete $_[HEAP]{wheels}{$id}; # shut down that wheel
  }
</pre>
<p>HighEvent</p>
<p>HighEvent and LowEvent are used along with HighMark and LowMark to control the flow of streamed output.</p>
<p>A HighEvent is sent when the output buffer of a POE::Wheel::ReadWrite object exceeds a certain size (the &quot;high water&quot; mark, or HighMark). This advises an application to stop streaming output. POE and Perl really don't care if the application continues, but it's possible that the process may run out of memory if a buffer grows without bounds.</p>
<p>A POE::Wheel::ReadWrite object will continue to flush its buffer even after an application stops streaming data, until the buffer is empty. Some streaming applications may require the buffer to always be primed with data, however. For example, a media server would encounter stutters if it waited for a FlushedEvent before sending more data.</p>
<p>LowEvent solves the stutter problem. A POE::Wheel::ReadWrite object will send a LowEvent when its output buffer drains below a certain level (the &quot;low water&quot; mark, or LowMark). This notifies an application that the buffer is small enough that it may resume streaming.</p>
<p>The stutter problem is solved because the output buffer never quite reaches empty.</p>
<p>HighEvent and LowEvent are edge-triggered, not level-triggered. This means they are emitted once whenever a POE::Wheel::ReadWrite object's output buffer crosses the HighMark or LowMark. If an application continues to <b>put()</b> data after the HighMark is reached, it will not cause another HighEvent to be sent.</p>
<p>HighEvent is generally not needed. The <b>put()</b> method will return the high watermark state: true if the buffer is at or above the high watermark, or false if the buffer has room for more data. Here's a quick way to prime a POE::Wheel::ReadWrite object's output buffer:</p>

<pre>  1 while not $_[HEAP]{readwrite}-&gt;put(get_next_data());
</pre>
<p>POE::Wheel::ReadWrite objects always start in a low-water state.</p>
<p>HighEvent and LowEvent are optional. Omit them if flow control is not needed.</p>
<p>LowEvent</p>
<p>HighEvent and LowEvent are used along with HighMark and LowMark to control the flow of streamed output. Please see &quot;HighEvent&quot; for more information and examples.</p> <h3>put RECORDS</h3>
<p><b>put()</b> accepts a list of RECORDS, which will be serialized by the wheel's Filter and buffered and written by its Driver.</p>
<p><b>put()</b> returns true if a HighMark has been set and the Driver's output buffer has reached or exceeded the limit. False is returned if HighMark has not been set, or if the Driver's buffer is smaller than that limit.</p>
<p><b>put()</b>'s return value is purely advisory; an application may continue buffering data beyond the HighMark---at the risk of exceeding the process' memory limits. Do not use &quot;&lt;1 while not $wheel-&quot;<b>put()</b>&gt;&gt; syntax if HighMark isn't set: the application will fail spectacularly!</p> <h3>event EVENT_TYPE =&gt; EVENT_NAME, ...</h3>
<p><b>event()</b> allows an application to modify the events emitted by a POE::Wheel::ReadWrite object. All constructor parameters ending in &quot;Event&quot; may be changed at run time: &quot;InputEvent&quot;, &quot;FlushedEvent&quot;, &quot;ErrorEvent&quot;, &quot;HighEvent&quot;, and &quot;LowEvent&quot;.</p>
<p>Setting an event to undef will disable the code within the wheel that generates the event. So for example, stopping InputEvent will also stop reading from the filehandle. &quot;pause_input&quot; and &quot;resume_input&quot; may be a better way to manage input events, however.</p> <h3>set_filter POE_FILTER</h3>
<p><b>set_filter()</b> changes the way a POE::Wheel::ReadWrite object parses input and serializes output. Any pending data that has not been dispatched to the application will be parsed with the new POE_FILTER. Information that has been <b>put()</b> but not flushed will not be reserialized.</p>
<p><b>set_filter()</b> performs the same act as calling <b>set_input_filter()</b> and <b>set_output_filter()</b> with the same POE::Filter object.</p>
<p>Switching filters can be tricky. Please see the discussion of <b>get_pending()</b> in POE::Filter. Some filters may not support being dynamically loaded or unloaded.</p> <h3>set_input_filter POE_FILTER</h3>
<p><b>set_input_filter()</b> changes a POE::Wheel::ReadWrite object's input filter while leaving the output filter unchanged. This alters the way data is parsed without affecting how it's serialized for output.</p> <h3>set_output_filter POE_FILTER</h3>
<p><b>set_output_filter()</b> changes how a POE::Wheel::ReadWrite object serializes its output but does not affect the way data is parsed.</p> <h3>get_input_filter</h3>
<p><b>get_input_filter()</b> returns the POE::Filter object currently used by a POE::Wheel::ReadWrite object to parse incoming data. The returned object may be introspected or altered via its own methods.</p>
<p>There is no <b>get_filter()</b> method because there is no sane return value when input and output filters differ.</p> <h3>get_output_filter</h3>
<p><b>get_output_filter()</b> returns the POE::Filter object currently used by a POE::Wheel::ReadWrite object to serialize outgoing data. The returned object may be introspected or altered via its own methods.</p>
<p>There is no <b>get_filter()</b> method because there is no sane return value when input and output filters differ.</p> <h3>set_high_mark HIGH_MARK_OCTETS</h3>
<p>Sets the high water mark---the number of octets that designates a &quot;full enough&quot; output buffer. A POE::Wheel::ReadWrite object will emit a HighEvent when its output buffer expands to reach this point. All <b>put()</b> calls will return true when the output buffer is equal or greater than HIGH_MARK_OCTETS.</p>
<p>Both HighEvent and <b>put()</b> indicate that it's unsafe to continue writing when the output buffer expands to at least HIGH_MARK_OCTETS.</p> <h3>set_low_mark LOW_MARK_OCTETS</h3>
<p>Sets the low water mark---the number of octets that designates an &quot;empty enough&quot; output buffer. This event lets an application know that it's safe to resume writing again.</p>
<p>POE::Wheel::ReadWrite objects will emit a LowEvent when their output buffers shrink to LOW_MARK_OCTETS after having reached HIGH_MARK_OCTETS.</p> <h3>ID</h3>
<p><b>ID()</b> returns a POE::Wheel::ReadWrite object's unique ID. <b>ID()</b> is usually called after the object is created so that the object may be stashed by its ID. Events generated by the POE::Wheel::ReadWrite object will include the ID of the object, so that they may be matched back to their sources.</p> <h3>pause_input</h3>
<p><b>pause_input()</b> instructs a POE::Wheel::ReadWrite object to stop watching for input, and thus stop emitting InputEvent events. It's much more efficient than destroying the object outright, especially if an application intends to <b>resume_input()</b> later.</p> <h3>resume_input</h3>
<p><b>resume_input()</b> turns a POE::Wheel::ReadWrite object's input watcher back on. It's used to resume watching for input, and thus resume sending InputEvent events. <b>pause_input()</b> and <b>resume_input()</b> implement a form of input flow control, driven by the application itself.</p> <h3>get_input_handle</h3>
<p><b>get_input_handle()</b> returns the filehandle being watched for input.</p>
<p>Manipulating filehandles that are managed by POE may cause nasty side effects, which may change from one POE release to the next. Please use caution.</p> <h3>get_output_handle</h3>
<p><b>get_output_handle()</b> returns the filehandle being watched for output.</p>
<p>Manipulating filehandles that are managed by POE may cause nasty side effects, which may change from one POE release to the next. Please use caution.</p> <h3>shutdown_input</h3>
<p>Call shutdown($fh,0) on a POE::Wheel::ReadWrite object's input filehandle. This only works for sockets; nothing will happen for other types of filehandle.</p>
<p>Occasionally, the POE::Wheel::ReadWrite object will stop monitoring its input filehandle for new data. This occurs regardless of the filehandle type.</p> <h3>shutdown_output</h3>
<p>Call shutdown($fh,1) on a POE::Wheel::ReadWrite object's output filehandle. This only works for sockets; nothing will happen for other types of filehandle.</p>
<p>Occasionally, the POE::Wheel::ReadWrite object will stop monitoring its output filehandle for new data. This occurs regardless of the filehandle type.</p> <h3>get_driver_out_octets</h3>
<p>POE::Driver objects contain output buffers that are flushed asynchronously. <b>get_driver_out_octets()</b> returns the number of octets remaining in the wheel's driver's output buffer.</p> <h3>get_driver_out_messages</h3>
<p>POE::Driver objects' output buffers may be message based. Every <b>put()</b> call may be buffered individually. <b>get_driver_out_messages()</b> will return the number of pending <b>put()</b> messages that remain to be sent.</p>
<p>Stream-based drivers will simply return 1 if any data remains to be flushed. This is because they operate with one potentially large message.</p> <h3>flush</h3>
<p><b>flush()</b> manually attempts to flush a wheel's output in a synchronous fashion. This can be used to flush small messages. Note, however, that complete flushing is not guaranteed---to do so would mean potentially blocking indefinitely, which is undesirable in most POE applications.</p>
<p>If an application must guarantee a full buffer flush, it may loop <b>flush()</b> calls:</p>

<pre>  $wheel-&gt;flush() while $wheel-&gt;get_driver_out_octets();
</pre>
<p>However it would be prudent to check for errors as well. A <b>flush()</b> failure may be permanent, and an infinite loop is probably not what most developers have in mind here.</p>
<p>It should be obvious by now that <b>this method is experimental</b>. Its behavior may change or it may disappear outright. Please let us know whether it's useful.</p> <h2>SEE ALSO</h2>
<p>POE::Wheel describes wheels in general.</p>
<p>The SEE ALSO section in POE contains a table of contents covering the entire POE distribution.</p> <h2>BUGS</h2>
<p>None known.</p> <h2>AUTHORS &amp; COPYRIGHTS</h2>
<p>Please see POE for more information about authors and contributors.</p>
