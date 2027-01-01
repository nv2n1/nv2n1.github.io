---
title: "POE::Loop(3)"
name: "poe-loop"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-loop/"
description: "POE::Loop – documentation for POE's event loop bridge interface"
---

<p>POE::Loop – documentation for POE's event loop bridge interface</p> <h2>SYNOPSIS</h2>
<pre><code>  $kernel-&gt;loop_initialize();
  $kernel-&gt;loop_finalize();
  $kernel-&gt;loop_do_timeslice();
  $kernel-&gt;loop_run();
  $kernel-&gt;loop_halt();
  $kernel-&gt;loop_watch_signal($signal_name);
  $kernel-&gt;loop_ignore_signal($signal_name);
  $kernel-&gt;loop_attach_uidestroy($gui_window);
  $kernel-&gt;loop_resume_time_watcher($next_time);
  $kernel-&gt;loop_reset_time_watcher($next_time);
  $kernel-&gt;loop_pause_time_watcher();
  $kernel-&gt;loop_watch_filehandle($handle, $mode);
  $kernel-&gt;loop_ignore_filehandle($handle, $mode);
  $kernel-&gt;loop_pause_filehandle($handle, $mode);
  $kernel-&gt;loop_resume_filehandle($handle, $mode);</code></pre><h2>DESCRIPTION</h2>
<p>POE::Loop is a virtual base class that defines a standard event loop interface. POE::Loop subclasses mix into POE::Kernel and implement the features needed to manage underlying event loops in a consistent fashion. This documentation covers the interface, which is shared by all subclasses.</p>
<p>As POE::Kernel loads, it searches through %INC for event loop modules. POE::Kernel loads the most appropriate POE::Loop subclass for the event loop it finds. The subclass slots its methods into POE::Kernel, completing the class at load time. POE and POE::Kernel provide ways to state the desired event loop in case the auto-detection makes a mistake or the developer prefers to be explicit. See &quot;Using POE with Other Event Loops&quot; in POE::Kernel for instructions on how to actually use POE with other event loops, event loop naming conventions, and other details.</p>
<p>POE::Loop subclasses exist for many of the event loops Perl supports: <b>select()</b>, IO::Poll, WxWindows, EV, Glib, Event, and so on. See CPAN for a full list.</p> <h2>GENERAL NOTES</h2>
<p>As previously noted, POE::Loop subclasses provide additional methods to POE::Kernel and are not proper objects in themselves.</p>
<p>Each POE::Loop subclass first defines its own namespace and version within it. This way CPAN and other things can track its version. They then switch to the POE::Kernel package to define their additional methods.</p>
<p>POE::Loop is designed as a mix-in class because Perl imposed a performance penalty for method inheritance at the time the class was designed. This could be changed in the future, but it will require cascaded changes in several other classes.</p>
<p>Here is a skeleton of a POE::Loop subclass:</p>

<pre>  use strict;
  # YourToolkit bridge for POE::Kernel;
  package POE::Loop::YourToolkit;
  use vars qw($VERSION);
  $VERSION = '1.000'; # NOTE - Should be #.### (three decimal places)
  package POE::Kernel;
  # Define private lexical data here.
  # Implement the POE::Loop interface here.
  1;
  __END__
  =head1 NAME
  ... documentation goes here ...
  =cut
</pre> <h2>PUBLIC INTERFACE</h2>
<p>POE::Loop's public interface is divided into four parts: administrative methods, signal handler methods, time management methods, and filehandle watcher methods. Each group and its members will be described in detail shortly.</p>
<p>POE::Loop subclasses use lexical variables to keep track of things. Exact implementation is left up to the subclass' author. POE::Loop::Select keeps its bit vectors for <b>select()</b> calls in class-scoped (static) lexical variables. POE::Loop::Gtk tracks a single time watcher and multiple file watchers there.</p>
<p>Bridges often employ private methods as callbacks from their event loops. The Event, Gtk, and Tk bridges do this. Private callback names should begin with &quot;_loop_&quot; to avoid colliding with other methods.</p>
<p>Developers should look at existing bridges to get a feel for things. The &quot;-m&quot; flag for perldoc will show a module in its entirety.</p>

<pre>  perldoc -m POE::Loop::Select
  perldoc -m POE::Loop::Gtk
  ...
