---
title: "Wx::Thread(3)"
name: "wx-thread"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wx-thread/"
description: "Thread – using wxPerl with threads"
---

<p>Thread – using wxPerl with threads</p> <h2>SYNOPSIS</h2>
<pre><code>  # the order of these use()s is important
  use threads;
  use threads::shared;
  use Wx;
  my $DONE_EVENT : shared = Wx::NewEventType;
  my $worker = threads-&gt;create( \&amp;work );
  # create frames, etc
  my $frame = Wx::Frame-&gt;new( ... );
  EVT_COMMAND( $frame, -1, $DONE_EVENT, \&amp;done );
  $app-&gt;MainLoop;
  sub done {
      my( $frame, $event ) = @_;
      print $event-&gt;GetData;
  }
  sub work {
      # ... do stuff, create a shared $result value
      my $threvent = new Wx::PlThreadEvent( -1, $DONE_EVENT, $result );
      Wx::PostEvent( $frame, $threvent );
  }
  # event handler
  sub OnCreateThread {
      # @_ = () is necessary to avoid "Scalars leaked"
      my( $self, $event ) = @_; @_ = ();
      threads-&gt;create( ... );
  }</code></pre><h2>DESCRIPTION</h2>
<p>Threaded GUI application are somewhat different from non-GUI threaded applications in that the main thread (which runs the GUI) must never block. Also, in wxWidgets, no thread other than the main thread can manipulate GUI objects. This leads to a hybrid model where worker threads must send events to the main thread in order to change the GUI state or signal their termination.</p> <h3>Order of module loading</h3>
<p>It's necessary for &quot;use Wx&quot; to happen after &lt;use threads::shared&gt;.</p> <h3>Sending events from worker threads</h3>
<p>&quot;Wx::PlThreadEvent&quot; can be used to communicate between worker and GUI threads. The event can carry a <i>shared</i> value between threads.</p>

<pre>  my $DONE_EVENT : shared = Wx::NewEventType;
  sub work {
      # ... do some stuff
      my $progress = new Wx::PlThreadEvent( -1, $DONE_EVENT, $progress );
      Wx::PostEvent( $frame, $progress );
      # ... do stuff, create a shared $result value
      my $end = new Wx::PlThreadEvent( -1, $DONE_EVENT, $result );
      Wx::PostEvent( $frame, $end );
  }
</pre>
<p>The target of the event can be any &quot;Wx::EvtHandler&quot;</p> <h3>Receiving events from worker threads</h3>
<p>&quot;Wx::PlThreadEvent&quot; is a command event and can be handled as such. The &quot;-&gt;GetData&quot; method can be used to retrieve the <i>shared</i> data contained inside the event.</p>

<pre>  my $DONE_EVENT : shared = Wx::NewEventType;
  EVT_COMMAND( $frame, -1, $DONE_EVENT, \&amp;done );
  sub done {
      my( $frame, $event ) = @_;
      print $event-&gt;GetData;
  }
</pre> <h3>Creating new threads</h3>
<p>Creating new threads from event handlers works without problems except from a little snag. In order not to trigger a bug in the Perl interpreter, all event handler that directly or indirectly cause a thread creation must clean @_ before starting the thread.</p>
<p>For example:</p>

<pre>  sub OnCreateThread {
      my( $self, $event ) = @_; @_ = ();
      threads-&gt;create( ... );
  }
</pre>
<p>failure to do that will cause &quot;scalars leaked&quot; warnings from the Perl interpreter.</p>
