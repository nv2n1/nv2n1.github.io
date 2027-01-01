---
title: "POE::Kernel(3)"
name: "poe-kernel"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-kernel/"
description: "POE::Kernel – an event-based application kernel in Perl"
---

<p>POE::Kernel – an event-based application kernel in Perl</p> <h2>SYNOPSIS</h2>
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
  exit;</code></pre><p>In the spirit of Perl, there are a lot of other ways to use POE.</p><h2>DESCRIPTION</h2>
<p>POE::Kernel is the heart of POE. It provides the lowest-level features: non-blocking multiplexed I/O, timers, and signal watchers are the most significant. Everything else is built upon this foundation.</p>
<p>POE::Kernel is not an event loop in itself. For that it uses one of several available POE::Loop interface modules. See CPAN for modules in the POE::Loop namespace.</p>
<p>POE's documentation assumes the reader understands the @_ offset constants (KERNEL, HEAP, ARG0, etc.). The curious or confused reader will find more detailed explanation in POE::Session.</p> <h2>USING POE</h2> <h3>Literally Using POE</h3>
<p>POE.pm is little more than a class loader. It implements some magic to cut down on the setup work.</p>
<p>Parameters to &quot;use POE&quot; are not treated as normal imports. Rather, they're abbreviated modules to be included along with POE.</p>

<pre>  use POE qw(Component::Client::TCP).
</pre>
<p>As you can see, the leading &quot;POE::&quot; can be omitted this way.</p>
<p>POE.pm also includes POE::Kernel and POE::Session by default. These two modules are used by nearly all POE-based programs. So the above example is actually the equivalent of:</p>

<pre>  use POE;
  use POE::Kernel;
  use POE::Session;
  use POE::Component::Client::TCP;
</pre> <h3>Using POE::Kernel</h3>
<p>POE::Kernel needs to know which event loop you want to use. This is supported in three different ways:</p>
<p>The first way is to use an event loop module before using POE::Kernel (or POE, which loads POE::Kernel for you):</p>

<pre>  use Tk; # or one of several others
  use POE::Kernel.
</pre>
<p>POE::Kernel scans the list of modules already loaded, and it loads an appropriate POE::Loop adapter if it finds a known event loop.</p>
<p>The next way is to explicitly load the POE::Loop class you want:</p>

<pre>  use POE qw(Loop::Gtk);
</pre>
<p>Finally POE::Kernel's import() supports more programmer-friendly configuration:</p>

<pre>  use POE::Kernel { loop =&gt; &quot;Gtk&quot; };
  use POE::Session;
</pre> <h3>Anatomy of a POE-Based Application</h3>
<p>Programs using POE work like any other. They load required modules, perform some setup, run some code, and eventually exit. Halting Problem notwithstanding.</p>
<p>A POE-based application loads some modules, sets up one or more sessions, runs the code in those sessions, and eventually exits.</p>

<pre>  use POE;
  POE::Session-&gt;create( ... map events to code here ... );
  POE::Kernel-&gt;run();
  exit;
</pre> <h3>POE::Kernel singleton</h3>
<p>The POE::Kernel is a singleton object; there can be only one POE::Kernel instance within a process. This allows many object methods to also be package methods.</p> <h3>Sessions</h3>
<p>POE implements isolated compartments called <i>sessions</i>. Sessions play the role of tasks or threads within POE. POE::Kernel acts as POE's task scheduler, doling out timeslices to each session by invoking callbacks within them.</p>
<p>Callbacks are not preemptive. As long as one is running, no others will be dispatched. This is known as <i>cooperative</i> multitasking. Each session must cooperate by returning to the central dispatching kernel.</p>
<p>Cooperative multitasking vastly simplifies data sharing, since no two pieces of code may alter data at once.</p>
<p>A session may also take exclusive control of a program's time, if necessary, by simply not returning in a timely fashion. It's even possible to write completely blocking programs that use POE as a state machine rather than a cooperative dispatcher.</p>
<p>Every POE-based application needs at least one session. Code cannot run <i>within POE</i> without being a part of some session. Likewise, a threaded program always has a &quot;thread zero&quot;.</p>
<p>Sessions in POE::Kernel should not be confused with POE::Session even though the two are inextricably associated. POE::Session adapts POE::Kernel's dispatcher to a particular calling convention. Other POE::Session classes exist on the CPAN. Some radically alter the way event handlers are called. &lt;http://search.cpan.org/search?query=poe+session&gt;.</p> <h3>Resources</h3>
<p>Resources are events and things which may create new events, such as timers, I/O watchers, and even other sessions.</p>
<p>POE::Kernel tracks resources on behalf of its active sessions. It generates events corresponding to these resources' activity, notifying sessions when it's time to do things.</p>
<p>The conversation goes something like this:</p>

<pre>  Session: Be a dear, Kernel, and let me know when someone clicks on
           this widget.  Thanks so much!
  [TIME PASSES]  [SFX: MOUSE CLICK]
  Kernel: Right, then.  Someone's clicked on your widget.
          Here you go.
</pre>
<p>Furthermore, since the Kernel keeps track of everything sessions do, it knows when a session has run out of tasks to perform. When this happens, the Kernel emits a &quot;_stop&quot; event at the dead session so it can clean up and shutdown.</p>

<pre>  Kernel: Please switch off the lights and lock up; it's time to go.
</pre>
<p>Likewise, if a session stops on its own and there still are opened resource watchers, the Kernel knows about them and cleans them up on the session's behalf. POE excels at long-running services because it so meticulously tracks and cleans up resources.</p>
<p>POE::Resources and the POE::Resource classes implement each kind of resource, which are summarized here and covered in greater detail later.</p>
<dl> 
<dt>Events.</dt> 
<dd>An event is a message to a sessions. Posting an event keeps both the sender and the receiver alive until after the event has been dispatched. This is only guaranteed if both the sender and receiver are in the same process. Inter-Kernel message passing add-ons may have other guarantees. Please see their documentation for details. <p>The rationale is that the event is in play, so the receiver must remain active for it to be dispatched. The sender remains alive in case the receiver would like to send back a response.</p> <p>Posted events cannot be preemptively canceled. They tend to be short-lived in practice, so this generally isn't an issue.</p> </dd> 
<dt>Timers.</dt> 
<dd>Timers allow an application to send a message to the future. Once set, a timer will keep the destination session active until it goes off and the resulting event is dispatched.</dd> 
<dt>Aliases.</dt> 
<dd>Session aliases are an application-controlled way of addressing a session. Aliases act as passive event watchers. As long as a session has an alias, some other session may send events to that session by that name. Aliases keep sessions alive as long as a process has active sessions. <p>If the only sessions remaining are being kept alive solely by their aliases, POE::Kernel will send them a terminal &quot;IDLE&quot; signal. In most cases this will terminate the remaining sessions and allow the program to exit. If the sessions remain in memory without waking up on the &quot;IDLE&quot; signal, POE::Kernel sends them a non-maskable &quot;ZOMBIE&quot; signal. They are then forcibly removed, and the program will finally exit.</p> </dd> 
<dt>I/O watchers.</dt> 
<dd>A session will remain active as long as a session is paying attention to some external data source or sink. See select_read and select_write.</dd> 
<dt>Child sessions.</dt> 
<dd>A session acting as a parent of one or more other sessions will remain active until all the child sessions stop. This may be bypassed by detaching the children from the parent.</dd> 
<dt>Child processes.</dt> 
<dd>Child process are watched by <b>sig_child()</b>. The <b>sig_child()</b> watcher will keep the watching session active until the child process has been reaped by POE::Kernel and the resulting event has been dispatched. <p>All other signal watchers, including using &quot;sig&quot; to watch for &quot;CHLD&quot;, do not keep their sessions active. If you need a session to remain active when it's only watching for signals, have it set an alias or one of its own public reference counters.</p> </dd> 
<dt>Public reference counters.</dt> 
<dd>A session will remain active as long as it has one or more nonzero public (or external) reference counter.</dd>
</dl> <h3>Session Lifespans</h3>
<p>&quot;Session&quot; as a term is somewhat overloaded. There are two related concepts that share the name. First there is the class POE::Session, and objects created with it or related classes. Second there is a data structure within POE::Kernel that tracks the POE::Session objects in play and the various resources owned by each.</p>
<p>The way POE's garbage collector works is that a session object gives itself to POE::Kernel at creation time. The Kernel then holds onto that object as long as resources exist that require the session to remain alive. When all of these resources are destroyed or released, the session object has nothing left to trigger activity. POE::Kernel notifies the object it's through, and cleans up its internal session context. The session object is released, and self-destructs in the normal Perlish fashion.</p>
<p>Sessions may be stopped even if they have active resources. For example, a session may fail to handle a terminal signal. In this case, POE::Kernel forces the session to stop, and all resources associated with the session are preemptively released.</p> <h3>Events</h3>
<p>An event is a message that is sent from one part of the POE application to another. An event consists of the event's name, optional event-specific parameters and OOB information. An event may be sent from the kernel, from a wheel or from a session.</p>
<p>An application creates an event with &quot;post&quot;, &quot;yield&quot;, &quot;call&quot; or even &quot;signal&quot;. POE::Kernel creates events in response external stimulus (signals, select, etc).</p>
<p><i>Event Handlers</i></p>
<p>An event is handled by a function called an <i>event handler</i>, which is some code that is designated to be called when a particular event is dispatched. See &quot;Event Handler Management&quot; and POE::Session.</p>
<p>The term <i>state</i> is often used in place of <i>event handler</i>, especially when treating sessions as event driven state machines.</p>
<p>Handlers are always called in scalar context for asynchronous events (i.e. via <b>post()</b>). Synchronous events, invoked with <b>call()</b>, are handled in the same context that <b>call()</b> was called.</p>
<p>Event handlers may not directly return references to objects in the &quot;POE&quot; namespace. POE::Kernel will stringify these references to prevent timing issues with certain objects' destruction. For example, this error handler would cause errors because a deleted wheel would not be destructed when one might think:</p>

<pre>  sub handle_error {
    warn &quot;Got an error&quot;;
    delete $_[HEAP]{wheel};
  }
</pre>
<p>The <b>delete()</b> call returns the deleted wheel member, which is then returned implicitly by <b>handle_error()</b>.</p> <h3>Using POE with Other Event Loops</h3>
<p>POE::Kernel supports any number of event loops. Two are included in the base distribution. Historically, POE included other loops but they were moved into a separate distribution. You can find them and other loops on the CPAN.</p>
<p>POE's public interfaces remain the same regardless of the event loop being used. Since most graphical toolkits include some form of event loop, back-end code should be portable to all of them.</p>
<p>POE's cooperation with other event loops lets POE be embedded into other software. The common underlying event loop drives both the application and POE. For example, by using POE::Loop::Glib, one can embed POE into Vim, irssi, and so on. Application scripts can then take advantage of POE::Component::Client::HTTP (and everything else) to do large-scale work without blocking the rest of the program.</p>
<p>Because this is Perl, there are multiple ways to load an alternate event loop. The simplest way is to load the event loop before loading POE::Kernel.</p>

<pre>  use Gtk;
  use POE;
</pre>
<p>Remember that POE loads POE::Kernel internally.</p>
<p>POE::Kernel examines the modules loaded before it and detects that Gtk has been loaded. If POE::Loop::Gtk is available, POE loads and hooks it into POE::Kernel automatically.</p>
<p>It's less mysterious to load the appropriate POE::Loop class directly. Their names follow the format &quot;POE::Loop::$loop_module_name&quot;, where $loop_module_name is the name of the event loop module after each &quot;::&quot; has been substituted with an underscore. It can be abbreviated using POE's loader magic.</p>

<pre>  use POE qw( Loop::Event_Lib );
</pre>
<p>POE also recognizes XS loops, they reside in the &quot;POE::XS::Loop::$loop_module_name&quot; namespace. Using them may give you a performance improvement on your platform, as the eventloop are some of the hottest code in the system. As always, benchmark your application against various loops to see which one is best for your workload and platform.</p>

<pre>  use POE qw( XS::Loop::EPoll );
</pre>
<p>Please don't load the loop modules directly, because POE will not have a chance to initialize it's internal structures yet. Code written like this will throw errors on startup. It might look like a bug in POE, but it's just the way POE is designed.</p>

<pre>  use POE::Loop::IO_Poll;
  use POE;
</pre>
<p>POE::Kernel also supports configuration directives on its own &quot;use&quot; line. A loop explicitly specified this way will override the search logic.</p>

<pre>  use POE::Kernel { loop =&gt; &quot;Glib&quot; };
</pre>
<p>Finally, one may specify the loop class by setting the POE::Loop or POE::XS:Loop class name in the POE_EVENT_LOOP environment variable. This mechanism was added for tests that need to specify the loop from a distance.</p>

<pre>  BEGIN { $ENV{POE_EVENT_LOOP} = &quot;POE::XS::Loop::Poll&quot; }
  use POE;
</pre>
<p>Of course this may also be set from your shell:</p>

<pre>  % export POE_EVENT_LOOP='POE::XS::Loop::Poll'
  % make test