</pre> <h3>Administrative Methods</h3>
<p>These methods initialize and finalize an event loop, run the loop to process events, and halt it.</p>
<p><i>loop_initialize</i></p>
<p>Initialize the event loop. Graphical toolkits especially need some sort of <b>init()</b> call or sequence to set up. For example, Tk requires a widget to be created before any events will be processed, and the program's user interface will be considered destroyed if that widget is closed.</p>

<pre>  sub loop_initialize {
    my $self = shift;
    $poe_main_window = Tk::MainWindow-&gt;new();
    die &quot;could not create a main Tk window&quot; unless defined $poe_main_window;
    $self-&gt;signal_ui_destroy($poe_main_window);
  }
</pre>
<p>POE::Loop::Select initializes its <b>select()</b> bit vectors.</p>

<pre>  sub loop_initialize {
    @loop_vectors = ( '', '', '' );
    vec($loop_vectors[MODE_RD], 0, 1) = 0;
    vec($loop_vectors[MODE_WR], 0, 1) = 0;
    vec($loop_vectors[MODE_EX], 0, 1) = 0;
  }
</pre>
<p><i>loop_finalize</i></p>
<p>Finalize the event loop. Most event loops do not require anything here since they have already stopped by the time <b>loop_finalize()</b> is called. However, this is a good place to check that a bridge has not leaked memory or data. This example comes from POE::Loop::Event.</p>

<pre>  sub loop_finalize {
    my $self = shift;
    foreach my $fd (0..$#fileno_watcher) {
      next unless defined $fileno_watcher[$fd];
      foreach my $mode (MODE_RD, MODE_WR, MODE_EX) {
        POE::Kernel::_warn(
          &quot;Mode $mode watcher for fileno $fd is defined during loop finalize&quot;
        ) if defined $fileno_watcher[$fd]-&gt;[$mode];
      }
    }
    $self-&gt;loop_ignore_all_signals();
  }
</pre>
<p><i>loop_do_timeslice</i></p>
<p>Wait for time to pass or new events to occur, and dispatch any events that become due. If the underlying event loop does this through callbacks, then <b>loop_do_timeslice()</b> will either provide minimal glue or do nothing.</p>
<p>For example, <b>loop_do_timeslice()</b> for POE::Loop::Select sets up and calls <b>select()</b>. If any files or other resources become active, it enqueues events for them. Finally, it triggers dispatch for any events are due.</p>
<p>On the other hand, the Gtk event loop handles all this, so <b>loop_do_timeslice()</b> is empty for the Gtk bridge.</p>
<p>A sample <b>loop_do_timeslice()</b> implementation is not presented here because it would either be quite large or empty. See each POE::Loop::IO_Poll or Select for large ones. Event and Gtk are empty.</p>
<p>The bridges for Poll and Select for large ones. The ones for Event and Gtk are empty, and Tk's (in POE::Loop::TkCommon) is rather small.</p>
<p><i>loop_run</i></p>
<p>Run an event loop until POE has no more sessions to handle events. This method tends to be quite small, and it is often implemented in terms of <b>loop_do_timeslice()</b>. For example, POE::Loop::IO_Poll implements it:</p>

<pre>  sub loop_run {
    my $self = shift;
    while ($self-&gt;_data_ses_count()) {
      $self-&gt;loop_do_timeslice();
    }
  }
</pre>
<p>This method is even more trivial when an event loop handles it. This is from the Gtk bridge:</p>

<pre>  sub loop_run {
    unless (defined $_watcher_timer) {
      $_watcher_timer = Gtk-&gt;idle_add(\&amp;_loop_resume_timer);
    }
    Gtk-&gt;main;
  }
</pre>
<p><i>loop_halt</i></p>
<p><b>loop_halt()</b> does what it says: It halts POE's underlying event loop. It tends to be either trivial for external event loops or empty for ones that are implemented in the bridge itself (IO_Poll, Select).</p>
<p>For example, the <b>loop_run()</b> method in the Poll bridge exits when sessions have run out, so its <b>loop_halt()</b> method is empty:</p>

<pre>  sub loop_halt {
    # does nothing
  }
</pre>
<p>Gtk, however, needs to be stopped because it does not know when POE is done.</p>

<pre>  sub loop_halt {
    Gtk-&gt;main_quit();
  }
