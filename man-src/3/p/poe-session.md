---
title: "POE::Session(3)"
name: "poe-session"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-session/"
description: "POE::Session – a generic event-driven task"
---

<p>POE::Session – a generic event-driven task</p> <h2>SYNOPSIS</h2>
<pre><code>  use POE; # auto-includes POE::Kernel and POE::Session
  POE::Session-&gt;create(
    inline_states =&gt; {
      _start =&gt; sub { $_[KERNEL]-&gt;yield("next") },
      next   =&gt; sub {
        print "tick...\n";
        $_[KERNEL]-&gt;delay(next =&gt; 1);
      },
    },
  );
  POE::Kernel-&gt;run();
  exit;</code></pre><p>POE::Session can also dispatch to object and class methods through "object_states" and "package_states" callbacks.</p><h2>DESCRIPTION</h2>
<p>POE::Session and its subclasses translate events from POE::Kernel's generic dispatcher into the particular calling conventions suitable for application code. In design pattern parlance, POE::Session classes are adapters between POE::Kernel and application code.</p>
<p>The sessions that POE::Kernel manages are more like generic task structures. Unfortunately these two disparate concepts have virtually identical names.</p> <h3>A note on nomenclature</h3>
<p>This documentation will refer to event handlers as &quot;states&quot; in certain unavoidable situations. Sessions were originally meant to be event-driven state machines, but their purposes evolved over time. Some of the legacy vocabulary lives on in the API for backward compatibility, however.</p>
<p>Confusingly, POE::NFA is a class for implementing actual event-driven state machines. Its documentation uses &quot;state&quot; in the proper sense.</p> <h2>USING POE::Session</h2>
<p>POE::Session has two main purposes. First, it maps event names to the code that will handle them. Second, it maps a consistent event dispatch interface to those handlers.</p>
<p>Consider the &quot;SYNOPSIS&quot; for example. A POE::Session instance is created with two &quot;inline_states&quot;, each mapping an event name (&quot;_start&quot; and &quot;next&quot;) to an inline subroutine. POE::Session ensures that &quot;$_[KERNEL]&quot; and so on are meaningful within an event handler.</p>
<p>Event handlers may also be object or class methods, using &quot;object_states&quot; and &quot;package_states&quot; respectively. The <b>create()</b> syntax is different than for &quot;inline_states&quot;, but the calling convention is nearly identical.</p>
<p>Notice that the created POE::Session object has not been saved to a variable. The new POE::Session object gives itself to POE::Kernel, which then manages it and all the resources it uses.</p>
<p>It's possible to keep references to new POE::Session objects, but it's not usually necessary. If an application is not careful about cleaning up these references you will create circular references, which will leak memory when POE::Kernel would normally destroy the POE::Session object. It is recommended that you keep the session's ID instead.</p> <h3>POE::Session's Calling Convention</h3>
<p>The biggest syntactical hurdle most people have with POE is POE::Session's unconventional calling convention. For example:</p>

<pre>  sub handle_event {
    my ($kernel, $heap, $parameter) = @_[KERNEL, HEAP, ARG0];
    ...;
  }
</pre>
<p>Or the use of $_[KERNEL], $_[HEAP] and $_[ARG0] inline, as is done in most examples.</p>
<p>What's going on here is rather basic. Perl passes parameters into subroutines or methods using the @_ array. &quot;KERNEL&quot;, &quot;HEAP&quot;, &quot;ARG0&quot; and others are constants exported by POE::Session (which is included for free when a program uses POE).</p>
<p>So $_[KERNEL] is an event handler's KERNELth parameter. @_[HEAP, ARG0] is a slice of @_ containing the HEAPth and ARG0th parameters.</p>
<p>While this looks odd, it's perfectly plain and legal Perl syntax. POE uses it for a few reasons:</p>
<dl> 
<dt>1.</dt> 
<dd>In the common case, passing parameters in @_ is faster than passing hash or array references and then dereferencing them in the handler.</dd> 
<dt>2.</dt> 
<dd>Typos in hash-based parameter lists are either subtle run-time errors or requires constant run-time checking. Constants are either known at compile time, or are clear compile-time errors.</dd> 
<dt>3.</dt> 
<dd>Referencing @_ offsets by constants allows parameters to move in the future without breaking application code.</dd> 
<dt>4.</dt> 
<dd>Most event handlers don't need all of @_. Slices allow handlers to use only the parameters they're interested in.</dd>
</dl> <h3>POE::Session Parameters</h3>
<p>Event handlers receive most of their run-time context in up to nine callback parameters. POE::Kernel provides many of them.</p>
<p><i>$_</i><i>[OBJECT]</i></p>
<p>$_[OBJECT] is $self for event handlers that are an object method. It is the class (package) name for class-based event handlers. It is undef for plain coderef callbacks, which have no special $self-ish value.</p>
<p>&quot;OBJECT&quot; is always zero, since $_[0] is always $self or $class in object and class methods. Coderef handlers are called with an &quot;undef&quot; placeholder in $_[0] so that the other offsets remain valid.</p>
<p>It's often useful for method-based event handlers to call other methods in the same object. $_[OBJECT] helps this happen.</p>