</pre>
<p>Many external event loops support their own callback mechanisms. POE::Session's &quot;<b>postback()</b>&quot; and &quot;<b>callback()</b>&quot; methods return plain Perl code references that will generate POE events when called. Applications can pass these code references to event loops for use as callbacks.</p>
<p>POE's distribution includes two event loop interfaces. CPAN holds several more:</p>
<p><i>POE::Loop::Select (bundled)</i></p>
<p>By default POE uses its <b>select()</b> based loop to drive its event system. This is perhaps the least efficient loop, but it is also the most portable. POE optimizes for correctness above all.</p>
<p><i>POE::Loop::IO_Poll (bundled)</i></p>
<p>The IO::Poll event loop provides an alternative that theoretically scales better than <b>select()</b>.</p>
<p><i>POE::Loop::Event (separate distribution)</i></p>
<p>This event loop provides interoperability with other modules that use Event. It may also provide a performance boost because Event is written in a compiled language. Unfortunately, this makes Event less portable than Perl's built-in <b>select()</b>.</p>
<p><i>POE::Loop::Gtk (separate distribution)</i></p>
<p>This event loop allows programs to work under the Gtk graphical toolkit.</p>
<p><i>POE::Loop::Tk (separate distribution)</i></p>
<p>This event loop allows programs to work under the Tk graphical toolkit. Tk has some restrictions that require POE to behave oddly.</p>
<p>Tk's event loop will not run unless one or more widgets are created. POE must therefore create such a widget before it can run. POE::Kernel exports $poe_main_window so that the application developer may use the widget (which is a MainWindow), since POE doesn't need it other than for dispatching events.</p>
<p>Creating and using a different MainWindow often has an undesired outcome.</p>
<p><i>POE::Loop::EV (separate distribution)</i></p>
<p>POE::Loop::EV allows POE-based programs to use the EV event library with little or no change.</p>
<p><i>POE::Loop::Glib (separate distribution)</i></p>
<p>POE::Loop::Glib allows POE-based programs to use Glib with little or no change. It also supports embedding POE-based programs into applications that already use Glib. For example, we have heard that POE has successfully embedded into vim, irssi and xchat via this loop.</p>
<p><i>POE::Loop::Kqueue (separate distribution)</i></p>
<p>POE::Loop::Kqueue allows POE-based programs to transparently use the BSD kqueue event library on operating systems that support it.</p>
<p><i>POE::Loop::Prima (separate distribution)</i></p>
<p>POE::Loop::Prima allows POE-based programs to use Prima's event loop with little or no change. It allows POE libraries to be used within Prima applications.</p>
<p><i>POE::Loop::Wx (separate distribution)</i></p>
<p>POE::Loop::Wx allows POE-based programs to use Wx's event loop with little or no change. It allows POE libraries to be used within Wx applications, such as Padre.</p>
<p><i>POE::XS::Loop::EPoll (separate distribution)</i></p>
<p>POE::XS::Loop::EPoll allows POE components to transparently use the EPoll event library on operating systems that support it.</p>
<p><i>POE::XS::Loop::Poll (separate distribution)</i></p>
<p>POE::XS::Loop::Poll is a higher-performance C-based libpoll event loop. It replaces some of POE's hot Perl code with C for better performance.</p>
<p><i>Other Event Loops (separate distributions)</i></p>
<p>POE may be extended to handle other event loops. Developers are invited to work with us to support their favorite loops.</p> <h2>PUBLIC METHODS</h2>
<p>POE::Kernel encapsulates a lot of features. The documentation for each set of features is grouped by purpose.</p> <h3>Kernel Management and Accessors</h3>
<p><i>ID</i></p>
<p><b>ID()</b> currently returns POE::Kernel's unique identifier. Every Kernel instance is assigned a globally unique ID at birth. <b>has_forked()</b> alters the ID so that each forked process has a unique one, too.</p>

<pre>  % perl -wl -MPOE -e 'print $poe_kernel-&gt;ID'
  macbookpoe.local-4d5305de-0000e6b8-00000001
</pre>
<p>The content of these IDs may change from time to time. Your code should not depend upon the current format.</p>
<p><b>Deprecation Warning 2011-02-09</b></p>
<p>Your code should not depend upon <b>ID()</b> remaining unique. The uniqueness will be removed in a future release of POE. If you require unique IDs, please see one of the fine GUID and/or UUID modules on the CPAN:</p>

<pre>  http://search.cpan.org/search?query=GUID&amp;mode=dist
  http://search.cpan.org/search?query=UUID&amp;mode=dist
</pre>
<p>POE doesn't require globally or universally unique kernel IDs. The creation and maintenance of these IDs adds overhead to POE::Kernel's <b>has_forked()</b> method. Other modules do it better, upon demand, without incurring overhead for those who don't need them.</p>
<p><i>run</i></p>
<p><b>run()</b> runs POE::Kernel's event dispatcher. It will not return until all sessions have ended. <b>run()</b> is a class method so a POE::Kernel reference is not needed to start a program's execution.</p>

<pre>  use POE;
  POE::Session-&gt;create( ... ); # one or more
  POE::Kernel-&gt;run();          # set them all running
  exit;
</pre>
<p>POE implements the Reactor pattern at its core. Events are dispatched to functions and methods through callbacks. The code behind <b>run()</b> waits for and dispatches events.</p>
<p><b>run()</b> will not return until every session has ended. This includes sessions that were created while <b>run()</b> was running.</p>
<p>POE::Kernel will print a strong message if a program creates sessions but fails to call <b>run()</b>. Prior to this warning, we received tons of bug reports along the lines of &quot;my POE program isn't doing anything&quot;. It turned out that people forgot to start an event dispatcher, so events were never dispatched.</p>
<p>If the lack of a <b>run()</b> call is deliberate, perhaps because some other event loop already has control, you can avoid the message by calling it before creating a session. <b>run()</b> at that point will initialize POE and return immediately. POE::Kernel will be satisfied that <b>run()</b> was called, although POE will not have actually taken control of the event loop.</p>

<pre>  use POE;
  POE::Kernel-&gt;run(); # silence the warning
  POE::Session-&gt;create( ... );
  exit;
</pre>
<p>Note, however, that this varies from one event loop to another. If a particular POE::Loop implementation doesn't support it, that's probably a bug. Please file a bug report with the owner of the relevant POE::Loop module.</p>
<p><i>run_one_timeslice</i></p>
<p><b>run_one_timeslice()</b> dispatches any events that are due to be delivered. These events include timers that are due, asynchronous messages that need to be delivered, signals that require handling, and notifications for files with pending I/O. Do not rely too much on event ordering. <b>run_one_timeslice()</b> is defined by the underlying event loop, and its timing may vary.</p>
<p><b>run()</b> is implemented similar to</p>

<pre>  run_one_timeslice() while $session_count &gt; 0;
</pre>
<p><b>run_one_timeslice()</b> can be used to keep running POE::Kernel's dispatcher while emulating blocking behavior. The pattern is implemented with a flag that is set when some asynchronous event occurs. A loop calls <b>run_one_timeslice()</b> until that flag is set. For example:</p>

<pre>  my $done = 0;
  sub handle_some_event {
    $done = 1;
  }
  $kernel-&gt;run_one_timeslice() while not $done;
</pre>
<p>Do be careful. The above example will spin if POE::Kernel is done but $done is never set. The loop will never be done, even though there's nothing left that will set $done.</p>
<p><i>run_while SCALAR_REF</i></p>
<p><b>run_while()</b> is an <b>experimental</b> version of <b>run_one_timeslice()</b> that will only return when there are no more active sessions, or the value of the referenced scalar becomes false.</p>
<p>Here's a version of the <b>run_one_timeslice()</b> example using <b>run_while()</b> instead:</p>

<pre>  my $job_count = 3;
  sub handle_some_event {
    $job_count--;
  }
  $kernel-&gt;run_while(\$job_count);
</pre>
<p><i>has_forked</i></p>

<pre>    my $pid = fork();
    die &quot;Unable to fork&quot; unless defined $pid;
    unless( $pid ) {
        $poe_kernel-&gt;has_forked;
    }
</pre>
<p>Inform the kernel that it is now running in a new process. This allows the kernel to reset some internal data to adjust to the new situation.</p>
<p><b>has_forked()</b> must be called in the child process if you wish to run the same kernel. However, if you want the child process to have new kernel, you must call &quot;stop&quot; instead.</p>
<p><b>Note:</b> POE's internals will detect if a fork occurred before run() and will call has_forked() automatically. If you are unsure whether you need to call it or not, please enable &quot;ASSERT_USAGE&quot; and POE will emit a warning if it's necessary.</p>
<p><i>stop</i></p>
<p><b>stop()</b> causes POE::Kernel-&gt;<b>run()</b> to return early. It does this by emptying the event queue, freeing all used resources, and stopping every active session. <b>stop()</b> is not meant to be used lightly. Proceed with caution.</p>
<p>Caveats:</p>
<p>The session that calls <b>stop()</b> will not be fully DESTROYed until it returns. Invoking an event handler in the session requires a reference to that session, and weak references are prohibited in POE for backward compatibility reasons, so it makes sense that the last session won't be garbage collected right away.</p>
<p>Sessions are not notified about their destruction. If anything relies on _stop being delivered, it will break and/or leak memory.</p>
<p><b>stop()</b> is still considered experimental. It was added to improve <b>fork()</b> support for POE::Wheel::Run. If it proves unfixably problematic, it will be removed without much notice.</p>
<p><b>stop()</b> is advanced magic. Programmers who think they need it are invited to become familiar with its source.</p>
<p>See &quot;Running POE::Kernel in the Child&quot; in POE::Wheel::Run for an example of how to use this facility.</p> <h3>Asynchronous Messages (FIFO Events)</h3>
<p>Asynchronous messages are events that are dispatched in the order in which they were enqueued (the first one in is the first one out, otherwise known as first-in/first-out, or FIFO order). These methods enqueue new messages for delivery. The act of enqueuing a message keeps the sender alive at least until the message is delivered.</p>
<p><i>post DESTINATION, EVENT_NAME [, PARAMETER_LIST]</i></p>
<p><b>post()</b> enqueues a message to be dispatched to a particular DESTINATION session. The message will be handled by the code associated with EVENT_NAME. If a PARAMETER_LIST is included, its values will also be passed along.</p>

<pre>  POE::Session-&gt;create(
    inline_states =&gt; {
      _start =&gt; sub {
        $_[KERNEL]-&gt;post( $_[SESSION], &quot;event_name&quot;, 0 );
      },
      event_name =&gt; sub {
        print &quot;$_[ARG0]\n&quot;;
        $_[KERNEL]-&gt;post( $_[SESSION], &quot;event_name&quot;, $_[ARG0] + 1 );
      },
    }
  );
</pre>
<p><b>post()</b> returns a Boolean value indicating whether the message was successfully enqueued. If <b>post()</b> returns false, $! is set to explain the failure:</p>
<p>ESRCH (&quot;No such process&quot;) - The DESTINATION session did not exist at the time <b>post()</b> was called.</p>
<p><i>yield EVENT_NAME [, PARAMETER_LIST]</i></p>
<p><b>yield()</b> is a shortcut for <b>post()</b> where the destination session is the same as the sender. This example is equivalent to the one for <b>post()</b>:</p>

<pre>  POE::Session-&gt;create(
    inline_states =&gt; {
      _start =&gt; sub {
        $_[KERNEL]-&gt;yield( &quot;event_name&quot;, 0 );
      },
      event_name =&gt; sub {
        print &quot;$_[ARG0]\n&quot;;
        $_[KERNEL]-&gt;yield( &quot;event_name&quot;, $_[ARG0] + 1 );
      },
    }
  );
</pre>
<p>As with <b>post()</b>, <b>yield()</b> returns right away, and the enqueued EVENT_NAME is dispatched later. This may be confusing if you're already familiar with threading.</p>
<p><b>yield()</b> should always succeed, so it does not return a meaningful value.</p> <h3>Synchronous Messages</h3>
<p>It is sometimes necessary for code to be invoked right away. For example, some resources must be serviced right away, or they'll faithfully continue reporting their readiness. These reports would appear as a stream of duplicate events. Synchronous events can also prevent data from going stale between the time an event is enqueued and the time it's delivered.</p>
<p>Synchronous event handlers preempt POE's event queue, so they should perform simple tasks of limited duration. Synchronous events that need to do more than just service a resource should pass the resource's information to an asynchronous handler. Otherwise synchronous operations will occur out of order in relation to asynchronous events. It's very easy to have race conditions or break causality this way, so try to avoid it unless you're okay with the consequences.</p>
<p>POE provides these ways to call message handlers right away.</p>
<p><i>call DESTINATION, EVENT_NAME [, PARAMETER_LIST]</i></p>
<p><b>call()</b>'s semantics are nearly identical to <b>post()</b>'s. <b>call()</b> invokes a DESTINATION's handler associated with an EVENT_NAME. An optional PARAMETER_LIST will be passed along to the message's handler. The difference, however, is that the handler will be invoked immediately, even before <b>call()</b> returns.</p>
<p><b>call()</b> returns the value returned by the EVENT_NAME handler. It can do this because the handler is invoked before <b>call()</b> returns. <b>call()</b> can therefore be used as an accessor, although there are better ways to accomplish simple accessor behavior.</p>