</pre> <h3>Signal Management Methods</h3>
<p>These methods enable and disable signal watchers. They are used by POE::Resource::Signals to manage an event loop's signal watchers.</p>
<p>Most event loops use Perl's %SIG to watch for signals. This is so common that POE::Loop::PerlSignals implements the interface on behalf of other subclasses.</p>
<p><i>loop_watch_signal SIGNAL_NAME</i></p>
<p>Watch for a given SIGNAL_NAME. SIGNAL_NAME is the version found in %SIG, which tends to be the operating signal's name with the leading &quot;SIG&quot; removed.</p>
<p>POE::Loop::PerlSignals' implementation adds callbacks to %SIG except for CHLD/CLD, which begins a <b>waitpid()</b> polling loop instead.</p>
<p>As of this writing, all of the POE::Loop subclasses register their signal handlers through POE::Loop::PerlSignals.</p>
<p>There are three types of signal handlers:</p>
<p>CHLD/CLD handlers, when managed by the bridges themselves, poll for exited children. POE::Kernel does most of this, but <b>loop_watch_signal()</b> still needs to start the process.</p>
<p>PIPE handlers. The PIPE signal event must be sent to the session that is active when the signal occurred.</p>
<p>Everything else. Signal events for everything else are sent to POE::Kernel, where they are distributed to every session.</p>
<p>The <b>loop_watch_signal()</b> methods tends to be very long, so an example is not presented here. The Event and Select bridges have good examples, though.</p>
<p><i>loop_ignore_signal SIGNAL_NAME</i></p>
<p>Stop watching SIGNAL_NAME. POE::Loop::PerlSignals does this by resetting the %SIG for the SIGNAL_NAME to a sane value.</p>
<p>$SIG{CHLD} is left alone so as to avoid interfering with <b>system()</b> and other things.</p>
<p>SIGPIPE is generally harmless since POE generates events for this condition. Therefore $SIG{PIPE} is set to &quot;IGNORE&quot; when it's not being handled.</p>
<p>All other signal handlers default to &quot;DEFAULT&quot; when not in use.</p>
<p><i>loop_attach_uidestroy WIDGET</i></p>
<p>POE, when used with a graphical toolkit, should shut down when the user interface is closed. <b>loop_attach_uidestroy()</b> is used to shut down POE when a particular WIDGET is destroyed.</p>
<p>The shutdown is done by firing a UIDESTROY signal when the WIDGET's closure or destruction callback is invoked. UIDESTROY guarantees the program will shut down by virtue of being terminal and non-maskable.</p>
<p><b>loop_attach_uidestroy()</b> is only meaningful in POE::Loop subclasses that tie into user interfaces. All other subclasses leave the method empty.</p>
<p>Here's Gtk's:</p>

<pre>  sub loop_attach_uidestroy {
    my ($self, $window) = @_;
    $window-&gt;signal_connect(
      delete_event =&gt; sub {
        if ($self-&gt;_data_ses_count()) {
          $self-&gt;_dispatch_event(
            $self, $self,
            EN_SIGNAL, ET_SIGNAL, [ 'UIDESTROY' ],
            __FILE__, __LINE__, undef, monotime(), -__LINE__
          );
        }
        return 0;
      }
    );
  }
</pre> <h3>Alarm and Time Management Methods</h3>
<p>These methods enable and disable a time watcher or alarm in the underlying event loop. POE only requires one, which is reused or re-created as necessary.</p>
<p>Most event loops trigger callbacks when time has passed. It is the bridge's responsibility to register and unregister a callback as needed. When invoked, the callback should dispatch events that have become due and possibly set up a new callback for the next event to be dispatched.</p>
<p>The time management methods may accept NEXT_EVENT_TIME. This is the time the next event will become due, in UNIX epoch time. NEXT_EVENT_TIME is a real number and may have sub-second accuracy. It is the bridge's responsibility to convert this value into something the underlying event loop requires.</p>
<p><i>loop_resume_time_watcher NEXT_EVENT_TIME</i></p>
<p>Resume an already active time watcher. It is used with <b>loop_pause_time_watcher()</b> to provide less expensive timer toggling for frequent use cases. As mentioned above, NEXT_EVENT_TIME is in UNIX epoch time and may have sub-second accuracy.</p>
<p><b>loop_resume_time_watcher()</b> is used by bridges that set them watchers in the underlying event loop. For example, POE::Loop::Gtk implements it this way:</p>