<pre>  sub ui_update_everything {
    my $self = $_[OBJECT];
    $self-&gt;update_menu();
    $self-&gt;update_main_window();
    $self-&gt;update_status_line();
  }
</pre>
<p>You may also use method inheritance. Here we invoke $self-&gt;a_method(@_). Since Perl's &quot;-&gt;&quot; operator unshifts $self onto the beginning of @_, we must first shift a copy off to maintain POE's parameter offsets:</p>

<pre>  sub a_method {
    my $self = shift;
    $self-&gt;SUPER::a_method( @_ );
    # ... more work ...
  }
</pre>
<p><i>$_</i><i>[SESSION]</i></p>
<p>$_[SESSION] is a reference to the current session object. This lets event handlers access their session's methods. Programs may also compare $_[SESSION] to $_[SENDER] to verify that intra-session events did not come from other sessions.</p>
<p>$_[SESSION] may also be used as the destination for intra-session <b>post()</b> and <b>call()</b>. <b>yield()</b> is marginally more convenient and efficient than &quot;post($_[SESSION], ...)&quot; however.</p>
<p>It is bad form to access another session directly. The recommended approach is to manipulate a session through an event handler.</p>

<pre>  sub enable_trace {
    my $previous_trace = $_[SESSION]-&gt;option( trace =&gt; 1 );
    my $id = $_[SESSION]-&gt;ID;
    if ($previous_trace) {
      print &quot;Session $id: dispatch trace is still on.\n&quot;;
    }
    else {
      print &quot;Session $id: dispatch trace has been enabled.\n&quot;;
    }
  }
</pre>
<p><i>$_</i><i>[KERNEL]</i></p>
<p>The KERNELth parameter is always a reference to the application's singleton POE::Kernel instance. It is most often used to call POE::Kernel methods from event handlers.</p>

<pre>  # Set a 10-second timer.
  $_[KERNEL]-&gt;delay( time_is_up =&gt; 10 );
</pre>
<p><i>$_</i><i>[HEAP]</i></p>
<p>Every POE::Session object contains its own variable namespace known as the session's &quot;HEAP&quot;. It is modeled and named after process memory heaps (not priority heaps). Heaps are by default anonymous hash references, but they may be initialized in <b>create()</b> to be almost anything. POE::Session itself never uses $_[HEAP], although some POE components do.</p>
<p>Heaps do not overlap between sessions, although <b>create()</b>'s &quot;heap&quot; parameter can be used to make this happen.</p>
<p>These two handlers time the lifespan of a session:</p>

<pre>  sub _start_handler {
    $_[HEAP]{ts_start} = time();
  }
  sub _stop_handler {
    my $time_elapsed = time() - $_[HEAP]{ts_start};
    print &quot;Session &quot;, $_[SESSION]-&gt;ID, &quot; elapsed seconds: $elapsed\n&quot;;
  }
</pre>
<p><i>$_</i><i>[STATE]</i></p>
<p>The STATEth handler parameter contains the name of the event being dispatched in the current callback. This can be important since the event and handler names may significantly differ. Also, a single handler may be assigned to more than one event.</p>

<pre>  POE::Session-&gt;create(
    inline_states =&gt; {
      one =&gt; \&amp;some_handler,
      two =&gt; \&amp;some_handler,
      six =&gt; \&amp;some_handler,
      ten =&gt; \&amp;some_handler,
      _start =&gt; sub {
        $_[KERNEL]-&gt;yield($_) for qw(one two six ten);
      }
    }
  );
  sub some_handler {
    print(
      &quot;Session &quot;, $_[SESSION]-&gt;ID,
      &quot;: some_handler() handled event $_[STATE]\n&quot;
    );
  }