<pre>  POE::Session-&gt;create(
    inline_states =&gt; {
      _start =&gt; sub {
        print &quot;Got: &quot;, $_[KERNEL]-&gt;call($_[SESSION], &quot;do_now&quot;), &quot;\n&quot;;
      },
      do_now =&gt; sub {
        return &quot;some value&quot;;
      }
    }
  );
</pre>
<p>The POE::Wheel classes uses <b>call()</b> to synchronously deliver I/O notifications. This avoids a host of race conditions.</p>
<p><b>call()</b> may fail in the same way and for the same reasons as <b>post()</b>. On failure, $! is set to some nonzero value indicating why. Since <b>call()</b> may return undef as a matter of course, it's recommended that $! be checked for the error condition as well as the explanation.</p>
<p>ESRCH (&quot;No such process&quot;) - The DESTINATION session did not exist at the time <b>post()</b> was called.</p> <h3>Timer Events (Delayed Messages)</h3>
<p>It's often useful to wait for a certain time or until a certain amount of time has passed. POE supports this with events that are deferred until either an absolute time (&quot;alarms&quot;) or until a certain duration of time has elapsed (&quot;delays&quot;).</p>
<p>Timer interfaces are further divided into two groups. One group identifies timers by the names of their associated events. Another group identifies timers by a unique identifier returned by the timer constructors. Technically, the two are both name-based, but the &quot;identifier-based&quot; timers provide a second, more specific handle to identify individual timers.</p>
<p>Timers may only be set up for the current session. This design was modeled after <b>alarm()</b> and SIGALRM, which only affect the current UNIX process. Each session has a separate namespace for timer names. Timer methods called in one session cannot affect the timers in another. As you may have noticed, quite a lot of POE's API is designed to prevent sessions from interfering with each other.</p>
<p>The best way to simulate deferred inter-session messages is to send an immediate message that causes the destination to set a timer. The destination's timer then defers the action requested of it. This way is preferred because the time spent communicating the request between sessions may not be trivial, especially if the sessions are separated by a network. The destination can determine how much time remains on the requested timer and adjust its wait time accordingly.</p>
<p><i>Name-Based Timers</i></p>
<p>Name-based timers are identified by the event names used to set them. It is possible for different sessions to use the same timer event names, since each session is a separate compartment with its own timer namespace. It is possible for a session to have multiple timers for a given event, but results may be surprising. Be careful to use the right timer methods.</p>
<p>The name-based timer methods are <b>alarm()</b>, <b>alarm_add()</b>, <b>delay()</b>, and <b>delay_add()</b>.</p>
<p>alarm EVENT_NAME [, EPOCH_TIME [, PARAMETER_LIST] ]</p>
<p><b>alarm()</b> clears all existing timers in the current session with the same EVENT_NAME. It then sets a new timer, named EVENT_NAME, that will fire EVENT_NAME at the current session when EPOCH_TIME has been reached. An optional PARAMETER_LIST may be passed along to the timer's handler.</p>
<p>Omitting the EPOCH_TIME and subsequent parameters causes <b>alarm()</b> to clear the EVENT_NAME timers in the current session without setting a new one.</p>
<p>EPOCH_TIME is the UNIX epoch time. You know, seconds since midnight, 1970-01-01. POE uses <b>Time::HiRes::time()</b>, which allows EPOCH_TIME to be (or include) fractional seconds.</p>
<p>POE supports fractional seconds, but accuracy falls off steeply after 1/100 second. Mileage will vary depending on your CPU speed and your OS time resolution.</p>
<p>Be sure to use <b>Time::HiRes::time()</b> rather than Perl's built-in <b>time()</b> if sub-second accuracy matters at all. The built-in <b>time()</b> returns floor(<b>Time::HiRes::time()</b>), which is nearly always some fraction of a second in the past. For example the high-resolution time might be 1200941422.89996. At that same instant, <b>time()</b> would be 1200941422. An alarm for <b>time()</b> + 0.5 would be 0.39996 seconds in the past, so it would be dispatched immediately (if not sooner).</p>
<p>POE's event queue is time-ordered, so a timer due before <b>time()</b> will be delivered ahead of other events but not before timers with even earlier due times. Therefore an <b>alarm()</b> with an EPOCH_TIME before <b>time()</b> jumps ahead of the queue.</p>
<p>All timers are implemented identically internally, regardless of how they are set. <b>alarm()</b> will therefore blithely clear timers set by other means.</p>

<pre>  POE::Session-&gt;create(
    inline_states =&gt; {
      _start =&gt; sub {
        $_[KERNEL]-&gt;alarm( tick =&gt; time() + 1, 0 );
      },
      tick =&gt; sub {
        print &quot;tick $_[ARG0]\n&quot;;
        $_[KERNEL]-&gt;alarm( tock =&gt; time() + 1, $_[ARG0] + 1 );
      },
      tock =&gt; sub {
        print &quot;tock $_[ARG0]\n&quot;;
        $_[KERNEL]-&gt;alarm( tick =&gt; time() + 1, $_[ARG0] + 1 );
      },
    }
  );
</pre>
<p><b>alarm()</b> returns 0 on success or a true value on failure. Usually EINVAL to signal an invalid parameter, such as an undefined EVENT_NAME.</p>
<p>alarm_add EVENT_NAME, EPOCH_TIME [, PARAMETER_LIST]</p>
<p><b>alarm_add()</b> is used to add a new alarm timer named EVENT_NAME without clearing existing timers. EPOCH_TIME is a required parameter. Otherwise the semantics are identical to <b>alarm()</b>.</p>
<p>A program may use <b>alarm_add()</b> without first using <b>alarm()</b>.</p>

<pre>  POE::Session-&gt;create(
    inline_states =&gt; {
      _start =&gt; sub {
        $_[KERNEL]-&gt;alarm_add( tick =&gt; time() + 1.0, 1_000_000 );
        $_[KERNEL]-&gt;alarm_add( tick =&gt; time() + 1.5, 2_000_000 );
      },
      tick =&gt; sub {
        print &quot;tick $_[ARG0]\n&quot;;
        $_[KERNEL]-&gt;alarm_add( tock =&gt; time() + 1, $_[ARG0] + 1 );
      },
      tock =&gt; sub {
        print &quot;tock $_[ARG0]\n&quot;;
        $_[KERNEL]-&gt;alarm_add( tick =&gt; time() + 1, $_[ARG0] + 1 );
      },
    }
  );
</pre>
<p><b>alarm_add()</b> returns 0 on success or EINVAL if EVENT_NAME or EPOCH_TIME is undefined.</p>
<p>delay EVENT_NAME [, DURATION_SECONDS [, PARAMETER_LIST] ]</p>
<p><b>delay()</b> clears all existing timers in the current session with the same EVENT_NAME. It then sets a new timer, named EVENT_NAME, that will fire EVENT_NAME at the current session when DURATION_SECONDS have elapsed from &quot;now&quot;. An optional PARAMETER_LIST may be passed along to the timer's handler.</p>
<p>Omitting the DURATION_SECONDS and subsequent parameters causes <b>delay()</b> to clear the EVENT_NAME timers in the current session without setting a new one.</p>
<p>DURATION_SECONDS may be or include fractional seconds. As with all of POE's timers, accuracy falls off steeply after 1/100 second. Mileage will vary depending on your CPU speed and your OS time resolution.</p>
<p>POE's event queue is time-ordered, so a timer due before <b>time()</b> will be delivered ahead of other events but not before timers with even earlier due times. Therefore a delay () with a zero or negative DURATION_SECONDS jumps ahead of the queue.</p>
<p><b>delay()</b> may be considered a shorthand form of <b>alarm()</b>, but there are subtle differences in timing issues. This code is roughly equivalent to the <b>alarm()</b> example.</p>

<pre>  POE::Session-&gt;create(
    inline_states =&gt; {
      _start =&gt; sub {
        $_[KERNEL]-&gt;delay( tick =&gt; 1, 0 );
      },
      tick =&gt; sub {
        print &quot;tick $_[ARG0]\n&quot;;
        $_[KERNEL]-&gt;delay( tock =&gt; 1, $_[ARG0] + 1 );
      },
      tock =&gt; sub {
        print &quot;tock $_[ARG0]\n&quot;;
        $_[KERNEL]-&gt;delay( tick =&gt; 1, $_[ARG0] + 1 );
      },
    }
  );
</pre>
<p><b>delay()</b> returns 0 on success or a reason for failure: EINVAL if EVENT_NAME is undefined.</p>
<p>delay_add EVENT_NAME, DURATION_SECONDS [, PARAMETER_LIST]</p>
<p><b>delay_add()</b> is used to add a new delay timer named EVENT_NAME without clearing existing timers. DURATION_SECONDS is a required parameter. Otherwise the semantics are identical to <b>delay()</b>.</p>
<p>A program may use <b>delay_add()</b> without first using <b>delay()</b>.</p>

<pre>  POE::Session-&gt;create(
    inline_states =&gt; {
      _start =&gt; sub {
        $_[KERNEL]-&gt;delay_add( tick =&gt; 1.0, 1_000_000 );
        $_[KERNEL]-&gt;delay_add( tick =&gt; 1.5, 2_000_000 );
      },
      tick =&gt; sub {
        print &quot;tick $_[ARG0]\n&quot;;
        $_[KERNEL]-&gt;delay_add( tock =&gt; 1, $_[ARG0] + 1 );
      },
      tock =&gt; sub {
        print &quot;tock $_[ARG0]\n&quot;;
        $_[KERNEL]-&gt;delay_add( tick =&gt; 1, $_[ARG0] + 1 );
      },
    }
  );
</pre>
<p><b>delay_add()</b> returns 0 on success or EINVAL if EVENT_NAME or EPOCH_TIME is undefined.</p>
<p><i>Identifier-Based Timers</i></p>
<p>A second way to manage timers is through identifiers. Setting an alarm or delay with the &quot;identifier&quot; methods allows a program to manipulate several timers with the same name in the same session. As covered in <b>alarm()</b> and <b>delay()</b> however, it's possible to mix named and identified timer calls, but the consequences may not always be expected.</p>
<p>alarm_set EVENT_NAME, EPOCH_TIME [, PARAMETER_LIST]</p>
<p><b>alarm_set()</b> sets an alarm, returning a unique identifier that can be used to adjust or remove the alarm later. Unlike <b>alarm()</b>, it does not first clear existing timers with the same EVENT_NAME. Otherwise the semantics are identical to <b>alarm()</b>.</p>

<pre>  POE::Session-&gt;create(
    inline_states =&gt; {
      _start =&gt; sub {
        $_[HEAP]{alarm_id} = $_[KERNEL]-&gt;alarm_set(
          party =&gt; time() + 1999
        );
        $_[KERNEL]-&gt;delay(raid =&gt; 1);
      },
      raid =&gt; sub {
        $_[KERNEL]-&gt;alarm_remove( delete $_[HEAP]{alarm_id} );
      },
    }
  );
</pre>
<p><b>alarm_set()</b> returns false if it fails and sets $! with the explanation. $! will be EINVAL if EVENT_NAME or TIME is undefined.</p>
<p>alarm_adjust ALARM_ID, DELTA_SECONDS</p>
<p><b>alarm_adjust()</b> adjusts an existing timer's due time by DELTA_SECONDS, which may be positive or negative. It may even be zero, but that's not as useful. On success, it returns the timer's new due time since the start of the UNIX epoch.</p>
<p>It's possible to <b>alarm_adjust()</b> timers created by <b>delay_set()</b> as well as <b>alarm_set()</b>.</p>
<p>This example moves an alarm's due time ten seconds earlier.</p>

<pre>  use POSIX qw(strftime);
  POE::Session-&gt;create(
    inline_states =&gt; {
      _start =&gt; sub {
        $_[HEAP]{alarm_id} = $_[KERNEL]-&gt;alarm_set(
          party =&gt; time() + 1999
        );
        $_[KERNEL]-&gt;delay(postpone =&gt; 1);
      },
      postpone =&gt; sub {
        my $new_time = $_[KERNEL]-&gt;alarm_adjust(
          $_[HEAP]{alarm_id}, -10
        );
        print(
          &quot;Now we're gonna party like it's &quot;,
          strftime(&quot;%F %T&quot;, gmtime($new_time)), &quot;\n&quot;
        );
      },
    }
  );