<pre>  sub loop_resume_time_watcher {
    my ($self, $next_time) = @_;
    $next_time -= time();
    $next_time *= 1000;
    $next_time = 0 if $next_time &lt; 0;
    $_watcher_timer = Gtk-&gt;timeout_add(
      $next_time, \&amp;_loop_event_callback
    );
  }
</pre>
<p>This method is usually empty in bridges that implement their own event loops.</p>
<p><i>loop_reset_time_watcher NEXT_EVENT_TIME</i></p>
<p>Reset a time watcher, often by stopping or destroying an existing one and creating a new one in its place. It is often a wrapper for <b>loop_resume_time_watcher()</b> that first destroys an existing watcher. For example, POE::Loop::Gkt's implementation:</p>

<pre>  sub loop_reset_time_watcher {
    my ($self, $next_time) = @_;
    Gtk-&gt;timeout_remove($_watcher_timer);
    undef $_watcher_timer;
    $self-&gt;loop_resume_time_watcher($next_time);
  }
</pre>
<p><i>loop_pause_time_watcher</i></p>
<p>Pause a time watcher without destroying it, if the underlying event loop supports such a thing. POE::Loop::Event does support it:</p>

<pre>  sub loop_pause_time_watcher {
    $_watcher_timer or return;
    $_watcher_timer-&gt;stop();
  }
</pre> <h3>File Activity Management Methods</h3>
<p>These methods enable and disable file activity watchers. There are four methods: <b>loop_watch_filehandle()</b>, <b>loop_ignore_filehandle()</b>, <b>loop_pause_filehandle()</b>, and <b>loop_resume_filehandle()</b>. The &quot;pause&quot; and &quot;resume&quot; methods are lightweight versions of &quot;ignore&quot; and &quot;watch&quot;, respectively.</p>
<p>All the methods take the same two parameters: a file HANDLE and a file access MODE. Modes may be MODE_RD, MODE_WR, or MODE_EX. These constants are defined by POE::Kernel and correspond to the semantics of POE::Kernel's <b>select_read()</b>, <b>select_write()</b>, and <b>select_expedite()</b> methods.</p>
<p>POE calls MODE_EX &quot;expedited&quot; because it often signals that a file is ready for out-of-band information. Not all event loops handle MODE_EX. For example, Tk:</p>

<pre>  sub loop_watch_filehandle {
    my ($self, $handle, $mode) = @_;
    my $fileno = fileno($handle);
    my $tk_mode;
    if ($mode == MODE_RD) {
      $tk_mode = 'readable';
    }
    elsif ($mode == MODE_WR) {
      $tk_mode = 'writable';
    }
    else {
      # The Tk documentation implies by omission that expedited
      # filehandles aren't, uh, handled.  This is part 1 of 2.
      confess &quot;Tk does not support expedited filehandles&quot;;
    }
    # ... rest omitted ....
  }
</pre>
<p><i>loop_watch_filehandle FILE_HANDLE, IO_MODE</i></p>
<p>Watch a FILE_HANDLE for activity in a given IO_MODE. Depending on the underlying event loop, a watcher or callback will be registered for the FILE_HANDLE. Activity in the specified IO_MODE (read, write, or out of band) will trigger emission of the proper event in application space.</p>
<p>POE::Loop::Select sets the <b>fileno()</b>'s bit in the proper <b>select()</b> bit vector. It also keeps track of which file descriptors are active.</p>

<pre>  sub loop_watch_filehandle {
    my ($self, $handle, $mode) = @_;
    my $fileno = fileno($handle);
    vec($loop_vectors[$mode], $fileno, 1) = 1;
    $loop_filenos{$fileno} |= (1&lt;&lt;$mode);
  }
</pre>
<p><i>loop_ignore_filehandle FILE_HANDLE, IO_MODE</i></p>
<p>Stop watching the FILE_HANDLE in a given IO_MODE. Stops (and possibly destroys) an event watcher corresponding to the FILE_HANDLE and IO_MODE.</p>
<p>POE::Loop::IO_Poll's <b>loop_ignore_filehandle()</b> manages descriptor/mode bits for its <b>_poll()</b> method here. It also performs some cleanup if a descriptor is no longer being watched after this ignore call.</p>

