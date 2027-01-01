---
title: "POE::Wheel(3)"
name: "poe-wheel"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-wheel/"
description: "POE::Wheel – event-driven mixins for POE::Session"
---

<p>POE::Wheel – event-driven mixins for POE::Session</p> <h2>SYNOPSIS</h2>
<p>This base class has no synopsis. Please consult one of the subclasses instead.</p><h2>DESCRIPTION</h2>
<p>A POE::Wheel object encapsulates a bundle of event handlers that perform a specific task. It also manages the event watchers that trigger those handlers.</p>
<p>Object lifetime is very important for POE wheels. At creation time, most wheels will add anonymous event handlers to the currently active session. In other words, the session that created the wheel is modified to handle new events. Event watchers may also be initialized as necessary to trigger the new handlers. These event watchers are also owned by the session that created the wheel.</p>
<p>Sessions must not expose their wheels to other sessions. Doing so will likely cause problems because wheels are tightly integrated with the sessions that created them. For example, calling <b>put()</b> on a POE::Wheel::ReadWrite instance may enable a write-okay watcher. The handler for this watcher is already defined in the wheel's owner. Calling <b>put()</b> outside that session will enable the write-okay watcher in the wrong session, and the event will never be handled.</p>
<p>Likewise, wheels must be destroyed from within their creator sessions. Otherwise breakage will occur when the wheels' DESTROY methods try to unregister event handlers and watchers from the wrong sessions. To simplify things, it's recommended to store POE::Wheel instances in heaps of the sessions that created them.</p>
<p>For example, creating a POE::Wheel::FollowTail object will register an event handler that periodically polls a file for new information. It will also start the timer that triggers the periodic polling.</p>

<pre>  use POE;
  use POE::Wheel::FollowTail;
  my @files_to_tail = qw( messages maillog security );
  foreach my $filename (@files_to_tail) {
    POE::Session-&gt;create(
      inline_states =&gt; {
        _start =&gt; sub {
          push @{$_[HEAP]{messages}}, POE::Wheel::FollowTail-&gt;new(
            Filename   =&gt; &quot;/var/log/$filename&quot;,
            InputEvent =&gt; &quot;got_input&quot;,
          );
        },
        got_input =&gt; sub {
          print &quot;$filename: $_[ARG0]\n&quot;;
        },
      }
    );
  }
  POE::Kernel-&gt;run();
  exit;
</pre>
<p>As illustrated in the previous example it is possible---sometimes recommended---to create more than one POE::Wheel of a particular type in the same session. A session with multiple wheels may scale better than separate sessions with one wheel apiece. When in doubt, benchmark.</p>
<p>Unlike components (or cheese), wheels do not stand alone. Each wheel must be created by a session in order to register event watchers and handlers within that session. Wheels are thusly tightly coupled to their creator sessions and cannot be passed to other sessions.</p> <h2>FILTERS, AND DRIVERS</h2>
<p>Many wheels perform data transfer operations on filehandles (which, as you probably know, includes sockets, pipes, and just about anything else that can store or transfer data).</p>
<p>To avoid subclass hell, POE::Wheel objects may be customized at creation time by including other objects from the POE::Filter and POE::Driver namespaces.</p> <h3>Filters</h3>
<p>POE &quot;filters&quot; implement data parsers and serializers. For example, POE::Filter::Line parses streams into records separated by some string (the traditional network newline by default). The Line filter also adds record separators to data being output.</p>
<p>POE::Filter::HTTPD is a more complex example. It implements a subset of the server-side of the HTTP protocol. Input streams are parsed into HTTP requests and wrapped in HTTP::Request objects. Server code sends HTTP::Response objects back to the client, which are serialized so they may be sent to a socket.</p>
<p>Most wheels use POE::Filter::Line by default.</p> <h3>Drivers</h3>
<p>POE &quot;drivers&quot; implement strategies for sending data to a filehandle and receiving input from it. A single POE::Wheel class may interact with files, pipes, sockets, or devices by using the appropriate driver.</p>
<p>POE::Driver::SysRW is the only driver that comes with POE. <b>sysread()</b> and <b>syswrite()</b> can handle nearly every kind of stream interaction, so there hasn't been much call for another type of driver.</p> <h2>METHODS</h2>
<p>POE::Wheel defines a common interface that most subclasses use. Subclasses may implement other methods, especially to help perform their unique tasks. If something useful isn't documented here, see the subclass before implementing a feature.</p> <h3>Required Methods</h3>
<p>These methods are required by all subclasses.</p>
<p><i>new LOTS_OF_STUFF</i></p>
<p><b>new()</b> instantiates and initializes a new wheel object and returns it. The new wheel will continue to function for as long as it exists, although other methods may alter the way it functions.</p>
<p>Part of any wheel's construction is the registration of anonymous event handlers to perform wheel-specific tasks. Event watchers are also started to trigger the handlers when relevant activity occurs.</p>
<p>Every wheel has a different purpose and requires different constructor parameters, so LOTS_OF_STUFF is documented in each particular subclass.</p>
<p><i>DESTROY</i></p>
<p>DESTROY is Ye Olde Perl Object Destructor. When the wheel's last strong reference is relinquished, DESTROY triggers the wheel's cleanup. The object removes itself from the session that created it: Active event watchers are stopped, and anonymous event handlers are unregistered.</p>
<p><i>event EVENT_TYPE, EVENT_NAME [, EVENT_TYPE, EVENT_NAME, ....]</i></p>
<p><b>event()</b> changes the events that a wheel will emit. Its parameters are one or more pairs of EVENT_TYPEs and the EVENT_NAMEs to emit when each type of event occurs. If an EVENT_NAME is undefined, then the wheel will stop emitting that type of event. Or the wheel may throw an error if the event type is required.</p>
<p>EVENT_TYPEs differ for each wheel and correspond to the constructor parameters that match /.*Event$/. For example, POE::Wheel::ReadWrite may emit up to five different kinds of event: InputEvent, ErrorEvent, FlushedEvent, HighEvent, LowEvent. The name of each emitted event may be changed at run time.</p>
<p>This example changes the events to emit on new input and when output is flushed. It stops the wheel from emitting events when errors occur.</p>