</pre>
<p>It should be noted however that having event names and handlers names match will make your code easier to navigate.</p>
<p><i>$_</i><i>[SENDER]</i></p>
<p>Events must come from somewhere. $_[SENDER] contains the currently dispatched event's source.</p>
<p>$_[SENDER] is commonly used as a return address for responses. It may also be compared against $_[KERNEL] to verify that timers and other POE::Kernel-generated events were not spoofed.</p>
<p>This echo_handler() responds to the sender with an &quot;echo&quot; event that contains all the parameters it received. It avoids a feedback loop by ensuring the sender session and event (STATE) are not identical to the current ones.</p>

<pre>  sub echo_handler {
    return if $_[SENDER] == $_[SESSION] and $_[STATE] eq &quot;echo&quot;;
    $_[KERNEL]-&gt;post( $_[SENDER], &quot;echo&quot;, @_[ARG0..$#_] );
  }
</pre>
<p><i>$_</i><i>[CALLER_FILE], </i><i>$_</i><i>[CALLER_LINE] and </i><i>$_</i><i>[CALLER_STATE]</i></p>
<p>These parameters are a form of <b>caller()</b>, but they describe where the currently dispatched event originated. CALLER_FILE and CALLER_LINE are fairly plain. CALLER_STATE contains the name of the event that was being handled when the event was created, or when the event watcher that ultimately created the event was registered.</p>
<p><i>@_</i><i>[ARG0..ARG9] or </i><i>@_</i><i>[ARG0..$#_]</i></p>
<p>Parameters $_[ARG0] through the end of @_ contain parameters provided by application code, event watchers, or higher-level libraries. These parameters are guaranteed to be at the end of @_ so that @_[ARG0..$#_] will always catch them all.</p>
<p>$#_ is the index of the last value in @_. Blame Perl if it looks odd. It's merely the $#array syntax where the array name is an underscore.</p>
<p>Consider</p>

<pre>  $_[KERNEL]-&gt;yield( ev_whatever =&gt; qw( zero one two three ) );
</pre>
<p>The handler for ev_whatever will be called with &quot;zero&quot; in $_[ARG0], &quot;one&quot; in $_[ARG1], and so on. @_[ARG0..$#_] will contain all four words.</p>

<pre>  sub ev_whatever {
    $_[OBJECT]-&gt;whatever( @_[ARG0..$#_] );
  }
</pre> <h3>Using POE::Session With Objects</h3>
<p>One session may handle events across many objects. Or looking at it the other way, multiple objects can be combined into one session. And what the heck---go ahead and mix in some inline code as well.</p>

<pre>  POE::Session-&gt;create(
    object_states =&gt; [
      $object_1 =&gt; { event_1a =&gt; &quot;method_1a&quot; },
      $object_2 =&gt; { event_2a =&gt; &quot;method_2a&quot; },
    ],
    inline_states =&gt; {
      event_3 =&gt; \&amp;piece_of_code,
    },
  );
</pre>
<p>However only one handler may be assigned to a given event name. Duplicates will overwrite earlier ones.</p>
<p>event_1a is handled by calling &quot;$object_1-&gt;method_1a(...)&quot;. $_[OBJECT] is $object_1 in this case. $_[HEAP] belongs to the session, which means anything stored there will be available to any other event handler regardless of the object.</p>
<p>event_2a is handled by calling &quot;$object_2-&gt;method_2a(...)&quot;. In this case $_[OBJECT] is $object_2. $_[HEAP] is the same anonymous hashref that was passed to the event_1a handler, though. The methods are resolved when the event is handled (late-binding).</p>
<p>event_3 is handled by calling piece_of_code(...). $_[OBJECT] is &quot;undef&quot; here because there's no object. And once again, $_[HEAP] is the same shared hashref that the handlers for event_1a and event_2a saw.</p>
<p>Interestingly, there's no technical reason that a single object can't handle events from more than one session:</p>

<pre>  for (1..2) {
    POE::Session-&gt;create(
      object_states =&gt; [
        $object_4 =&gt; { event_4 =&gt; &quot;method_4&quot; },
      ]
    );
  }
</pre>
<p>Now &quot;$object_4-&gt;method_4(...)&quot; may be called to handle events from one of two sessions. In both cases, $_[OBJECT] will be $object_4, but $_[HEAP] will hold data for a particular session.</p>
<p>The same goes for inline states. One subroutine may handle events from many sessions. $_[SESSION] and $_[HEAP] can be used within the handler to easily access the context of the session in which the event is being handled.</p> <h2>PUBLIC METHODS</h2>
<p>POE::Session has just a few public methods.</p> <h3>create LOTS_OF_STUFF</h3>
<p>create() starts a new session running. It returns a new POE::Session object upon success, but most applications won't need to save it.</p>
<p>create() invokes the newly started session's _start event handler before returning.</p>
<p>create() also passes the new POE::Session object to POE::Kernel. POE's kernel holds onto the object in order to dispatch events to it. POE::Kernel will release the object when it detects the object has become moribund. This should cause Perl to destroy the object if application code has not saved a copy of it.</p>
<p>create() accepts several named parameters, most of which are optional. Note however that the parameters are not part of a hashref.</p>
<p><i>args =&gt; ARRAYREF</i></p>
<p>The &quot;args&quot; parameter accepts a reference to a list of parameters that will be passed to the session's _start event handler in @_ positions &quot;ARG0&quot; through $#_ (the end of @_).</p>
<p>This example would print &quot;arg0 arg1 etc.&quot;:</p>

<pre>  POE::Session-&gt;create(
    inline_states =&gt; {
      _start =&gt; sub {
        print &quot;Session started with arguments: @_[ARG0..$#_]\n&quot;;
      },
    },
    args =&gt; [ 'arg0', 'arg1', 'etc.' ],
  );
</pre>
<p><i>heap =&gt; ANYTHING</i></p>
<p>The &quot;heap&quot; parameter allows a session's heap to be initialized differently at instantiation time. Heaps are usually anonymous hashrefs, but &quot;heap&quot; may set them to be array references or even objects.</p>
<p>This example prints &quot;tree&quot;:</p>

<pre>  POE::Session-&gt;create(
    inline_states =&gt; {
      _start =&gt; sub {
        print &quot;Slot 0 = $_[HEAP][0]\n&quot;;
      },
    },
    heap =&gt; [ 'tree', 'bear' ],
  );
</pre>
<p>Be careful when initializing the heap to be something that doesn't behave like a hashref. Some libraries assume hashref heap semantics, and they will fail if the heap doesn't work that way.</p>
<p><i>inline_states =&gt; HASHREF</i></p>
<p>&quot;inline_states&quot; maps events names to the subroutines that will handle them. Its value is a hashref that maps event names to the coderefs of their corresponding handlers:</p>

<pre>  POE::Session-&gt;create(
    inline_states =&gt; {
      _start =&gt; sub {
        print &quot;arg0=$_[ARG0], arg1=$_[ARG1], etc.=$_[ARG2]\n&quot;;
      },
      _stop  =&gt; \&amp;stop_handler,
    },
    args =&gt; [qw( arg0 arg1 etc. )],
  );
</pre>
<p>The term &quot;inline&quot; comes from the fact that coderefs can be inlined anonymous subroutines.</p>
<p>Be very careful with closures, however. &quot;Beware circular references&quot;.</p>
<p><i>object_states =&gt; ARRAYREF</i></p>
<p>&quot;object_states&quot; associates one or more objects to a session and maps event names to the object methods that will handle them. It's value is an &quot;ARRAYREF&quot;; &quot;HASHREFs&quot; would stringify the objects, ruining them for method invocation.</p>
<p>Here _start is handled by &quot;$object-&gt;_session_start()&quot; and _stop triggers &quot;$object-&gt;_session_stop()&quot;:</p>

<pre>  POE::Session-&gt;create(
    object_states =&gt; [
      $object =&gt; {
        _start =&gt; '_session_start',
        _stop  =&gt; '_session_stop',
      }
    ]
  );
</pre>
<p>POE::Session also supports a short form where the event and method names are identical. Here _start invokes $object-&gt;<b>_start()</b>, and _stop triggers $object-&gt;<b>_stop()</b>:</p>

<pre>  POE::Session-&gt;create(
    object_states =&gt; [
      $object =&gt; [ '_start', '_stop' ],
    ]
  );
</pre>
<p>Methods are verified when the session is created, but also resolved when the handler is called (late binding). Most of the time, a method won't change. But in some circumstance, such as dynamic inheritance, a method could resolve to a different subroutine.</p>
<p><i>options =&gt; HASHREF</i></p>
<p>POE::Session sessions support a small number of options, which may be initially set with the &quot;option&quot; constructor parameter and changed at run time with the &quot;option()|/option&quot; method.</p>
<p>&quot;option&quot; takes a hashref with option =&gt; value pairs:</p>

<pre>  POE::Session-&gt;create(
    ... set up handlers ...,
    options =&gt; { trace =&gt; 1, debug =&gt; 1 },
  );
</pre>
<p>This is equivalent to the previous example:</p>

<pre>  POE::Session-&gt;create(
    ... set up handlers ...,
  )-&gt;option( trace =&gt; 1, debug =&gt; 1 );
</pre>
<p>The supported options and values are documented with the &quot;option()|/option&quot; method.</p>
<p><i>package_states =&gt; ARRAYREF</i></p>
<p>&quot;package_states&quot; associates one or more classes to a session and maps event names to the class methods that will handle them. Its function is analogous to &quot;object_states&quot;, but package names are specified rather than objects.</p>
<p>In fact, the following documentation is a copy of the &quot;object_states&quot; description with some word substitutions.</p>
<p>The value for &quot;package_states&quot; is an <b>ARRAYREF</b> to be consistent with &quot;object_states&quot;, even though class names (also known as package names) are already strings, so it's not necessary to avoid stringifying them.</p>
<p>Here _start is handled by &quot;$class_name-&gt;_session_start()&quot; and _stop triggers &quot;$class_name-&gt;_session_stop()&quot;:</p>

<pre>  POE::Session-&gt;create(
    package_states =&gt; [
      $class_name =&gt; {
        _start =&gt; '_session_start',
        _stop  =&gt; '_session_stop',
      }
    ]
  );
</pre>
<p>POE::Session also supports a short form where the event and method names are identical. Here _start invokes &quot;$class_name-&gt;_start()&quot;, and _stop triggers &quot;$class_name-&gt;_stop()&quot;:</p>

<pre>  POE::Session-&gt;create(
    package_states =&gt; [
      $class_name =&gt; [ '_start', '_stop' ],
    ]
  );
</pre> <h3>ID</h3>
<p>ID() returns the session instance's unique identifier. This is an integer that starts at 1 and counts up forever, or until the number wraps around.</p>
<p>It's theoretically possible that a session ID will not be unique, but this requires at least 4.29 billion sessions to be created within a program's lifespan. POE guarantees that no two sessions will have the same ID at the same time, however; your computer doesn't have enough memory to store 4.29 billion session objects.</p>
<p>A session's ID is unique within a running process, but multiple processes are likely to have the same session IDs. If a global ID is required, it will need to include both &quot;$_[KERNEL]-&gt;ID&quot; and &quot;$_[SESSION]-&gt;ID&quot;.</p> <h3>option OPTION_NAME [, OPTION_VALUE [, OPTION_NAME, OPTION_VALUE]... ]</h3>
<p>option() sets and/or retrieves the values of various session options. The options in question are implemented by POE::Session and do not have any special meaning anywhere else.</p>
<p>It may be called with a single OPTION_NAME to retrieve the value of that option.</p>

<pre>  my $trace_value = $_[SESSION]-&gt;option('trace');
</pre>
<p>option() sets an option's value when called with a single OPTION_NAME, OPTION_VALUE pair. In this case, option() returns the option's previous value.</p>

<pre>  my $previous_trace = $_[SESSION]-&gt;option(trace =&gt; 1);
</pre>
<p>option() may also be used to set the values of multiple options at once. In this case, option() returns all the specified options' previous values in an anonymous hashref:</p>

<pre>  my $previous_values = $_[SESSION]-&gt;option(
    trace =&gt; 1,
    debug =&gt; 1,
  );
  print &quot;Previous option values:\n&quot;;
  while (my ($option, $old_value) = each %$previous_values) {
    print &quot;  $option = $old_value\n&quot;;
  }
</pre>
<p>POE::Session currently supports three options:</p>
<p><i>The &quot;debug&quot; option.</i></p>
<p>The &quot;debug&quot; option is intended to enable additional warnings when strange things are afoot within POE::Session. At this time, there is only one additional warning:</p>
<dl> 
<dt>•</dt> 
<dd>Redefining an event handler does not usually cause a warning, but it will when the &quot;debug&quot; option is set.</dd>
</dl>
<p><i>The &quot;default&quot; option.</i></p>
<p>Enabling the &quot;default&quot; option causes unknown events to become warnings, if there is no _default handler to catch them.</p>
<p>The class-level &quot;POE::Session::ASSERT_STATES&quot; flag is implemented by enabling the &quot;default&quot; option on all new sessions.</p>
<p><i>The &quot;trace&quot; option.</i></p>
<p>Turn on the &quot;trace&quot; option to dump a log of all the events dispatched to a particular session. This is a session-specific trace option that allows individual sessions to be debugged.</p>
<p>Session-level tracing also indicates when events are redirected to _default. This can be used to discover event naming errors.</p>
<p><i>User-defined options.</i></p>
<p>option() does not verify whether OPTION_NAMEs are known, so option() may be used to store and retrieve user-defined information.</p>
<p>Choose option names with caution. There is no established convention to avoid namespace collisions between user-defined options and future internal options.</p> <h3>postback EVENT_NAME, EVENT_PARAMETERS</h3>
<p>postback() manufactures callbacks that post POE events. It returns an anonymous code reference that will post EVENT_NAME to the target session, with optional EVENT_PARAMETERS in an array reference in ARG0. Parameters passed to the callback will be sent in an array reference in ARG1.</p>
<p>In other words, ARG0 allows the postback's creator to pass context through the postback. ARG1 allows the caller to return information.</p>
<p>This example creates a coderef that when called posts &quot;ok_button&quot; to $some_session with ARG0 containing &quot;[ 8, 6, 7 ]&quot;.</p>

<pre>  my $postback = $some_session-&gt;postback( &quot;ok_button&quot;, 8, 6, 7 );
</pre>
<p>Here's an example event handler for &quot;ok_button&quot;.</p>

<pre>  sub handle_ok_button {
    my ($creation_args, $called_args) = @_[ARG0, ARG1];
    print &quot;Postback created with (@$creation_args).\n&quot;;
    print &quot;Postback called with (@$called_args).\n&quot;;
  }
</pre>
<p>Calling $postback-&gt;(5, 3, 0, 9) would perform the equivalent of...</p>

<pre>  $poe_kernel-&gt;post(
    $some_session, &quot;ok_button&quot;,
    [ 8, 6, 7 ],
    [ 5, 3, 0, 9 ]
  );
</pre>
<p>This would be displayed when &quot;ok_button&quot; was dispatched to <b>handle_ok_button()</b>:</p>

<pre>  Postback created with (8 6 7).
  Postback called with (5 3 0 9).
</pre>
<p>Postbacks hold references to their target sessions. Therefore sessions with outstanding postbacks will remain active. Under every event loop except Tk, postbacks are blessed so that DESTROY may be called when their users are done. This triggers a decrement on their reference counts, allowing sessions to stop.</p>
<p>Postbacks have one method, <b>weaken()</b>, which may be used to reduce their reference counts upon demand. <b>weaken()</b> returns the postback, so you can do:</p>

<pre>  my $postback = $session-&gt;postback(&quot;foo&quot;)-&gt;weaken();
</pre>
<p>Postbacks were created as a thin adapter between callback libraries and POE. The problem at hand was how to turn callbacks from the Tk graphical toolkit's widgets into POE events without subclassing several Tk classes. The solution was to provide Tk with plain old callbacks that posted POE events.</p>
<p>Since postback() and callback() are Session methods, they may be called on $_[SESSION] or $_[SENDER], depending on particular needs. There are usually better ways to interact between sessions than abusing postbacks, however.</p>
<p>Here's a brief example of attaching a Gtk2 button to a POE event handler:</p>

<pre>  my $btn = Gtk2::Button-&gt;new(&quot;Clear&quot;);
  $btn-&gt;signal_connect( &quot;clicked&quot;, $_[SESSION]-&gt;postback(&quot;ev_clear&quot;) );
</pre>
<p>Points to remember: The session will remain alive as long as $btn exists and holds a copy of $_[SESSION]'s postback. Any parameters passed by the Gtk2 button will be in ARG1.</p> <h3>callback EVENT_NAME, EVENT_PARAMETERS</h3>
<p><b>callback()</b> manufactures callbacks that use &quot;$poe_kernel-&gt;call()&quot; to deliver POE events rather than &quot;$poe_kernel-&gt;post()&quot;. It is identical to postback() in every other respect.</p>
<p><b>callback()</b> was created to avoid race conditions that arise when external libraries assume callbacks will execute synchronously. File::Find is an obvious (but not necessarily appropriate) example. It provides a lot of information in local variables that stop being valid after the callback. The information would be unavailable by the time a <b>post()</b>ed event was dispatched.</p> <h3>get_heap</h3>
<p>get_heap() returns a reference to a session's heap. This is the same value as $_[HEAP] for the target session. get_heap() is intended to be used with $poe_kernel and POE::Kernel's get_active_session() so that libraries do not need these three common values explicitly passed to them.</p>
<p>That is, it prevents the need for:</p>

<pre>  sub some_helper_function {
    my ($kernel, $session, $heap, @specific_parameters) = @_;
    ...;
  }
</pre>
<p>Rather, helper functions may use:</p>

<pre>  use POE::Kernel; # exports $poe_kernel
  sub some_helper_function {
    my (@specific_parameters) = @_;
    my $session = $poe_kernel-&gt;get_active_session();
    my $heap = $session-&gt;get_heap();
  }
</pre>
<p>This isn't very convenient for people writing libraries, but it makes the libraries much more convenient to use.</p>
<p>Using get_heap() to break another session's encapsulation is strongly discouraged.</p> <h3>instantiate CREATE_PARAMETERS</h3>
<p>instantiate() creates and returns an empty POE::Session object. It is called with the CREATE_PARAMETERS in a hash reference just before create() processes them. Modifications to the CREATE_PARAMETERS will affect how create() initializes the new session.</p>
<p>Subclasses may override instantiate() to alter the underlying session's structure. They may extend instantiate() to add new parameters to create().</p>
<p>Any parameters not recognized by create() must be removed from the CREATE_PARAMETERS before instantiate() returns. create() will croak if it discovers unknown parameters.</p>
<p>Be sure to return $self from instantiate.</p>

<pre>  sub instantiate {
    my ($class, $create_params) = @_;
    # Have the base class instantiate the new session.
    my $self = $class-&gt;SUPER::instantiate($create_parameters);
    # Extend the parameters recognized by create().
    my $new_option = delete $create_parameters-&gt;{new_option};
    if (defined $new_option) {
      # ... customize $self here ...
    }
    return $self;
  }
</pre> <h3>try_alloc START_ARGS</h3>
<p>try_alloc() calls POE::Kernel's session_alloc() to allocate a session structure and begin managing the session within POE's kernel. It is called at the end of POE::Session's create(). It returns $self.</p>
<p>It is a subclassing hook for late session customization prior to create() returning. It may also affect the contents of @_[ARG0..$#_] that are passed to the session's _start handler.</p>

<pre>  sub try_alloc {
    my ($self, @start_args) = @_;
    # Perform late initialization.
    # ...
    # Give $self to POE::Kernel.
    return $self-&gt;SUPER::try_alloc(@args);
  }
</pre> <h2>POE::Session's EVENTS</h2>
<p>Please do not define new events that begin with a leading underscore. POE claims /^_/ events as its own.</p>
<p>POE::Session only generates one event, _default. All other internal POE events are generated by (and documented in) POE::Kernel.</p> <h3>_default</h3>
<p>_default is the &quot;AUTOLOAD&quot; of event handlers. If POE::Session can't find a handler at dispatch time, it attempts to redirect the event to _default's handler instead.</p>
<p>If there's no _default handler, POE::Session will silently drop the event unless the &quot;default&quot; option is set.</p>
<p>To preserve the original information, the original event is slightly changed before being redirected to the _default handler: The original event parameters are moved to an array reference in ARG1, and the original event name is passed to _default in ARG0.</p>

<pre>  sub handle_default {
    my ($event, $args) = @_[ARG0, ARG1];
    print(
      &quot;Session &quot;, $_[SESSION]-&gt;ID,
      &quot; caught unhandled event $event with (@$args).\n&quot;
    );
  }
</pre>
<p>_default is quite flexible. It may be used for debugging, or to handle dynamically generated event names without pre-defining their handlers. In the latter sense, _default performs analogously to Perl's &quot;AUTOLOAD&quot;.</p>
<p>_default may also be used as the default or &quot;otherwise&quot; clause of a switch statement. Consider an input handler that throws events based on a command name:</p>

<pre>  sub parse_command {
    my ($command, @parameters) = split /\s+/, $_[ARG0];
    $_[KERNEL]-&gt;post( &quot;cmd_$command&quot;, @parameters );
  }
</pre>
<p>A _default handler may be used to emit errors for unknown commands:</p>

<pre>  sub handle_default {
    my $event = $_[ARG0];
    return unless $event =~ /^cmd_(\S+)/;
    warn &quot;Unknown command: $1\n&quot;;
  }
</pre>
<p>The _default behavior is implemented in POE::Session, so it may be different for other session types.</p> <h3>POE::Session's Debugging Features</h3>
<p>POE::Session contains one debugging assertion, for now.</p>
<p><i>ASSERT_STATES</i></p>
<p>Setting ASSERT_STATES to true causes every Session to warn when they are asked to handle unknown events. Session.pm implements the guts of ASSERT_STATES by defaulting the &quot;default&quot; option to true instead of false. See the <b>option()</b> method earlier in this document for details about the &quot;default&quot; option.</p> <h2>SEE ALSO</h2>
<p>POE::Kernel.</p>
<p>The SEE ALSO section in POE contains a table of contents covering the entire POE distribution.</p> <h2>BUGS</h2>
<p>There is a chance that session IDs may collide after Perl's integer value wraps. This can occur after as <i>few</i> as 4.29 billion sessions.</p> <h3>Beware circular references</h3>
<p>As you're probably aware, a circular reference is when a variable is part of a reference chain that eventually refers back to itself. Perl will not reclaim the memory involved in such a reference chain until the chain is manually broken.</p>
<p>Here a POE::Session is created that refers to itself via an external scalar. The event handlers import $session via closures which are in turn stored within $session. Even if this session stops, the circular references will remain.</p>

<pre>  my $session;
  $session = POE::Session-&gt;create(
    inline_states =&gt; {
      _start =&gt; sub {
        $_[HEAP]-&gt;{todo} = [ qw( step1 step2 step2a ) ],
        $_[KERNEL]-&gt;post( $session, 'next' );
      },
      next =&gt; sub {
        my $next = shift @{ $_[HEAP]-&gt;{todo} };
        return unless $next;
        $_[KERNEL]-&gt;post( $session, $next );
      }
      # ....
    }
  );
</pre>
<p>Reduced to its essence:</p>

<pre>  my %event_handlers;
  $event_handler{_start} = sub { \%event_handlers };
</pre>
<p>Note also that an anonymous sub creates a closure on all lexical variables in the scope it was defined in, even if it doesn't reference them. $session is still being held in a circular reference here:</p>

<pre>  my $self = $package-&gt;new;
  my $session;
  $session = POE::Session-&gt;create(
    inline_state =&gt; {
      _start =&gt; sub { $self-&gt;_start( @_[ARG0..$#_] ) }
    }
  );
</pre>
<p>To avoid this, a session may set an alias for itself. Other parts of the program may then refer to it by alias. In this case, one needn't keep track of the session themselves (POE::Kernel will do it anyway).</p>

<pre>  POE::Session-&gt;create(
    inline_states =&gt; {
      _start =&gt; sub {
        $_[HEAP]-&gt;{todo} = [ qw( step1 step2 step2a ) ],
        $_[KERNEL]-&gt;alias_set('step_doer');
        $_[KERNEL]-&gt;post( 'step_doer', 'next' );
      },
      next =&gt; sub {
        my $next = shift @{ $_[HEAP]-&gt;{todo} };
        return unless $next;
        $_[KERNEL]-&gt;post( 'step_doer', $next );
      }
      # ....
    }
  );
</pre>
<p>Aliases aren't even needed in the previous example because the session refers to itself. One could instead use POE::Kernel's <b>yield()</b> method to post the event back to the current session:</p>

<pre>  next =&gt; sub {
    my $next = shift @{ $_[HEAP]-&gt;{todo} };
    return unless $next;
    $_[KERNEL]-&gt;yield( $next );
  }
</pre>
<p>Or the &quot;$_[SESSION]&quot; parameter passed to every event handler, but <b>yield()</b> is more efficient.</p>

<pre>  next =&gt; sub {
    my $next = shift @{ $_[HEAP]-&gt;{todo} };
    return unless $next;
    $_[KERNEL]-&gt;post( $_[SESSION], $next );
  }
</pre>
<p>Along the same lines as &quot;$_[SESSION]&quot;, a session can respond back to the sender of an event by posting to &quot;$_[SENDER]&quot;. This is great for responding to requests.</p>
<p>If a program must hold onto some kind of dynamic session reference, it's recommended to use the session's numeric ID rather than the object itself. A session ID may be converted back into its object, but <b>post()</b> accepts session IDs as well as objects and aliases:</p>

<pre>  my $session_id;
  $session_id = POE::Session-&gt;create(
    inline_states =&gt; {
      _start =&gt; sub {
        $_[HEAP]-&gt;{todo} = [ qw( step1 step2 step2a ) ],
        $_[KERNEL]-&gt;post( $session_id, 'next' );
      },
      # ....
    }
  )-&gt;ID;
</pre> <h2>AUTHORS &amp; COPYRIGHTS</h2>
<p>Please see POE for more information about authors and contributors.</p>