<pre>  sub loop_ignore_filehandle {
    my ($self, $handle, $mode) = @_;
    my $fileno = fileno($handle);
    my $type = mode_to_poll($mode);
    my $current = $poll_fd_masks{$fileno} || 0;
    my $new = $current &amp; ~$type;
    if (TRACE_FILES) {
      POE::Kernel::_warn(
        sprintf(
          &quot;&lt;fh&gt; Ignore $fileno: &quot; .
          &quot;: Current mask: 0x%02X - removing 0x%02X = 0x%02X\n&quot;,
          $current, $type, $new
        )
      );
    }
    if ($new) {
      $poll_fd_masks{$fileno} = $new;
    }
    else {
      delete $poll_fd_masks{$fileno};
    }
  }
</pre>
<p><i>loop_pause_filehandle FILE_HANDLE, IO_MODE</i></p>
<p>This is a lightweight form of <b>loop_ignore_filehandle()</b>. It is used along with <b>loop_resume_filehandle()</b> to temporarily toggle a watcher's state for a FILE_HANDLE in a particular IO_MODE.</p>
<p>Some event loops, such as Event.pm, support their file watchers being disabled and re-enabled without the need to destroy and re-create the watcher objects.</p>

<pre>  sub loop_pause_filehandle {
    my ($self, $handle, $mode) = @_;
    my $fileno = fileno($handle);
    $fileno_watcher[$fileno]-&gt;[$mode]-&gt;stop();
  }
</pre>
<p>By comparison, Event's <b>loop_ignore_filehandle()</b> method cancels and destroys the watcher object.</p>

<pre>  sub loop_ignore_filehandle {
    my ($self, $handle, $mode) = @_;
    my $fileno = fileno($handle);
    if (defined $fileno_watcher[$fileno]-&gt;[$mode]) {
      $fileno_watcher[$fileno]-&gt;[$mode]-&gt;cancel();
      undef $fileno_watcher[$fileno]-&gt;[$mode];
    }
  }
</pre>
<p>Ignoring and re-creating watchers is relatively expensive, so POE::Kernel's <b>select_pause_read()</b> and <b>select_resume_read()</b> methods (and the corresponding ones for write and expedite) use the faster versions.</p>
<p><i>loop_resume_filehandle FILE_HANDLE, IO_MODE</i></p>
<p>This is a lightweight form of <b>loop_watch_filehandle()</b>. It is used along with <b>loop_pause_filehandle()</b> to temporarily toggle a watcher's state for a FILE_HANDLE in a particular IO_MODE.</p> <h2>HOW POE FINDS EVENT LOOP BRIDGES</h2>
<p>This is a rehash of &quot;Using POE with Other Event Loops&quot; in POE::Kernel.</p>
<p>Firstly, if a POE::Loop subclass is manually loaded before POE::Kernel, then that will be used. End of story.</p>
<p>If one isn't, POE::Kernel searches for an external event loop module in %INC. For each module in %INC, corresponding POE::XS::Loop and POE::Loop subclasses are tried.</p>
<p>For example, if IO::Poll is loaded, POE::Kernel tries</p>

<pre>  use POE::XS::Loop::IO_Poll;
  use POE::Loop::IO_Poll;
</pre>
<p>This is relatively expensive, but it ensures that POE::Kernel can find new POE::Loop subclasses without defining them in a central registry.</p>
<p>POE::Loop::Select is the fallback event loop. It's loaded if no other event loop can be found in %INC.</p>
<p>It can't be repeated often enough that event loops must be loaded before POE::Kernel. Otherwise they will not be present in %INC, and POE::Kernel will not detect them.</p> <h2>SEE ALSO</h2>
<p>POE, POE::Loop::Event, POE::Loop::Gtk, POE::Loop::IO_Poll, POE::Loop::Select, POE::Loop::Tk.</p>
<p>POE::Test::Loops is POE's event loop tests released as a separate, reusable distribution. POE::Loop authors are encouraged to use the tests for their own distributions.</p> <h2>BUGS</h2>
<p>None known.</p> <h2>AUTHORS &amp; LICENSING</h2>
<p>Please see POE for more information about authors, contributors, and POE's licensing.</p>
