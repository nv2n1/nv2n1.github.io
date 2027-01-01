---
title: "POE::Wheel::FollowTail(3)"
name: "poe-wheel-followtail"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-wheel-followtail/"
description: "POE::Wheel::FollowTail – follow the tail of an ever-growing file"
---

<p>POE::Wheel::FollowTail – follow the tail of an ever-growing file</p> <h2>SYNOPSIS</h2>
<pre><code>  #!perl
  use POE qw(Wheel::FollowTail);
  POE::Session-&gt;create(
    inline_states =&gt; {
      _start =&gt; sub {
        $_[HEAP]{tailor} = POE::Wheel::FollowTail-&gt;new(
          Filename =&gt; "/var/log/system.log",
          InputEvent =&gt; "got_log_line",
          ResetEvent =&gt; "got_log_rollover",
        );
      },
      got_log_line =&gt; sub {
        print "Log: $_[ARG0]\n";
      },
      got_log_rollover =&gt; sub {
        print "Log rolled over.\n";
      },
    }
  );
  POE::Kernel-&gt;run();
  exit;</code></pre><h2>DESCRIPTION</h2>
<p>POE::Wheel::FollowTail objects watch for new data at the end of a file and generate new events when things happen to the file. Its &quot;Filter&quot; parameter defines how to parse data from the file. Each new item is sent to the creator's session as an &quot;InputEvent&quot; event. Log rotation will trigger a &quot;ResetEvent&quot;.</p>
<p>POE::Wheel::FollowTail only reads from a file, so it doesn't implement a <b>put()</b> method.</p> <h2>PUBLIC METHODS</h2> <h3>new</h3>
<p><b>new()</b> returns a new POE::Wheel::FollowTail object. As long as this object exists, it will generate events when the corresponding file's status changes.</p>
<p><b>new()</b> accepts a small set of named parameters:</p>
<p><i>Driver</i></p>
<p>The optional &quot;Driver&quot; parameter specifies which driver to use when reading from the tailed file. If omitted, POE::Wheel::FollowTail will use POE::Driver::SysRW. This is almost always the right thing to do.</p>
<p><i>Filter</i></p>
<p>&quot;Filter&quot; is an optional constructor parameter that specifies how to parse data from the followed file. By default, POE::Wheel::FollowTail will use POE::Filter::Line to parse files as plain, newline-separated text.</p>

<pre>  $_[HEAP]{tailor} = POE::Wheel::FollowTail-&gt;new(
    Filename =&gt; &quot;/var/log/snort/alert&quot;,
    Filter =&gt; POE::Filter::Snort-&gt;new(),
    InputEvent =&gt; &quot;got_snort_alert&quot;,
  );
</pre>
<p><i>PollInterval</i></p>
<p>POE::Wheel::FollowTail needs to periodically check for new data on the followed file. &quot;PollInterval&quot; specifies the number of seconds to wait between checks. Applications that need to poll once per second may omit &quot;PollInterval&quot;, as it defaults to 1.</p>
<p>Longer poll intervals may be used to reduce the polling overhead for infrequently updated files.</p>

<pre>  $_[HEAP]{tailor} = POE::Wheel::FollowTail-&gt;new(
    ...,
    PollInterval =&gt; 10,
  );
