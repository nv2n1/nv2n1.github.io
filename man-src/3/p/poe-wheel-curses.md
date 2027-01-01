---
title: "POE::Wheel::Curses(3)"
name: "poe-wheel-curses"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-wheel-curses/"
description: "POE::Wheel::Curses – non-blocking input for Curses"
---

<p>POE::Wheel::Curses – non-blocking input for Curses</p> <h2>SYNOPSIS</h2>
<pre><code>  use Curses;
  use POE qw(Wheel::Curses);
  POE::Session-&gt;create(
    inline_states =&gt; {
      _start =&gt; sub {
        $_[HEAP]{console} = POE::Wheel::Curses-&gt;new(
          InputEvent =&gt; 'got_keystroke',
        );
      },
      got_keystroke =&gt; sub {
        my $keystroke = $_[ARG0];
        # Make control and extended keystrokes printable.
        if ($keystroke lt ' ') {
          $keystroke = '&lt;' . uc(unctrl($keystroke)) . '&gt;';
        }
        elsif ($keystroke =~ /^\d{2,}$/) {
          $keystroke = '&lt;' . uc(keyname($keystroke)) . '&gt;';
        }
        # Just display it.
        addstr($keystroke);
        noutrefresh();
        doupdate;
        # Gotta exit somehow.
        delete $_[HEAP]{console} if $keystroke eq "&lt;^C&gt;";
      },
    }
  );
  POE::Kernel-&gt;run();
  exit;</code></pre><h2>DESCRIPTION</h2>
<p>POE::Wheel::Curses implements non-blocking input for Curses programs.</p>
<p>POE::Wheel::Curses will emit an &quot;InputEvent&quot; of your choosing whenever an input event is registered on a recognized input device (keyboard and sometimes mouse, depending on the curses library). Meanwhile, applications can be doing other things like monitoring network connections or child processes, or managing timers and stuff.</p> <h2>PUBLIC METHODS</h2>
<p>POE::Wheel::Curses is rather simple.</p> <h3>new</h3>
<p><b>new()</b> creates a new POE::Wheel::Curses object. During construction, the wheel registers an input watcher for STDIN (via <b>select_read()</b>) and registers an internal handler to preprocess keystrokes.</p>
<p><b>new()</b> accepts only one parameter &quot;InputEvent&quot;. &quot;InputEvent&quot; contains the name of the event that the wheel will emit whenever there is input on the console or terminal. As with all wheels, the event will be sent to the session that was active when the wheel was constructed.</p>
<p>It should be noted that an application may only have one active POE::Wheel::Curses object.</p> <h2>EVENTS AND PARAMETERS</h2>
<p>These are the events sent by POE::Wheel::Curses.</p> <h3>InputEvent</h3>
<p>&quot;InputEvent&quot; defines the event that will be emitted when POE::Wheel::Curses detects and reads console input. This event includes two parameters:</p>
<p>$_[ARG0] contains the raw keystroke as received by <b>Curses::getch()</b>. An application may process the keystroke using <b>Curses::unctrl()</b> and <b>Curses::keyname()</b> on the keystroke.</p>
<p>$_[ARG1] contains the POE::Wheel::Curses object's ID.</p>
<p>Mouse events aren't portable. As of October 2009, it's up to the application to decide whether to call <b>mousemask()</b>.</p> <h2>SEE ALSO</h2>
<p>Curses documents what can be done with Curses. Also see the man page for whichever version of libcurses happens to be installed (curses, ncurses, etc.).</p>
<p>POE::Wheel describes wheels in general.</p>
<p>The SEE ALSO section in POE contains a table of contents covering the entire POE distribution.</p> <h2>BUGS</h2>
<p>None known, although curses implementations vary widely.</p> <h2>AUTHORS &amp; COPYRIGHTS</h2>
<p>Please see POE for more information about authors and contributors.</p>