</pre>
<p><b>alarm_adjust()</b> returns Boolean false if it fails, setting $! to the reason why. $! may be EINVAL if ALARM_ID or DELTA_SECONDS are undefined. It may be ESRCH if ALARM_ID no longer refers to a pending timer. $! may also contain EPERM if ALARM_ID is valid but belongs to a different session.</p>
<p>alarm_remove ALARM_ID</p>
<p><b>alarm_remove()</b> removes the alarm identified by ALARM_ID. ALARM_ID comes from a previous <b>alarm_set()</b> or <b>delay_set()</b> call.</p>
<p>Upon success, <b>alarm_remove()</b> returns something true based on its context. In a list context, it returns three things: The removed alarm's event name, the UNIX time it was due to go off, and a reference to the PARAMETER_LIST (if any) assigned to the timer when it was created. If necessary, the timer can be re-set with this information.</p>

<pre>  POE::Session-&gt;create(
    inline_states =&gt; {
      _start =&gt; sub {
        $_[HEAP]{alarm_id} = $_[KERNEL]-&gt;alarm_set(
          party =&gt; time() + 1999
        );
        $_[KERNEL]-&gt;delay(raid =&gt; 1);
      },
      raid =&gt; sub {
        my ($name, $time, $param) = $_[KERNEL]-&gt;alarm_remove(
          $_[HEAP]{alarm_id}
        );
        print(
          &quot;Removed alarm for event $name due at $time with @$param\n&quot;
        );
        # Or reset it, if you'd like.  Possibly after modification.
        $_[KERNEL]-&gt;alarm_set($name, $time, @$param);
      },
    }
  );
</pre>
<p>In a scalar context, it returns a reference to a list of the three things above.</p>

<pre>  # Remove and reset an alarm.
  my $alarm_info = $_[KERNEL]-&gt;alarm_remove( $alarm_id );
  my $new_id = $_[KERNEL]-&gt;alarm_set(
    $alarm_info[0], $alarm_info[1], @{$alarm_info[2]}
  );
</pre>
<p>Upon failure, however, <b>alarm_remove()</b> returns a Boolean false value and sets $! with the reason why the call failed:</p>
<p>EINVAL (&quot;Invalid argument&quot;) indicates a problem with one or more parameters, usually an undefined ALARM_ID.</p>
<p>ESRCH (&quot;No such process&quot;) indicates that ALARM_ID did not refer to a pending alarm.</p>
<p>EPERM (&quot;Operation not permitted&quot;). A session cannot remove an alarm it does not own.</p>
<p>alarm_remove_all</p>
<p><b>alarm_remove_all()</b> removes all the pending timers for the current session, regardless of creation method or type. This method takes no arguments. It returns information about the alarms that were removed, either as a list of alarms or a list reference depending whether <b>alarm_remove_all()</b> is called in scalar or list context.</p>
<p>Each removed alarm's information is identical to the format explained in <b>alarm_remove()</b>.</p>

<pre>  sub some_event_handler {
    my @removed_alarms = $_[KERNEL]-&gt;alarm_remove_all();
    foreach my $alarm (@removed_alarms) {
      my ($name, $time, $param) = @$alarm;
      ...;
    }
  }
</pre>
<p>delay_set EVENT_NAME, DURATION_SECONDS [, PARAMETER_LIST]</p>
<p><b>delay_set()</b> sets a timer for DURATION_SECONDS in the future. The timer will be dispatched to the code associated with EVENT_NAME in the current session. An optional PARAMETER_LIST will be passed through to the handler. It returns the same sort of things that <b>alarm_set()</b> does.</p>