</pre>
<p><i>Seek</i></p>
<p>If specified, &quot;Seek&quot; instructs POE::Wheel::FollowTail to seek to a specific spot in the tailed file before beginning to read from it. A positive &quot;Seek&quot; value is interpreted as the number of octets to seek from the start of the file. Negative &quot;Seek&quot; will, like negative array indices, seek backwards from the end of the file. Zero &quot;Seek&quot; starts reading from the beginning of the file.</p>
<p>Be careful when using &quot;Seek&quot;, as it's quite easy to seek into the middle of a record. When in doubt, and when beginning at the end of the file, omit &quot;Seek&quot; entirely. POE::Wheel::FollowTail will seek 4 kilobytes back from the end of the file, then parse and discard all records unto EOF. As long as the file's records are smaller than 4 kilobytes, this will guarantee that the first record returned will be complete.</p>
<p>&quot;Seek&quot; may also be used with the wheel's <b>tell()</b> method to restore the file position after a program restart. Save the <b>tell()</b> value prior to exiting, and load and &quot;Seek&quot; back to it on subsequent start-up.</p>
<p><i>SeekBack</i></p>
<p>&quot;SeekBack&quot; behaves like the inverse of &quot;Seek&quot;. A positive value acts like a negative &quot;Seek&quot;. A negative value acts like a positive &quot;Seek&quot;. A zero &quot;SeekBack&quot; instructs POE::Wheel::FollowTail to begin at the very end of the file.</p>
<p>&quot;Seek&quot; and &quot;SeekBack&quot; are mutually exclusive.</p>
<p>See &quot;Seek&quot; for caveats, techniques, and an explanation of the magic that happens when neither &quot;Seek&quot; nor &quot;SeekBack&quot; is specified.</p>
<p><i>Handle</i></p>
<p>POE::Wheel::FollowTail may follow a previously opened file &quot;Handle&quot;. Unfortunately it cannot follow log resets this way, as it won't be able to reopen the file once it has been reset. Applications that must follow resets should use &quot;Filename&quot; instead.</p>
<p>&quot;Handle&quot; is still useful for files that will never be reset, or for devices that require setup outside of POE::Wheel::FollowTail's purview.</p>
<p>&quot;Handle&quot; and &quot;Filename&quot; are mutually exclusive. One of them is required, however.</p>
<p><i>Filename</i></p>
<p>Specify the &quot;Filename&quot; to watch. POE::Wheel::FollowTail will wait for the file to appear if it doesn't exist. The wheel will also reopen the file if it disappears, such as when it has been reset or rolled over. In the case of a reset, POE::Wheel::FollowTail will also emit a &quot;ResetEvent&quot;, if one has been requested.</p>
<p>&quot;Handle&quot; and &quot;Filename&quot; are mutually exclusive. One of them is required, however.</p>
<p>See the &quot;SYNOPSIS&quot; for an example.</p>
<p><i>IdleEvent</i></p>
<p>&quot;IdleEvent&quot; is an optional event. If specified, it will fire whenever POE::Wheel::FollowTail checks for activity but sees nothing. It was added in POE 1.362 as a way to advance certain test programs without needing to wait conservatively large amounts of time.</p>
<p>&quot;IdleEvent&quot; is described in &quot;PUBLIC EVENTS&quot;.</p>
<p><i>InputEvent</i></p>
<p>The &quot;InputEvent&quot; parameter is required, and it specifies the event to emit when new data arrives in the watched file. &quot;InputEvent&quot; is described in detail in &quot;PUBLIC EVENTS&quot;.</p>
<p><i>ResetEvent</i></p>
<p>&quot;ResetEvent&quot; is an optional. It specifies the name of the event that indicates file rollover or reset. Please see &quot;PUBLIC EVENTS&quot; for more details.</p>
<p><i>ErrorEvent</i></p>
<p>POE::Wheel::FollowTail may emit optional &quot;ErrorEvent&quot;s whenever it runs into trouble. The data that comes with this event is explained in &quot;PUBLIC EVENTS&quot;.</p> <h3>event</h3>
<p><b>event()</b> allows a session to change the events emitted by a wheel without destroying and re-creating the object. It accepts one or more of the events listed in &quot;PUBLIC EVENTS&quot;. Undefined event names disable those events.</p>
<p>Stop handling log resets:</p>

<pre>  sub some_event_handler {
    $_[HEAP]{tailor}-&gt;event( ResetEvent =&gt; undef );
  }
</pre>
<p>The events are described in more detail in &quot;PUBLIC EVENTS&quot;.</p> <h3>ID</h3>
<p>The <b>ID()</b> method returns the wheel's unique ID. It's useful for storing the wheel in a hash. All POE::Wheel events should be accompanied by a wheel ID, which allows the wheel to be referenced in their event handlers.</p>

<pre>  sub setup_tailor {
    my $wheel = POE::Wheel::FollowTail-&gt;new(... incomplete ...);
    $_[HEAP]{tailors}{$wheel-&gt;ID} = $wheel;
  }