<pre>  $wheel-&gt;event(
    InputEvent   =&gt; 'new_input_event',
    ErrorEvent   =&gt; undef,
    FlushedEvent =&gt; 'new_flushed_event',
  );
</pre> <h3>I/O Methods</h3>
<p>Wheels that perform input and output may implement some or all of these methods. The <b>put()</b> method is a common omission. Wheels that don't perform output do not have <b>put()</b> methods.</p>
<p><i>put RECORD [, RECORD [, ....]]</i></p>
<p><b>put()</b> sends one or more RECORDs to the wheel for transmitting. Each RECORD is serialized by the wheel's associated POE::Filter so that it will be ready to transmit. The serialized stream may be transmitted immediately by the wheel's POE::Driver object, or it may be buffered in the POE::Driver until it can be flushed to the output filehandle.</p>
<p>Most wheels use POE::Filter::Line and POE::Driver::SysRW by default, so it's not necessary to specify them in most cases.</p> <h3>Class Static Functions</h3>
<p>These functions expose information that is common to all wheels. They are not methods, so they should <b>not</b> be called as methods.</p>

<pre>  my $new_wheel_id = POE::Wheel::allocate_wheel_id();
  POE::Wheel::free_wheel_id($new_wheel_id);
</pre>
<p><i>allocate_wheel_id</i></p>
<p><b>This is not a class method.</b></p>
<p>Every wheel has a unique ID. <b>allocate_wheel_id()</b> returns the next available unique wheel ID. Wheel constructors use it to set their IDs internally.</p>

<pre>  package POE::Wheel::Example;
  use base qw(POE::Wheel);
  sub new {
    # ... among other things ...
    $self-&gt;[MY_WHEEL_ID] = POE::Wheel::allocate_wheel_id();
    return $self;
  }
</pre>
<p>Wheel IDs are used to tell apart events from similarly typed wheels. For example, a multi-file tail utility may handle all file input with the same function. Wheel IDs may be used to tell which wheel generated the InputEvent being handled.</p>
<p>Wheel IDs are often used to store wheel-local state in a session's heap.</p>

<pre>  sub handle_error {
    my $wheel_id = $_[ARG3];
    print &quot;Wheel $wheel_id caught an error.  Shutting it down.\n&quot;;
    delete $_[HEAP]{wheels}{$wheel_id};
  }
</pre>
<p>It is vital for wheels to free their allocated IDs when they are destroyed. POE::Wheel class keeps track of allocated wheel IDs to avoid collisions, and they will remain in memory until freed. See <b>free_wheel_id()</b>.</p>
<p><i>free_wheel_id WHEEL_ID</i></p>
<p><b>This is not a class method.</b></p>
<p><b>free_wheel_id()</b> deallocates a wheel's ID so that it stops consuming memory and may be reused later. This is often called from a wheel's destructor.</p>

<pre>  package POE::Wheel::Example;
  use base qw(POE::Wheel);
  sub DESTROY {
    my $self = shift;
    # ... among other things ...
    POE::Wheel::free_wheel_id($self-&gt;[MY_WHEEL_ID]);
  }
</pre>
<p>Wheel IDs may be reused, although it has never been reported. Two active wheels will never share the same ID, however.</p>
<p><i>ID</i></p>
<p><b>This is usually implemented in the subclass!</b></p>
<p>The <b>ID()</b> method returns a wheel's unique ID. It is commonly used to match events with the wheels which generated them.</p>
<p>Again, this method is not implemented in this class! If it's missing from the subclass, please go pester that module author---thanks!</p> <h2>SEE ALSO</h2>
<p>The SEE ALSO section in POE contains a table of contents covering the entire POE distribution.</p>
<p>POE::Driver - A base class for file access drivers that POE::Wheel may use.</p>
<p>POE::Filter - A base class for data parsers and marshalers that POE::Wheel may use.</p>
<p>POE::Wheel::Curses - Non-blocking input for Curses.</p>
<p>POE::Wheel::FollowTail - Non-blocking file and FIFO monitoring.</p>
<p>POE::Wheel::ListenAccept - Non-blocking server for existing sockets.</p>
<p>POE::Wheel::ReadLine - Non-blocking console input, with full readline support.</p>
<p>POE::Wheel::ReadWrite - Non-blocking stream I/O.</p>
<p>POE::Wheel::Run - Non-blocking process creation and management.</p>
<p>POE::Wheel::SocketFactory - Non-blocking socket creation, supporting most protocols and modes.</p> <h2>BUGS</h2>
<p>It would be nice if wheels were more like proper Unix streams.</p> <h2>AUTHORS &amp; COPYRIGHTS</h2>
<p>Please see POE for more information about authors, contributors, and POE;s licensing.</p>