<pre>  POE::Session-&gt;create(
    inline_states =&gt; {
      _start =&gt; sub {
        $_[KERNEL]-&gt;delay_set(&quot;later&quot;, 5, &quot;hello&quot;, &quot;world&quot;);
      },
      later =&gt; sub {
        print &quot;@_[ARG0..#$_]\n&quot;;
      }
    }
  );
</pre>
<p>delay_adjust ALARM_ID, SECONDS_FROM_NOW</p>
<p><b>delay_adjust()</b> changes a timer's due time to be SECONDS_FROM_NOW. It's useful for refreshing watchdog- or timeout-style timers. On success it returns the new absolute UNIX time the timer will be due.</p>
<p>It's possible for <b>delay_adjust()</b> to adjust timers created by <b>alarm_set()</b> as well as <b>delay_set()</b>.</p>

<pre>  use POSIX qw(strftime);
  POE::Session-&gt;create(
    inline_states =&gt; {
      # Setup.
      # ... omitted.
      got_input =&gt; sub {
        my $new_time = $_[KERNEL]-&gt;delay_adjust(
          $_[HEAP]{input_timeout}, 60
        );
        print(
          &quot;Refreshed the input timeout.  Next may occur at &quot;,
          strftime(&quot;%F %T&quot;, gmtime($new_time)), &quot;\n&quot;
        );
      },
    }
  );
</pre>
<p>On failure it returns Boolean false and sets $! to a reason for the failure. See the explanation of $! for <b>alarm_adjust()</b>.</p>
<p>delay_remove is not needed</p>
<p>There is no <b>delay_remove()</b>. Timers are all identical internally, so <b>alarm_remove()</b> will work with timer IDs returned by <b>delay_set()</b>.</p>
<p>delay_remove_all is not needed</p>
<p>There is no <b>delay_remove_all()</b>. Timers are all identical internally, so <b>alarm_remove_all()</b> clears them all regardless how they were created.</p>
<p><i>Comparison</i></p>
<p>Below is a table to help compare the various delayed message-sending methods</p>

<pre>  +-----------+------------------+---------------------+------------+
  |           | time argument    | clears other events | returns on |
  | method    | passed to method | of the same name    | success    |
  +-----------+------------------+---------------------+------------+
  | delay_set | seconds from now | N                   | alarm_id   |
  | delay     | seconds from now | Y                   | 0 (false)  |
  | alarm_set | unix epoch time  | N                   | alarm_id   |
  | alarm     | unix epoch time  | Y                   | 0 (false)  |
  +-----------+------------------+---------------------+------------+
</pre> <h3>Session Identifiers (IDs and Aliases)</h3>
<p>A session may be referred to by its object references (either blessed or stringified), a session ID, or one or more symbolic names we call aliases.</p>
<p>Every session is represented by an object, so session references are fairly straightforward. POE::Kernel may reference these objects. For instance, <b>post()</b> may use $_[SENDER] as a destination:</p>

<pre>  POE::Session-&gt;create(
    inline_states =&gt; {
      _start =&gt; sub { $_[KERNEL]-&gt;alias_set(&quot;echoer&quot;) },
      ping =&gt; sub {
        $_[KERNEL]-&gt;post( $_[SENDER], &quot;pong&quot;, @_[ARG0..$#_] );
      }
    }
  );
</pre>
<p>POE also recognized stringified Session objects for convenience and as a form of weak reference. Here $_[SENDER] is wrapped in quotes to stringify it:</p>

<pre>  POE::Session-&gt;create(
    inline_states =&gt; {
      _start =&gt; sub { $_[KERNEL]-&gt;alias_set(&quot;echoer&quot;) },
      ping =&gt; sub {
        $_[KERNEL]-&gt;post( &quot;$_[SENDER]&quot;, &quot;pong&quot;, @_[ARG0..$#_] );
      }
    }
  );
</pre>
<p>Every session is assigned a unique ID at creation time. No two active sessions will have the same ID, but IDs may be reused over time. The combination of a kernel ID and a session ID should be sufficient as a global unique identifier.</p>

<pre>  POE::Session-&gt;create(
    inline_states =&gt; {
      _start =&gt; sub { $_[KERNEL]-&gt;alias_set(&quot;echoer&quot;) },
      ping =&gt; sub {
        $_[KERNEL]-&gt;delay(
          pong_later =&gt; rand(5), $_[SENDER]-&gt;ID, @_[ARG0..$#_]
        );
      },
      pong_later =&gt; sub {
        $_[KERNEL]-&gt;post( $_[ARG0], &quot;pong&quot;, @_[ARG1..$#_] );
      }
    }
  );
</pre>
<p>Kernels also maintain a global session namespace or dictionary from which may be used to map a symbolic aliases to a session. Once an alias is mapping has been created, that alias may be used to refer to the session wherever a session may be specified.</p>
<p>In the previous examples, each echoer service has set an &quot;echoer&quot; alias. Another session can post a ping request to the echoer session by using that alias rather than a session object or ID. For example:</p>

<pre>  POE::Session-&gt;create(
    inline_states =&gt; {
      _start =&gt; sub { $_[KERNEL]-&gt;post(echoer =&gt; ping =&gt; &quot;whee!&quot; ) },
      pong =&gt; sub { print &quot;@_[ARG0..$#_]\n&quot; }
    }
  );
</pre>
<p>A session with an alias will not stop until all other activity has stopped. Aliases are treated as a kind of event watcher. Events come from active sessions. Aliases therefore become useless when there are no active sessions left. Rather than leaving the program running in a &quot;zombie&quot; state, POE detects this deadlock condition and triggers a cleanup. See &quot;Signal Classes&quot; for more information.</p>
<p><i>alias_set ALIAS</i></p>
<p><b>alias_set()</b> maps an ALIAS in POE::Kernel's dictionary to the current session. The ALIAS may then be used nearly everywhere a session reference, stringified reference, or ID is expected.</p>
<p>Sessions may have more than one alias. Each alias must be defined in a separate <b>alias_set()</b> call. A single alias may not refer to more than one session.</p>
<p>Multiple alias examples are above.</p>
<p><b>alias_set()</b> returns 0 on success, or a nonzero failure indicator: EEXIST (&quot;File exists&quot;) indicates that the alias is already assigned to to a different session.</p>
<p><i>alias_remove ALIAS</i></p>
<p><b>alias_remove()</b> removes an ALIAS for the current session from POE::Kernel's dictionary. The ALIAS will no longer refer to the current session. This does not negatively affect events already posted to POE's queue. Alias resolution occurs at <b>post()</b> time, not at delivery time.</p>

<pre>  POE::Session-&gt;create(
    inline_states =&gt; {
      _start =&gt; sub {
        $_[KERNEL]-&gt;alias_set(&quot;short_window&quot;);
        $_[KERNEL]-&gt;delay(close_window =&gt; 1);
      },
      close_window =&gt; {
        $_[KERNEL]-&gt;alias_remove(&quot;short_window&quot;);
      }
    }
  );
</pre>
<p><b>alias_remove()</b> returns 0 on success or a nonzero failure code: ESRCH (&quot;No such process&quot;) indicates that the ALIAS is not currently in POE::Kernel's dictionary. EPERM (&quot;Operation not permitted&quot;) means that the current session may not remove the ALIAS because it is in use by some other session.</p>
<p><i>alias_resolve ALIAS</i></p>
<p><b>alias_resolve()</b> returns a session reference corresponding to a given ALIAS. Actually, the ALIAS may be a stringified session reference, a session ID, or an alias previously registered by <b>alias_set()</b>.</p>
<p>One use for <b>alias_resolve()</b> is to detect whether another session has gone away:</p>

<pre>  unless (defined $_[KERNEL]-&gt;alias_resolve(&quot;Elvis&quot;)) {
    print &quot;Elvis has left the building.\n&quot;;
  }
</pre>
<p>As previously mentioned, <b>alias_resolve()</b> returns a session reference or undef on failure. Failure also sets $! to ESRCH (&quot;No such process&quot;) when the ALIAS is not currently in POE::Kernel's.</p>
<p><i>alias_list [SESSION_REFERENCE]</i></p>
<p><b>alias_list()</b> returns a list of aliases associated with a specific SESSION, or with the current session if SESSION is omitted. <b>alias_list()</b> returns an empty list if the requested SESSION has no aliases.</p>
<p>SESSION may be a session reference (blessed or stringified), a session ID, or a session alias.</p>

<pre>  POE::Session-&gt;create(
    inline_states =&gt; {
      $_[KERNEL]-&gt;alias_set(&quot;mi&quot;);
      print(
        &quot;The names I call myself: &quot;,
        join(&quot;, &quot;, $_[KERNEL]-&gt;alias_list()),
        &quot;\n&quot;
      );
    }
  );
</pre>
<p><i>ID_id_to_session SESSION_ID</i></p>
<p><b>ID_id_to_session()</b> translates a session ID into a session reference. It's a special-purpose subset of <b>alias_resolve()</b>, so it's a little faster and somewhat less flexible.</p>

<pre>  unless (defined $_[KERNEL]-&gt;ID_id_to_session($session_id)) {
    print &quot;Session $session_id doesn't exist.\n&quot;;
  }
</pre>
<p><b>ID_id_to_session()</b> returns undef if a lookup failed. $! will be set to ESRCH (&quot;No such process&quot;).</p>
<p><i>ID_session_to_id SESSION_REFERENCE</i></p>
<p><b>ID_session_to_id()</b> converts a blessed or stringified SESSION_REFERENCE into a session ID. It's more practical for stringified references, as programs can call the POE::Session <b>ID()</b> method on the blessed ones. These statements are equivalent:</p>

<pre>  $id = $_[SENDER]-&gt;ID();
  $id = $_[KERNEL]-&gt;ID_session_to_id($_[SENDER]);
  $id = $_[KERNEL]-&gt;ID_session_to_id(&quot;$_[SENDER]&quot;);
</pre>
<p>As with other POE::Kernel lookup methods, <b>ID_session_to_id()</b> returns undef on failure, setting $! to ESRCH (&quot;No such process&quot;).</p> <h3>I/O Watchers (Selects)</h3>
<p>No event system would be complete without the ability to asynchronously watch for I/O events. POE::Kernel implements the lowest level watchers, which are called &quot;selects&quot; because they were historically implemented using Perl's built-in <b><a href="/docs/linux/man/2-select/">select</a></b>(2) function.</p>
<p>Applications handle I/O readiness events by performing some activity on the underlying filehandle. Read-readiness might be handled by reading from the handle. Write-readiness by writing to it.</p>
<p>All I/O watcher events include two parameters. &quot;ARG0&quot; contains the handle that is ready for work. &quot;ARG1&quot; contains an integer describing what's ready.</p>

<pre>  sub handle_io {
    my ($handle, $mode) = @_[ARG0, ARG1];
    print &quot;File $handle is ready for &quot;;
    if ($mode == 0) {
      print &quot;reading&quot;;
    }
    elsif ($mode == 1) {
      print &quot;writing&quot;;
    }
    elsif ($mode == 2) {
      print &quot;out-of-band reading&quot;;
    }
    else {
      die &quot;unknown mode $mode&quot;;
    }
    print &quot;\n&quot;;
    # ... do something here
  }
</pre>
<p>The remaining parameters, @_[ARG2..$%_], contain additional parameters that were passed to the POE::Kernel method that created the watcher.</p>
<p>POE::Kernel conditions filehandles to be 8-bit clean and non-blocking. Programs that need them conditioned differently should set them up after starting POE I/O watchers. If you are running a Perl older than 5.8.1 and is using tied filehandles, you need to set non-blocking mode yourself as IO::Handle does not work well. See &lt;https://rt.cpan.org/Ticket/Display.html?id=67545&gt; for more info.</p>
<p>I/O watchers will prevent sessions from stopping.</p>
<p><i>select_read FILE_HANDLE [, EVENT_NAME [, ADDITIONAL_PARAMETERS] ]</i></p>
<p><b>select_read()</b> starts or stops the current session from watching for incoming data on a given FILE_HANDLE. The watcher is started if EVENT_NAME is specified, or stopped if it's not. ADDITIONAL_PARAMETERS, if specified, will be passed to the EVENT_NAME handler as @_[ARG2..$#_].</p>

<pre>  POE::Session-&gt;create(
    inline_states =&gt; {
      _start =&gt; sub {
        $_[HEAP]{socket} = IO::Socket::INET-&gt;new(
          PeerAddr =&gt; &quot;localhost&quot;,
          PeerPort =&gt; 25,
        );
        $_[KERNEL]-&gt;select_read( $_[HEAP]{socket}, &quot;got_input&quot; );
        $_[KERNEL]-&gt;delay(timed_out =&gt; 1);
      },
      got_input =&gt; sub {
        my $socket = $_[ARG0];
        while (sysread($socket, my $buf = &quot;&quot;, 8192)) {
          print $buf;
        }
      },
      timed_out =&gt; sub {
        $_[KERNEL]-&gt;select_read( delete $_[HEAP]{socket} );
      },
    }
  );
</pre>
<p><b>select_read()</b> does not return anything significant.</p>
<p><i>select_write FILE_HANDLE [, EVENT_NAME [, ADDITIONAL_PARAMETERS] ]</i></p>
<p><b>select_write()</b> follows the same semantics as <b>select_read()</b>, but it starts or stops a watcher that looks for write-readiness. That is, when EVENT_NAME is delivered, it means that FILE_HANDLE is ready to be written to.</p>
<p><b>select_write()</b> does not return anything significant.</p>
<p><i>select_expedite FILE_HANDLE [, EVENT_NAME [, ADDITIONAL_PARAMETERS] ]</i></p>
<p><b>select_expedite()</b> does the same sort of thing as <b>select_read()</b> and <b>select_write()</b>, but it watches a FILE_HANDLE for out-of-band data ready to be input from a FILE_HANDLE. Hardly anybody uses this, but it exists for completeness' sake.</p>
<p>An EVENT_NAME event will be delivered whenever the FILE_HANDLE can be read from out-of-band. Out-of-band data is considered &quot;expedited&quot; because it is often ahead of a socket's normal data.</p>
<p><b>select_expedite()</b> does not return anything significant.</p>
<p><i>select_pause_read FILE_HANDLE</i></p>
<p><b>select_pause_read()</b> is a lightweight way to pause a FILE_HANDLE input watcher without performing all the bookkeeping of a <b>select_read()</b>. It's used with <b>select_resume_read()</b> to implement input flow control.</p>
<p>Input that occurs on FILE_HANDLE will backlog in the operating system buffers until <b>select_resume_read()</b> is called.</p>
<p>A side effect of bypassing the <b>select_read()</b> bookkeeping is that a paused FILE_HANDLE will not prematurely stop the current session.</p>
<p><b>select_pause_read()</b> does not return anything significant.</p>
<p><i>select_resume_read FILE_HANDLE</i></p>
<p><b>select_resume_read()</b> resumes a FILE_HANDLE input watcher that was previously paused by <b>select_pause_read()</b>. See <b>select_pause_read()</b> for more discussion on lightweight input flow control.</p>
<p>Data backlogged in the operating system due to a <b>select_pause_read()</b> call will become available after <b>select_resume_read()</b> is called.</p>
<p><b>select_resume_read()</b> does not return anything significant.</p>
<p><i>select_pause_write FILE_HANDLE</i></p>
<p><b>select_pause_write()</b> pauses a FILE_HANDLE output watcher the same way <b>select_pause_read()</b> does for input. Please see <b>select_pause_read()</b> for further discussion.</p>
<p><i>select_resume_write FILE_HANDLE</i></p>
<p><b>select_resume_write()</b> resumes a FILE_HANDLE output watcher the same way that <b>select_resume_read()</b> does for input. See <b>select_resume_read()</b> for further discussion.</p>
<p><i>select FILE_HANDLE [, EV_READ [, EV_WRITE [, EV_EXPEDITE [, ARGS] ] ] ]</i></p>
<p>POE::Kernel's <b>select()</b> method sets or clears a FILE_HANDLE's read, write and expedite watchers at once. It's a little more expensive than calling <b>select_read()</b>, <b>select_write()</b> and <b>select_expedite()</b> manually, but it's significantly more convenient.</p>
<p>Defined event names enable their corresponding watchers, and undefined event names disable them. This turns off all the watchers for a FILE_HANDLE:</p>

<pre>  sub stop_io {
    $_[KERNEL]-&gt;select( $_[HEAP]{file_handle} );
  }
</pre>
<p>This statement:</p>

<pre>  $_[KERNEL]-&gt;select( $file_handle, undef, &quot;write_event&quot;, undef, @stuff );
</pre>
<p>is equivalent to:</p>

<pre>  $_[KERNEL]-&gt;select_read( $file_handle );
  $_[KERNEL]-&gt;select_write( $file_handle, &quot;write_event&quot;, @stuff );
  $_[KERNEL]-&gt;select_expedite( $file_handle );
</pre>
<p>POE::Kernel's <b>select()</b> should not be confused with Perl's built-in <b>select()</b> function.</p>
<p>As with the other I/O watcher methods, <b>select()</b> does not return a meaningful value.</p> <h3>Session Management</h3>
<p>Sessions are dynamic. They may be created and destroyed during a program's lifespan. When a session is created, it becomes the &quot;child&quot; of the current session. The creator -- the current session -- becomes its &quot;parent&quot; session. This is loosely modeled after UNIX processes.</p>
<p>The most common session management is done by creating new sessions and allowing them to eventually stop.</p>
<p>Every session has a parent, even the very first session created. Sessions without obvious parents are children of the program's POE::Kernel instance.</p>
<p>Child sessions will keep their parents active. See &quot;Session Lifespans&quot; for more about why sessions stay alive.</p>
<p>The parent/child relationship tree also governs the way many signals are dispatched. See &quot;Common Signal Dispatching&quot; for more information on that.</p>
<p><i>Session Management Events (_start, _stop, _parent, _child)</i></p>
<p>POE::Kernel provides four session management events: _start, _stop, _parent and _child. They are invoked synchronously whenever a session is newly created or just about to be destroyed.</p>
<dl> 
<dt>_start</dt> 
<dd>_start should be familiar by now. POE dispatches the _start event to initialize a session after it has been registered under POE::Kernel. What is not readily apparent, however, is that it is invoked before the POE::Session constructor returns. <p>Within the _start handler, the event's sender is the session that created the new session. Otherwise known as the new session's <i>parent</i>. Sessions created before POE::Kernel-&gt;<b>run()</b> is called will be descendents of the program's POE::Kernel singleton.</p> <p>The _start handler's return value is passed to the parent session in a _child event, along with the notification that the parent's new child was created successfully. See the discussion of _child for more details.</p>  <pre>  POE::Session-&gt;create(
    inline_states =&gt; { _start=&gt; \&amp;_start },
    args =&gt; [ $some, $args ]
  );
  sub _start {
    my ( $some, $args ) = @_[ ARG0, ARG1 ];
    # ....
  }
    </pre> </dd> 
<dt>_stop</dt> 
<dd>_stop is a little more mysterious. POE calls a _stop handler when a session is irrevocably about to be destroyed. Part of session destruction is the forcible reclamation of its resources (events, timers, message events, etc.) so it's not possible to <b>post()</b> a message from _stop's handler. A program is free to try, but the event will be destroyed before it has a chance to be dispatched. <p>the _stop handler's return value is passed to the parent's _child event. See _child for more details.</p> <p>_stop is usually invoked when a session has no further reason to live, although signals may cause them to stop sooner.</p> <p>The corresponding _child handler is invoked synchronously just after _stop returns.</p> </dd> 
<dt>_parent</dt> 
<dd>_parent is used to notify a child session when its parent has changed. This usually happens when a session is first created. It can also happen when a child session is detached from its parent. See detach_child and &quot;detach_myself&quot;. <p>_parent's ARG0 contains the session's previous parent, and ARG1 contains its new parent.</p>  <pre>  sub _parent {
    my ( $old_parent, $new_parent ) = @_[ ARG0, ARG1 ];
    print(
      &quot;Session &quot;, $_[SESSION]-&gt;ID,
      &quot; parent changed from session &quot;, $old_parent-&gt;ID,
      &quot; to session &quot;, $new_parent-&gt;ID,
      &quot;\n&quot;
    );
  }
    </pre> </dd> 
<dt>_child</dt> 
<dd>_child notifies one session when a child session has been created, destroyed, or reassigned to or from another parent. It's usually dispatched when sessions are created or destroyed. It can also happen when a session is detached from its parent. <p>_child includes some information in the &quot;arguments&quot; portion of @_. Typically ARG0, ARG1 and ARG2, but these may be overridden by a different POE::Session class:</p> <p>ARG0 contains a string describing what has happened to the child. The string may be 'create' (the child session has been created), 'gain' (the child has been given by another session), or 'lose' (the child session has stopped or been given away).</p> <p>In all cases, ARG1 contains a reference to the child session.</p> <p>In the 'create' case, ARG2 holds the value returned by the child session's _start handler. Likewise, ARG2 holds the _stop handler's return value for the 'lose' case.</p>  <pre>  sub _child {
    my( $reason, $child ) = @_[ ARG0, ARG1 ];
    if( $reason eq 'create' ) {
      my $retval = $_[ ARG2 ];
    }
    # ...
  }
    </pre> </dd>
</dl>
<p>The events are delivered in specific orders.</p>
<p>When a new session is created:</p>
<dl> 
<dt>1.</dt> 
<dd>The session's constructor is called.</dd> 
<dt>2.</dt> 
<dd>The session is put into play. That is, POE::Kernel enters the session into its bookkeeping.</dd> 
<dt>3.</dt> 
<dd>The new session receives _start.</dd> 
<dt>4.</dt> 
<dd>The parent session receives _child ('create'), the new session reference, and the new session's _start's return value.</dd> 
<dt>5.</dt> 
<dd>The session's constructor returns.</dd>
</dl>
<p>When an old session stops:</p>
<dl> 
<dt>1.</dt> 
<dd>If the session has children of its own, they are given to the session's parent. This triggers one or more _child ('gain') events in the parent, and a _parent in each child.</dd> 
<dt>2.</dt> 
<dd>Once divested of its children, the stopping session receives a _stop event.</dd> 
<dt>3.</dt> 
<dd>The stopped session's parent receives a _child ('lose') event with the departing child's reference and _stop handler's return value.</dd> 
<dt>4.</dt> 
<dd>The stopped session is removed from play, as are all its remaining resources.</dd> 
<dt>5.</dt> 
<dd>The parent session is checked for idleness. If so, garbage collection will commence on it, and it too will be stopped</dd>
</dl>
<p>When a session is detached from its parent:</p>
<dl> 
<dt>1.</dt> 
<dd>The parent session of the session being detached is notified with a _child ('lose') event. The _stop handler's return value is undef since the child is not actually stopping.</dd> 
<dt>2.</dt> 
<dd>The detached session is notified with a _parent event that its new parent is POE::Kernel itself.</dd> 
<dt>3.</dt> 
<dd>POE::Kernel's bookkeeping data is adjusted to reflect the change of parentage.</dd> 
<dt>4.</dt> 
<dd>The old parent session is checked for idleness. If so, garbage collection will commence on it, and it too will be stopped</dd>
</dl>
<p><i>Session Management Methods</i></p>
<p>These methods allow sessions to be detached from their parents in the rare cases where the parent/child relationship gets in the way.</p>
<p>detach_child CHILD_SESSION</p>
<p><b>detach_child()</b> detaches a particular CHILD_SESSION from the current session. On success, the CHILD_SESSION will become a child of the POE::Kernel instance, and <b>detach_child()</b> will return true. On failure however, <b>detach_child()</b> returns false and sets $! to explain the nature of the failure:</p>
<dl> 
<dt>ESRCH (&quot;No such process&quot;).</dt> 
<dd>The CHILD_SESSION is not a valid session.</dd> 
<dt>EPERM (&quot;Operation not permitted&quot;).</dt> 
<dd>The CHILD_SESSION exists, but it is not a child of the current session.</dd>
</dl>
<p><b>detach_child()</b> will generate &quot;_parent&quot; and/or &quot;_child&quot; events to the appropriate sessions. See Session Management Events for a detailed explanation of these events. See above for the order the events are generated.</p>
<p>detach_myself</p>
<p><b>detach_myself()</b> detaches the current session from its current parent. The new parent will be the running POE::Kernel instance. It returns true on success. On failure it returns false and sets $! to explain the nature of the failure:</p>
<dl> 
<dt>EPERM (&quot;Operation not permitted&quot;).</dt> 
<dd>The current session is already a child of POE::Kernel, so it may not be detached.</dd>
</dl>
<p><b>detach_child()</b> will generate &quot;_parent&quot; and/or &quot;_child&quot; events to the appropriate sessions. See Session Management Events for a detailed explanation of these events. See above for the order the events are generated.</p> <h3>Signals</h3>
<p>POE::Kernel provides methods through which a program can register interest in signals that come along, can deliver its own signals without resorting to system calls, and can indicate that signals have been handled so that default behaviors are not necessary.</p>
<p>Signals are <i>action at a distance</i> by nature, and their implementation requires widespread synchronization between sessions (and reentrancy in the dispatcher, but that's an implementation detail). Perfecting the semantics has proven difficult, but POE tries to do the Right Thing whenever possible.</p>
<p>POE does not register %SIG handlers for signals until <b>sig()</b> is called to watch for them. Therefore a signal's default behavior occurs for unhandled signals. That is, SIGINT will gracelessly stop a program, SIGWINCH will do nothing, SIGTSTP will pause a program, and so on.</p>
<p><i>Signal Classes</i></p>
<p>There are three signal classes. Each class defines a default behavior for the signal and whether the default can be overridden. They are:</p>
<p>Benign, advisory, or informative signals</p>
<p>These are three names for the same signal class. Signals in this class notify a session of an event but do not terminate the session if they are not handled.</p>
<p>It is possible for an application to create its own benign signals. See &quot;signal&quot; below.</p>
<p>Terminal signals</p>
<p>Terminal signals will kill sessions if they are not handled by a &quot;sig_handled&quot;() call. The OS signals that usually kill or dump a process are considered terminal in POE, but they never trigger a coredump. These are: HUP, INT, QUIT and TERM.</p>
<p>There are two terminal signals created by and used within POE:</p>
<dl> 
<dt>DIE</dt> 
<dd>&quot;DIE&quot; notifies sessions that a Perl exception has occurred. See &quot;Exception Handling&quot; for details.</dd> 
<dt>IDLE</dt> 
<dd>The &quot;IDLE&quot; signal is used to notify leftover sessions that a program has run out of things to do.</dd>
</dl>
<p>Nonmaskable signals</p>
<p>Nonmaskable signals are terminal regardless whether <b>sig_handled()</b> is called. The term comes from &quot;NMI&quot;, the non-maskable CPU interrupt usually generated by an unrecoverable hardware exception.</p>
<p>Sessions that receive a non-maskable signal will unavoidably stop. POE implements two non-maskable signals:</p>
<dl> 
<dt>ZOMBIE</dt> 
<dd>This non-maskable signal is fired if a program has received an &quot;IDLE&quot; signal but neither restarted nor exited. The program has become a zombie (that is, it's neither dead nor alive, and only exists to consume braaaains ...er... memory). The &quot;ZOMBIE&quot; signal acts like a cricket bat to the head, bringing the zombie down, for good.</dd> 
<dt>UIDESTROY</dt> 
<dd>This non-maskable signal indicates that a program's user interface has been closed, and the program should take the user's hint and buzz off as well. It's usually generated when a particular GUI widget is closed.</dd>
</dl>
<p><i>Common Signal Dispatching</i></p>
<p>Most signals are not dispatched to a single session. POE's session lineage (parents and children) form a sort of family tree. When a signal is sent to a session, it first passes through any children (and grandchildren, and so on) that are also interested in the signal.</p>
<p>In the case of terminal signals, if any of the sessions a signal passes through calls &quot;sig_handled&quot;(), then the signal is considered taken care of. However if none of them do, then the entire session tree rooted at the destination session is terminated. For example, consider this tree of sessions:</p>

<pre>  POE::Kernel
    Session 2
      Session 4
      Session 5
    Session 3
      Session 6
      Session 7
</pre>
<p>POE::Kernel is the parent of sessions 2 and 3. Session 2 is the parent of sessions 4 and 5. And session 3 is the parent of 6 and 7.</p>
<p>A signal sent to Session 2 may also be dispatched to session 4 and 5 because they are 2's children. Sessions 4 and 5 will only receive the signal if they have registered the appropriate watcher. If the signal is terminal, and none of the signal watchers in sessions 2, 4 and 5 called sig_handled(), all 3 sessions will be terminated.</p>
<p>The program's POE::Kernel instance is considered to be a session for the purpose of signal dispatch. So any signal sent to POE::Kernel will propagate through every interested session in the entire program. This is in fact how OS signals are handled: A global signal handler is registered to forward the signal to POE::Kernel.</p>
<p><i>Signal Semantics</i></p>
<p>All signals come with the signal name in ARG0. The signal name is as it appears in %SIG, with one exception: Child process signals are always &quot;CHLD&quot; even if the current operating system recognizes them as &quot;CLD&quot;.</p>
<p>Certain signals have special semantics:</p>
<p>SIGCHLD</p>
<p>SIGCLD</p>
<p>Both &quot;SIGCHLD&quot; and &quot;SIGCLD&quot; indicate that a child process has exited or been terminated by some signal. The actual signal name varies between operating systems, but POE uses &quot;CHLD&quot; regardless.</p>
<p>Interest in &quot;SIGCHLD&quot; is registered using the &quot;sig_child&quot; method. The &quot;sig&quot;() method also works, but it's not as nice.</p>
<p>The &quot;SIGCHLD&quot; event includes three parameters:</p>
<dl> 
<dt>ARG0</dt> 
<dd>&quot;ARG0&quot; contains the string 'CHLD' (even if the OS calls it SIGCLD, SIGMONKEY, or something else).</dd> 
<dt>ARG1</dt> 
<dd>&quot;ARG1&quot; contains the process ID of the finished child process.</dd> 
<dt>ARG2</dt> 
<dd>And &quot;ARG2&quot; holds the value of $? for the finished process.</dd>
</dl>
<p>Example:</p>

<pre>  sub sig_CHLD {
    my( $name, $PID, $exit_val ) = @_[ ARG0, ARG1, ARG2 ];
    # ...
  }
</pre>
<p>SIGPIPE</p>
<p>SIGPIPE is rarely used since POE provides events that do the same thing. Nevertheless SIGPIPE is supported if you need it. Unlike most events, however, SIGPIPE is dispatched directly to the active session when it's caught. Barring race conditions, the active session should be the one that caused the OS to send the signal in the first place.</p>
<p>The SIGPIPE signal will still propagate to child sessions.</p>
<p>ARG0 is &quot;PIPE&quot;. There is no other information associated with this signal.</p>
<p>SIGWINCH</p>
<p>Window resizes can generate a large number of signals very quickly. This may not be a problem when using perl 5.8.0 or later, but earlier versions may not take kindly to such abuse. You have been warned.</p>
<p>ARG0 is &quot;WINCH&quot;. There is no other information associated with this signal.</p>
<p><i>Exception Handling</i></p>
<p>POE::Kernel provides only one form of exception handling: the &quot;DIE&quot; signal.</p>
<p>When exception handling is enabled (the default), POE::Kernel wraps state invocation in &quot;eval{}&quot;. If the event handler raises an exception, generally with &quot;die&quot;, POE::Kernel will dispatch a &quot;DIE&quot; signal to the event's destination session.</p>
<p>&quot;ARG0&quot; is the signal name, &quot;DIE&quot;.</p>
<p>&quot;ARG1&quot; is a hashref describing the exception:</p>
<dl> 
<dt>error_str</dt> 
<dd>The text of the exception. In other words, $@.</dd> 
<dt>dest_session</dt> 
<dd>Session object of the state that the raised the exception. In other words, $_[SESSION] in the function that died.</dd> 
<dt>event</dt> 
<dd>Name of the event that died.</dd> 
<dt>source_session</dt> 
<dd>Session object that sent the original event. That is, $_[SENDER] in the function that died.</dd> 
<dt>from_state</dt> 
<dd>State from which the original event was sent. That is, $_[CALLER_STATE] in the function that died.</dd> 
<dt>file</dt> 
<dd>Name of the file the event was sent from. That is, $_[CALLER_FILE] in the function that died.</dd> 
<dt>line</dt> 
<dd>Line number the event was sent from. That is, $_[CALLER_LINE] in the function that died.</dd>
</dl>
<p><i>Note that the preceding discussion assumes you are using</i> <i>POE::Session's call semantics.</i></p>
<p>Note that the &quot;DIE&quot; signal is sent to the session that raised the exception, not the session that sent the event that caused the exception to be raised.</p>

<pre>  sub _start {
    $poe_kernel-&gt;sig( DIE =&gt; 'sig_DIE' );
    $poe_kernel-&gt;yield( 'some_event' );
  }
  sub some_event {
    die &quot;I didn't like that!&quot;;
  }
  sub sig_DIE {
    my( $sig, $ex ) = @_[ ARG0, ARG1 ];
    # $sig is 'DIE'
    # $ex is the exception hash
    warn &quot;$$: error in $ex-&gt;{event}: $ex-&gt;{error_str}&quot;;
    $poe_kernel-&gt;sig_handled();
    # Send the signal to session that sent the original event.
    if( $ex-&gt;{source_session} ne $_[SESSION] ) {
      $poe_kernel-&gt;signal( $ex-&gt;{source_session}, 'DIE', $sig, $ex );
    }
  }
</pre>
<p>POE::Kernel's built-in exception handling can be disabled by setting the &quot;POE::Kernel::CATCH_EXCEPTIONS&quot; constant to zero. As with other compile-time configuration constants, it must be set before POE::Kernel is compiled:</p>

<pre>  BEGIN {
    package POE::Kernel;
    use constant CATCH_EXCEPTIONS =&gt; 0;
  }
  use POE;
</pre>
<p>or</p>

<pre>  sub POE::Kernel::CATCH_EXCEPTIONS () { 0 }
  use POE;
</pre> <h3>Signal Watcher Methods</h3>
<p>And finally the methods themselves.</p>
<p><i>sig SIGNAL_NAME [, EVENT_NAME [, LIST] ]</i></p>
<p><b>sig()</b> registers or unregisters an EVENT_NAME event for a particular SIGNAL_NAME, with an optional LIST of parameters that will be passed to the signal's handler---after any data that comes wit the signal.</p>
<p>If EVENT_NAME is defined, the signal handler is registered. Otherwise it's unregistered.</p>
<p>Each session can register only one handler per SIGNAL_NAME. Subsequent registrations will replace previous ones. Multiple sessions may however watch the same signal.</p>
<p>SIGNAL_NAMEs are generally the same as members of %SIG, with two exceptions. First, &quot;CLD&quot; is an alias for &quot;CHLD&quot; (although see &quot;sig_child&quot;). And second, it's possible to send and handle signals created by the application and have no basis in the operating system.</p>

<pre>  sub handle_start {
    $_[KERNEL]-&gt;sig( INT =&gt; &quot;event_ui_shutdown&quot; );
    $_[KERNEL]-&gt;sig( bat =&gt; &quot;holy_searchlight_batman&quot; );
    $_[KERNEL]-&gt;sig( signal =&gt; &quot;main_screen_turn_on&quot; );
  }
</pre>
<p>The operating system may never be able to generate the last two signals, but a POE session can by using POE::Kernel's &quot;signal&quot;() method.</p>
<p>Later on the session may decide not to handle the signals:</p>

<pre>  sub handle_ui_shutdown {
    $_[KERNEL]-&gt;sig( &quot;INT&quot; );
    $_[KERNEL]-&gt;sig( &quot;bat&quot; );
    $_[KERNEL]-&gt;sig( &quot;signal&quot; );
  }
</pre>
<p>More than one session may register interest in the same signal, and a session may clear its own signal watchers without affecting those in other sessions.</p>
<p><b>sig()</b> does not return a meaningful value.</p>
<p><i>sig_child PROCESS_ID [, EVENT_NAME [, LIST] ]</i></p>
<p><b>sig_child()</b> is a convenient way to deliver an EVENT_NAME event when a particular PROCESS_ID has exited. An optional LIST of parameters will be passed to the signal handler after the <b>waitpid()</b> information.</p>
<p>The watcher can be cleared at any time by calling <b>sig_child()</b> with just the PROCESS_ID.</p>
<p>A session may register as many <b>sig_child()</b> handlers as necessary, but a session may only have one per PROCESS_ID.</p>
<p><b>sig_child()</b> watchers are one-shot. They automatically unregister themselves once the EVENT_NAME has been delivered. There's no point in continuing to watch for a signal that will never come again. Other signal handlers persist until they are cleared.</p>
<p><b>sig_child()</b> watchers keep a session alive for as long as they are active. This is unique among POE's signal watchers.</p>
<p>Programs that wish to reliably reap child processes should be sure to call <b>sig_child()</b> before returning from the event handler that forked the process. Otherwise POE::Kernel may have an opportunity to call <b>waitpid()</b> before an appropriate event watcher has been registered.</p>
<p>Programs that reap processes with <b>waitpid()</b> must clear POE's watchers for the same process IDs, otherwise POE will wait indefinitely for processes that never send signals.</p>
<p><b>sig_child()</b> does not return a meaningful value.</p>

<pre>  sub forked_parent {
    my( $heap, $pid, $details ) = @_[ HEAP, ARG0, ARG1 ];
    $poe_kernel-&gt;sig_child( $pid, 'sig_child', $details );
  }
  sub sig_child {
    my( $heap, $sig, $pid, $exit_val, $details ) = @_[ HEAP, ARG0..ARG3 ];
    my $details = delete $heap-&gt;{ $pid };
    warn &quot;$$: Child $pid exited&quot;
    # .... also, $details has been passed from forked_parent()
    # through sig_child()
  }
</pre>
<p><i>sig_handled</i></p>
<p><b>sig_handled()</b> informs POE::Kernel that the currently dispatched signal has been handled by the currently active session. If the signal is terminal, the <b>sig_handled()</b> call prevents POE::Kernel from stopping the sessions that received the signal.</p>
<p>A single signal may be dispatched to several sessions. Only one needs to call <b>sig_handled()</b> to prevent the entire group from being stopped. If none of them call it, however, then they are all stopped together.</p>
<p><b>sig_handled()</b> does not return a meaningful value.</p>

<pre>  sub _start {
    $_[KERNEL]-&gt;sig( INT =&gt; 'sig_INT' );
  }
  sub sig_INT {
    warn &quot;$$ SIGINT&quot;;
    $_[KERNEL]-&gt;sig_handled();
  }
</pre>
<p><i>signal SESSION, SIGNAL_NAME [, ARGS_LIST]</i></p>
<p><b>signal()</b> posts a SIGNAL_NAME signal to a specific SESSION with an optional ARGS_LIST that will be passed to every interested handler. As mentioned elsewhere, the signal may be delivered to SESSION's children, grandchildren, and so on. And if SESSION is the POE::Kernel itself, then all interested sessions will receive the signal.</p>
<p>It is possible to send a signal in POE that doesn't exist in the operating system. <b>signal()</b> places the signal directly into POE's event queue as if they came from the operating system, but they are not limited to signals recognized by <b>kill()</b>. POE uses a few of these fictitious signals for its own global notifications.</p>
<p>For example:</p>

<pre>  sub some_event_handler {
    # Turn on all main screens.
    $_[KERNEL]-&gt;signal( $_[KERNEL], &quot;signal&quot; );
  }
</pre>
<p><b>signal()</b> returns true on success. On failure, it returns false after setting $! to explain the nature of the failure:</p>
<dl> 
<dt>ESRCH (&quot;No such process&quot;)</dt> 
<dd>The SESSION does not exist.</dd>
</dl>
<p>Because all sessions are a child of POE::Kernel, sending a signal to the kernel will propagate the signal to all sessions. This is a cheap form of <i>multicast</i>.</p>

<pre>  $_[KERNEL]-&gt;signal( $_[KERNEL], 'shutdown' );
</pre>
<p><i>signal_ui_destroy WIDGET_OBJECT</i></p>
<p><b>signal_ui_destroy()</b> associates the destruction of a particular WIDGET_OBJECT with the complete destruction of the program's user interface. When the WIDGET_OBJECT destructs, POE::Kernel issues the non-maskable UIDESTROY signal, which quickly triggers mass destruction of all active sessions. POE::Kernel-&gt;<b>run()</b> returns shortly thereafter.</p>

<pre>  sub setup_ui {
    $_[HEAP]{main_widget} = Gtk-&gt;new(&quot;toplevel&quot;);
    # ... populate the main widget here ...
    $_[KERNEL]-&gt;signal_ui_destroy( $_[HEAP]{main_widget} );
  }
</pre>
<p>Detecting widget destruction is specific to each toolkit.</p> <h3>Event Handler Management</h3>
<p>Event handler management methods let sessions hot swap their event handlers at run time. For example, the POE::Wheel objects use <b>state()</b> to dynamically mix their own event handlers into the sessions that create them.</p>
<p>These methods only affect the current session; it would be rude to change another session's handlers.</p>
<p>There is only one method in this group. Since it may be called in several different ways, it may be easier to understand if each is documented separately.</p>
<p><i>state EVENT_NAME [, CODE_REFERNCE]</i></p>
<p><b>state()</b> sets or removes a handler for EVENT_NAME in the current session. The function referred to by CODE_REFERENCE will be called whenever EVENT_NAME events are dispatched to the current session. If CODE_REFERENCE is omitted, the handler for EVENT_NAME will be removed.</p>
<p>A session may only have one handler for a given EVENT_NAME. Subsequent attempts to set an EVENT_NAME handler will replace earlier handlers with the same name.</p>

<pre>  # Stop paying attention to input.  Say goodbye, and
  # trigger a socket close when the message is sent.
  sub send_final_response {
    $_[HEAP]{wheel}-&gt;put(&quot;KTHXBYE&quot;);
    $_[KERNEL]-&gt;state( 'on_client_input' );
    $_[KERNEL]-&gt;state( on_flush =&gt; \&amp;close_connection );
  }
</pre>
<p><i>state EVENT_NAME [, OBJECT_REFERENCE [, OBJECT_METHOD_NAME] ]</i></p>
<p>Set or remove a handler for EVENT_NAME in the current session. If an OBJECT_REFERENCE is given, that object will handle the event. An optional OBJECT_METHOD_NAME may be provided. If the method name is not given, POE will look for a method matching the EVENT_NAME instead. If the OBJECT_REFERENCE is omitted, the handler for EVENT_NAME will be removed.</p>
<p>A session may only have one handler for a given EVENT_NAME. Subsequent attempts to set an EVENT_NAME handler will replace earlier handlers with the same name.</p>

<pre>  $_[KERNEL]-&gt;state( 'some_event', $self );
  $_[KERNEL]-&gt;state( 'other_event', $self, 'other_method' );
</pre>
<p><i>state EVENT_NAME [, CLASS_NAME [, CLASS_METHOD_NAME] ]</i></p>
<p>This form of <b>state()</b> call is virtually identical to that of the object form.</p>
<p>Set or remove a handler for EVENT_NAME in the current session. If an CLASS_NAME is given, that class will handle the event. An optional CLASS_METHOD_NAME may be provided. If the method name is not given, POE will look for a method matching the EVENT_NAME instead. If the CLASS_NAME is omitted, the handler for EVENT_NAME will be removed.</p>
<p>A session may only have one handler for a given EVENT_NAME. Subsequent attempts to set an EVENT_NAME handler will replace earlier handlers with the same name.</p>

<pre>  $_[KERNEL]-&gt;state( 'some_event', __PACKAGE__ );
  $_[KERNEL]-&gt;state( 'other_event', __PACKAGE__, 'other_method' );
</pre> <h3>Public Reference Counters</h3>
<p>The methods in this section manipulate reference counters on the current session or another session.</p>
<p>Each session has a namespace for user-manipulated reference counters. These namespaces are associated with the target SESSION_ID for the reference counter methods, not the caller. Nothing currently prevents one session from decrementing a reference counter that was incremented by another, but this behavior is not guaranteed to remain. For now, it's up to the users of these methods to choose obscure counter names to avoid conflicts.</p>
<p>Reference counting is a big part of POE's magic. Various objects (mainly event watchers and components) hold references to the sessions that own them. &quot;Session Lifespans&quot; explains the concept in more detail.</p>
<p>The ability to keep a session alive is sometimes useful in an application or library. For example, a component may hold a public reference to another session while it processes a request from that session. In doing so, the component guarantees that the requester is still around when a response is eventually ready. Keeping a reference to the session's object is not enough. POE::Kernel has its own internal reference counting mechanism.</p>
<p><i>refcount_increment SESSION_ID, COUNTER_NAME</i></p>
<p><b>refcount_increment()</b> increases the value of the COUNTER_NAME reference counter for the session identified by a SESSION_ID. To discourage the use of session references, the <b>refcount_increment()</b> target session must be specified by its session ID.</p>
<p>The target session will not stop until the value of any and all of its COUNTER_NAME reference counters are zero. (Actually, it may stop in some cases, such as failing to handle a terminal signal.)</p>
<p>Negative reference counters are legal. They still must be incremented back to zero before a session is eligible for stopping.</p>

<pre>  sub handle_request {
    # Among other things, hold a reference count on the sender.
    $_[KERNEL]-&gt;refcount_increment( $_[SENDER]-&gt;ID, &quot;pending request&quot;);
    $_[HEAP]{requesters}{$request_id} = $_[SENDER]-&gt;ID;
  }
</pre>
<p>For this to work, the session needs a way to remember the $_[SENDER]-&gt;ID for a given request. Customarily the session generates a request ID and uses that to track the request until it is fulfilled.</p>
<p><b>refcount_increment()</b> returns the resulting reference count (which may be zero) on success. On failure, it returns undef and sets $! to be the reason for the error.</p>
<p>ESRCH: The SESSION_ID does not refer to a currently active session.</p>
<p><i>refcount_decrement SESSION_ID, COUNTER_NAME</i></p>
<p><b>refcount_decrement()</b> reduces the value of the COUNTER_NAME reference counter for the session identified by a SESSION_ID. It is the counterpoint for <b>refcount_increment()</b>. Please see <b>refcount_increment()</b> for more context.</p>

<pre>  sub finally_send_response {
    # Among other things, release the reference count for the
    # requester.
    my $requester_id = delete $_[HEAP]{requesters}{$request_id};
    $_[KERNEL]-&gt;refcount_decrement( $requester_id, &quot;pending request&quot;);
  }
</pre>
<p>The requester's $_[SENDER]-&gt;ID is remembered and removed from the heap (lest there be memory leaks). It's used to decrement the reference counter that was incremented at the start of the request.</p>
<p><b>refcount_decrement()</b> returns the resulting reference count (which may be zero) on success. On failure, it returns undef, and $! will be set to the reason for the failure:</p>
<p>ESRCH: The SESSION_ID does not refer to a currently active session.</p>
<p>It is not possible to discover currently active public references. See POE::API::Peek.</p> <h3>Kernel State Accessors</h3>
<p>POE::Kernel provides a few accessors into its massive brain so that library developers may have convenient access to necessary data without relying on their callers to provide it.</p>
<p>These accessors expose ways to break session encapsulation. Please use them sparingly and carefully.</p>
<p><i>get_active_session</i></p>
<p><b>get_active_session()</b> returns a reference to the session that is currently running, or a reference to the program's POE::Kernel instance if no session is running at that moment. The value is equivalent to POE::Session's $_[SESSION].</p>
<p>This method was added for libraries that need $_[SESSION] but don't want to include it as a parameter in their APIs.</p>

<pre>  sub some_housekeeping {
    my( $self ) = @_;
    my $session = $poe_kernel-&gt;get_active_session;
    # do some housekeeping on $session
  }
</pre>
<p><i>get_active_event</i></p>
<p><b>get_active_event()</b> returns the name of the event currently being dispatched. It returns an empty string when called outside event dispatch. The value is equivalent to POE::Session's $_[STATE].</p>

<pre>  sub waypoint {
    my( $message ) = @_;
    my $event = $poe_kernel-&gt;get_active_event;
    print STDERR &quot;$$:$event:$mesage\n&quot;;
  }
</pre>
<p><i>get_event_count</i></p>
<p><b>get_event_count()</b> returns the number of events pending in POE's event queue. It is exposed for POE::Loop class authors. It may be deprecated in the future.</p>
<p><i>get_next_event_time</i></p>
<p><b>get_next_event_time()</b> returns the time the next event is due, in a form compatible with the UNIX <b>time()</b> function. It is exposed for POE::Loop class authors. It may be deprecated in the future.</p>
<p><i>poe_kernel_loop</i></p>
<p><b>poe_kernel_loop()</b> returns the name of the POE::Loop class that is used to detect and dispatch events.</p> <h3>Session Helper Methods</h3>
<p>The methods in this group expose features for POE::Session class authors.</p>
<p><i>session_alloc SESSION_OBJECT [, START_ARGS]</i></p>
<p><b>session_alloc()</b> allocates a session context within POE::Kernel for a newly created SESSION_OBJECT. A list of optional START_ARGS will be passed to the session as part of the &quot;_start&quot; event.</p>
<p>The SESSION_OBJECT is expected to follow a subset of POE::Session's interface.</p>
<p>There is no <b>session_free()</b>. POE::Kernel determines when the session should stop and performs the necessary cleanup after dispatching _stop to the session.</p> <h3>Miscellaneous Methods</h3>
<p>We don't know where to classify the methods in this section.</p>
<p><i>new</i></p>
<p>It is not necessary to call POE::Kernel's <b>new()</b> method. Doing so will return the program's singleton POE::Kernel object, however.</p> <h2>PUBLIC EXPORTED VARIABLES</h2>
<p>POE::Kernel exports two variables for your coding enjoyment: $poe_kernel and $poe_main_window. POE::Kernel is implicitly used by POE itself, so using POE gets you POE::Kernel (and its exports) for free.</p>
<p>In more detail:</p> <h3>$poe_kernel</h3>
<p>$poe_kernel contains a reference to the process' POE::Kernel singleton instance. It's mainly used for accessing POE::Kernel methods from places where $_[KERNEL] is not available. It's most commonly used in helper libraries.</p> <h3>$poe_main_window</h3>
<p>$poe_main_window is used by graphical toolkits that require at least one widget to be created before their event loops are usable. This is currently only Tk.</p>
<p>POE::Loop::Tk creates a main window to satisfy Tk's event loop. The window is given to the application since POE has no other use for it.</p>
<p>$poe_main_window is undefined in toolkits that don't require a widget to dispatch events.</p>
<p>On a related note, POE will shut down if the widget in $poe_main_window is destroyed. This can be changed with POE::Kernel's &quot;signal_ui_destroy&quot; method.</p> <h2>DEBUGGING POE AND PROGRAMS USING IT</h2>
<p>POE includes quite a lot of debugging code, in the form of both fatal assertions and run-time traces. They may be enabled at compile time, but there is no way to toggle them at run-time. This was done to avoid run-time penalties in programs where debugging is not necessary. That is, in most production cases.</p>
<p>Traces are verbose reminders of what's going on within POE. Each is prefixed with a four-character field describing the POE subsystem that generated it.</p>
<p>Assertions (asserts) are quiet but deadly, both in performance (they cause a significant run-time performance hit) and because they cause fatal errors when triggered.</p>
<p>The assertions and traces are useful for developing programs with POE, but they were originally added to debug POE itself.</p>
<p>Each assertion and tracing group is enabled by setting a constant in the POE::Kernel namespace to a true value.</p>

<pre>  BEGIN {
    package POE::Kernel;
    use constant ASSERT_DEFAULT =&gt; 1;
  }
  use POE;
</pre>
<p>Or the old-fashioned (and more concise) &quot;constant subroutine&quot; method. This doesn't need the &quot;BEGIN{}&quot; block since subroutine definitions are done at compile time.</p>

<pre>  sub POE::Kernel::ASSERT_DEFAULT () { 1 }
  use POE;
</pre>
<p>The switches must be defined as constants before POE::Kernel is first loaded. Otherwise Perl's compiler will not see the constants when first compiling POE::Kernel, and the features will not be properly enabled.</p>
<p>Assertions and traces may also be enabled by setting shell environment variables. The environment variables are named after the POE::Kernel constants with a &quot;POE_&quot; prefix.</p>

<pre>  POE_ASSERT_DEFAULT=1 POE_TRACE_DEFAULT=1 ./my_poe_program
</pre>
<p>In alphabetical order:</p> <h3>ASSERT_DATA</h3>
<p>ASSERT_DATA enables run-time data integrity checks within POE::Kernel and the classes that mix into it. POE::Kernel tracks a lot of cross-referenced data, and this group of assertions ensures that it's consistent.</p>
<p>Prefix: &lt;dt&gt;</p>
<p>Environment variable: POE_ASSERT_DATA</p> <h3>ASSERT_DEFAULT</h3>
<p>ASSERT_DEFAULT specifies the default value for assertions that are not explicitly enabled or disabled. This is a quick and reliable way to make sure all assertions are on.</p>
<p>No assertion uses ASSERT_DEFAULT directly, and this assertion flag has no corresponding output prefix.</p>
<p>Turn on all assertions except ASSERT_EVENTS:</p>

<pre>  sub POE::Kernel::ASSERT_DEFAULT () { 1 }
  sub POE::Kernel::ASSERT_EVENTS  () { 0 }
  use POE::Kernel;
</pre>
<p>Prefix: (none)</p>
<p>Environment variable: POE_ASSERT_DEFAULT</p> <h3>ASSERT_EVENTS</h3>
<p>ASSERT_EVENTS mainly checks for attempts to dispatch events to sessions that don't exist. This assertion can assist in the debugging of strange, silent cases where event handlers are not called.</p>
<p>Prefix: &lt;ev&gt;</p>
<p>Environment variable: POE_ASSERT_EVENTS</p> <h3>ASSERT_FILES</h3>
<p>ASSERT_FILES enables some run-time checks in POE's filehandle watchers and the code that manages them.</p>
<p>Prefix: &lt;fh&gt;</p>
<p>Environment variable: POE_ASSERT_FILES</p> <h3>ASSERT_RETVALS</h3>
<p>ASSERT_RETVALS upgrades failure codes from POE::Kernel's methods from advisory return values to fatal errors. Most programmers don't check the values these methods return, so ASSERT_RETVALS is a quick way to validate one's assumption that all is correct.</p>
<p>Prefix: &lt;rv&gt;</p>
<p>Environment variable: POE_ASSERT_RETVALS</p> <h3>ASSERT_USAGE</h3>
<p>ASSERT_USAGE is the counterpoint to ASSERT_RETVALS. It enables run-time checks that the parameters to POE::Kernel's methods are correct. It's a quick (but not foolproof) way to verify a program's use of POE.</p>
<p>Prefix: &lt;us&gt;</p>
<p>Environment variable: POE_ASSERT_USAGE</p> <h3>TRACE_DEFAULT</h3>
<p>TRACE_DEFAULT specifies the default value for traces that are not explicitly enabled or disabled. This is a quick and reliable way to ensure your program generates copious output on the file named in TRACE_FILENAME or STDERR by default.</p>
<p>To enable all traces except a few noisier ones:</p>

<pre>  sub POE::Kernel::TRACE_DEFAULT () { 1 }
  sub POE::Kernel::TRACE_EVENTS  () { 0 }
  use POE::Kernel;
</pre>
<p>Prefix: (none)</p>
<p>Environment variable: POE_TRACE_DEFAULT</p> <h3>TRACE_DESTROY</h3>
<p>TRACE_DESTROY causes every POE::Session object to dump the contents of its $_[HEAP] when Perl destroys it. This trace was added to help developers find memory leaks in their programs.</p>
<p>Prefix: A line that reads &quot;----- Session $self Leak Check -----&quot;.</p>
<p>Environment variable: POE_TRACE_DESTROY</p> <h3>TRACE_EVENTS</h3>
<p>TRACE_EVENTS enables messages pertaining to POE's event queue's activities: when events are enqueued, dispatched or discarded, and more. It's great for determining where events go and when. Understandably this is one of POE's more verbose traces.</p>
<p>Prefix: &lt;ev&gt;</p>
<p>Environment variable: POE_TRACE_EVENTS</p> <h3>TRACE_FILENAME</h3>
<p>TRACE_FILENAME specifies the name of a file where POE's tracing and assertion messages should go. It's useful if you want the messages but have other plans for STDERR, which is where the messages go by default.</p>
<p>POE's tests use this so the trace and assertion code can be instrumented during testing without spewing all over the terminal.</p>
<p>Prefix: (none)</p>
<p>Environment variable: POE_TRACE_FILENAME</p> <h3>TRACE_FILES</h3>
<p>TRACE_FILES enables or disables traces in POE's filehandle watchers and the POE::Loop class that implements the lowest-level filehandle multiplexing. This may be useful when tracking down strange behavior related to filehandles.</p>
<p>Prefix: &lt;fh&gt;</p>
<p>Environment variable: POE_TRACE_FILES</p> <h3>TRACE_REFCNT</h3>
<p>TRACE_REFCNT governs whether POE::Kernel will trace sessions' reference counts. As discussed in &quot;Session Lifespans&quot;, POE does a lot of reference counting, and the current state of a session's reference counts determines whether the session lives or dies. It's common for developers to wonder why a session stops too early or remains active too long. TRACE_REFCNT can help explain why.</p>
<p>Prefix: &lt;rc&gt;</p>
<p>Environment variable: POE_TRACE_REFCNT</p> <h3>TRACE_RETVALS</h3>
<p>TRACE_RETVALS can enable carping whenever a POE::Kernel method is about to fail. It's a non-fatal but noisier form of ASSERT_RETVALS.</p>
<p>Prefix: &lt;rv&gt;</p>
<p>Environment variable: POE_TRACE_RETVALS</p> <h3>TRACE_SESSIONS</h3>
<p>TRACE_SESSIONS enables trace messages that pertain to session management. Notice will be given when sessions are created or destroyed, and when the parent or child status of a session changes.</p>
<p>Prefix: &lt;ss&gt;</p>
<p>Environment variable: POE_TRACE_SESSIONS</p> <h3>TRACE_SIGNALS</h3>
<p>TRACE_SIGNALS turns on (or off) traces in POE's signal handling subsystem. Signal dispatch is one of POE's more complex parts, and the trace messages may help application developers understand signal propagation and timing.</p>
<p>Prefix: &lt;sg&gt;</p>
<p>Environment variable: POE_TRACE_SIGNALS</p> <h3>USE_SIGCHLD</h3>
<p>Whether to use $SIG{CHLD} or to poll at an interval.</p>
<p>This flag is enabled by default on Perl &gt;= 5.8.1 as it has support for &quot;safe signals&quot;. Please see perlipc for the gory details.</p>
<p>You might want to disable this if you are running a version of Perl that is known to have bad signal handling, or if anything hijacks $SIG{CHLD}. One module that is known to do this is Apache.</p>
<p>Enabling this flag will cause child reaping to happen almost immediately, as opposed to once per &quot;CHILD_POLLING_INTERVAL&quot;.</p> <h3>CHILD_POLLING_INTERVAL</h3>
<p>The interval at which &quot;wait&quot; is called to determine if child processes need to be reaped and the &quot;CHLD&quot; signal emulated.</p>
<p>Defaults to 1 second.</p> <h3>USE_SIGNAL_PIPE</h3>
<p>The only safe way to handle signals is to implement a shared-nothing model. POE builds a <i>signal pipe</i> that communicates between the signal handlers and the POE kernel loop in a safe and atomic manner. The signal pipe is implemented with POE::Pipe::OneWay, using a &quot;pipe&quot; conduit on Unix. Unfortunately, the signal pipe is not compatible with Windows and is not used on that platform.</p>
<p>If you wish to revert to the previous unsafe signal behaviour, you must set &quot;USE_SIGNAL_PIPE&quot; to 0, or the environment variable &quot;POE_USE_SIGNAL_PIPE&quot;.</p> <h3>CATCH_EXCEPTIONS</h3>
<p>Whether or not POE should run event handler code in an eval { } and deliver the &quot;DIE&quot; signal on errors.</p>
<p>See &quot;Exception Handling&quot;.</p> <h2>ENVIRONMENT VARIABLES FOR TESTING</h2>
<p>POE's tests are lovely, dark and deep. These environment variables allow testers to take roads less traveled.</p> <h3>POE_DANTIC</h3>
<p>Windows and Perls built for it tend to be poor at doing UNIXy things, although they do try. POE being very UNIXy itself must skip a lot of Windows tests. The POE_DANTIC environment variable will, when true, enable all these tests. It's intended to be used from time to time to see whether Windows has improved in some area.</p> <h2>SEE ALSO</h2>
<p>The SEE ALSO section in POE contains a table of contents covering the entire POE distribution.</p> <h2>BUGS</h2>
<ul> <li>There is no mechanism in place to prevent external reference count names from clashing.</li> <li>There is no mechanism to catch exceptions generated in another session.</li>
</ul> <h2>AUTHORS &amp; COPYRIGHTS</h2>
<p>Please see POE for more information about authors and contributors.</p>