</pre>
<p>See the example in &quot;ErrorEvent&quot; for a handler that will find this wheel again.</p> <h3>tell</h3>
<p><b>tell()</b> returns the current position for the file being watched by POE::Wheel::FollowTail. It may be useful for saving the position program termination. <b>new()</b>'s &quot;Seek&quot; parameter may be used to resume watching the file where <b>tell()</b> left off.</p>

<pre>  sub handle_shutdown {
    # Not robust.  Do better in production.
    open my $save, &quot;&gt;&quot;, &quot;position.save&quot; or die $!;
    print $save $_[HEAP]{tailor}-&gt;tell(), &quot;\n&quot;;
    close $save;
  }
  sub handle_startup {
    open my $save, &quot;&lt;&quot;, &quot;position.save&quot; or die $!;
    chomp(my $seek = &lt;$save&gt;);
    $_[HEAP]{tailor} = POE::Wheel::FollowTail-&gt;new(
      ...,
      Seek =&gt; $seek,
    );
  }
</pre> <h2>PUBLIC EVENTS</h2>
<p>POE::Wheel::FollowTail emits a small number of events.</p> <h3>IdleEvent</h3>
<p>&quot;IdleEvent&quot; specifies the name of an event to be fired when POE::Wheel::FollowTail doesn't detect activity on the watched file.</p>
<p>$_[ARG0] contains the ID of the POE::Wheel::FollowTail object that fired the event.</p> <h3>InputEvent</h3>
<p>&quot;InputEvent&quot; sets the name of the event to emit when new data arrives into the tailed file. The event will be accompanied by two parameters:</p>
<p>$_[ARG0] contains the data that was read from the file, after being parsed by the current &quot;Filter&quot;.</p>
<p>$_[ARG1] contains the wheel's ID, which may be used as a key into a data structure tracking multiple wheels. No assumption should be made about the nature or format of this ID, as it may change at any time. Therefore, track your wheels in a hash.</p>
<p>See the &quot;SYNOPSIS&quot; for an example.</p> <h3>ResetEvent</h3>
<p>&quot;ResetEvent&quot; names the event to be emitted whenever the wheel detects that the followed file has been reset. It's only available when watching files by name, as POE::Wheel::FollowTail must reopen the file after it has been reset.</p>
<p>&quot;ResetEvent&quot; comes with only one parameter, $_[ARG0], which contains the wheel's ID. See &quot;InputEvent&quot; for some notes about what may be done with wheel IDs.</p>
<p>See the &quot;SYNOPSIS&quot; for an example.</p> <h3>ErrorEvent</h3>
<p>&quot;ErrorEvent&quot; names the event emitted when POE::Wheel::FollowTail encounters a problem. Every &quot;ErrorEvent&quot; comes with four parameters that describe the error and its situation:</p>
<p>$_[ARG0] describes the operation that failed. This is usually &quot;read&quot;, since POE::Wheel::FollowTail spends most of its time reading from a file.</p>
<p>$_[ARG1] and $_[ARG2] contain the numeric and stringified values of $!, respectively. They will never contain EAGAIN (or its local equivalent) since POE::Wheel::FollowTail handles that error itself.</p>
<p>$_[ARG3] contains the wheel's ID, which has been discussed in &quot;InputEvent&quot;.</p>
<p>This error handler logs a message to STDERR and then shuts down the wheel. It assumes that the session is watching multiple files.</p>

<pre>  sub handle_tail_error {
    my ($operation, $errnum, $errstr, $wheel_id) = @_[ARG0..ARG3];
    warn &quot;Wheel $wheel_id: $operation error $errnum: $errstr\n&quot;;
    delete $_[HEAP]{tailors}{$wheel_id};
  }
</pre> <h2>SEE ALSO</h2>
<p>POE::Wheel describes the basic operations of all wheels in more depth. You need to know this.</p>
<p>The SEE ALSO section in POE contains a table of contents covering the entire POE distribution.</p> <h2>BUGS</h2>
<p>This wheel can't tail pipes and consoles on some operating systems.</p>
<p>POE::Wheel::FollowTail generally reads ahead of the data it returns, so the <b>tell()</b> position may be later in the file than the data an application has already received.</p> <h2>AUTHORS &amp; COPYRIGHTS</h2>
<p>Please see POE for more information about authors and contributors.</p>
