---
title: "POE::NFA(3)"
name: "poe-nfa"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-nfa/"
description: "POE::NFA – an event-driven state machine (nondeterministic finite automaton)"
---

<p>POE::NFA – an event-driven state machine (nondeterministic finite automaton)</p> <h2>SYNOPSIS</h2>
<pre><code>  use POE::Kernel;
  use POE::NFA;
  use POE::Wheel::ReadLine;
  # Spawn an NFA and enter its initial state.
  POE::NFA-&gt;spawn(
    inline_states =&gt; {
      initial =&gt; {
        setup =&gt; \&amp;setup_stuff,
      },
      state_login =&gt; {
        on_entry =&gt; \&amp;login_prompt,
        on_input =&gt; \&amp;save_login,
      },
      state_password =&gt; {
        on_entry =&gt; \&amp;password_prompt,
        on_input =&gt; \&amp;check_password,
      },
      state_cmd =&gt; {
        on_entry =&gt; \&amp;command_prompt,
        on_input =&gt; \&amp;handle_command,
      },
    },
  )-&gt;goto_state(initial =&gt; "setup");
  POE::Kernel-&gt;run();
  exit;
  sub setup_stuff {
    $_[RUNSTATE]{io} = POE::Wheel::ReadLine-&gt;new(
      InputEvent =&gt; 'on_input',
    );
    $_[MACHINE]-&gt;goto_state(state_login =&gt; "on_entry");
  }
  sub login_prompt { $_[RUNSTATE]{io}-&gt;get('Login: '); }
  sub save_login {
    $_[RUNSTATE]{login} = $_[ARG0];
    $_[MACHINE]-&gt;goto_state(state_password =&gt; "on_entry");
  }
  sub password_prompt { $_[RUNSTATE]{io}-&gt;get('Password: '); }
  sub check_password {
    if ($_[RUNSTATE]{login} eq $_[ARG0]) {
      $_[MACHINE]-&gt;goto_state(state_cmd =&gt; "on_entry");
    }
    else {
      $_[MACHINE]-&gt;goto_state(state_login =&gt; "on_entry");
    }
  }
  sub command_prompt { $_[RUNSTATE]{io}-&gt;get('Cmd: '); }
  sub handle_command {
    $_[RUNSTATE]{io}-&gt;put("  &lt;&lt;$_[ARG0]&gt;&gt;");
    if ($_[ARG0] =~ /^(?:quit|stop|exit|halt|bye)$/i) {
      $_[RUNSTATE]{io}-&gt;put('Bye!');
      $_[MACHINE]-&gt;stop();
    }
    else {
      $_[MACHINE]-&gt;goto_state(state_cmd =&gt; "on_entry");
    }
  }</code></pre><h2>DESCRIPTION</h2>
<p>POE::NFA implements a different kind of POE session: A non-deterministic finite automaton. Let's break that down.</p>
<p>A finite automaton is a state machine with a bounded number of states and transitions. Technically, POE::NFA objects may modify themselves at run time, so they aren't really &quot;finite&quot;. Run-time modification isn't currently supported by the API, so plausible deniability is maintained!</p>
<p>Deterministic state machines are ones where all possible transitions are known at compile time. POE::NFA is &quot;non-deterministic&quot; because transitions may change based on run-time conditions.</p>
<p>But more simply, POE::NFA is like POE::Session but with banks of event handlers that may be swapped according to the session's run-time state. Consider the SYNOPSIS example, which has &quot;on_entry&quot; and &quot;on_input&quot; handlers that do different things depending on the run-time state. POE::Wheel::ReadLine throws &quot;on_input&quot;, but different things happen depending whether the session is in its &quot;login&quot;, &quot;password&quot; or &quot;command&quot; state.</p>
<p>POE::NFA borrows heavily from POE::Session, so this document will only discuss the differences. Please see POE::Session for things which are similar.</p> <h2>PUBLIC METHODS</h2>
<p>This document mainly focuses on the differences from POE::Session.</p> <h3>get_current_state</h3>
<p>Each machine state has a name. <b>get_current_state()</b> returns the name of the machine's current state. <b>get_current_state()</b> is mainly used to retrieve the state of some other machine. It's easier (and faster) to use $_[STATE] in a machine's own event handlers.</p> <h3>get_runstate</h3>
<p><b>get_runstate()</b> returns the machine's current runstate. Runstates are equivalent to POE::Session HEAPs, so this method does pretty much the same as POE::Session's <b>get_heap()</b>. It's easier (and faster) to use $_[RUNSTATE] in a machine's own event handlers, however.</p> <h3>spawn STATE_NAME =&gt; HANDLERS_HASHREF[, ...]</h3>
<p><b>spawn()</b> is POE::NFA's constructor. The name reflects the idea that new state machines are spawned like threads or processes rather than instantiated like objects.</p>
<p>The machine itself is defined as a list of state names and hashes that map events to handlers within each state.</p>

<pre>  my %states = (
    state_1 =&gt; {
      event_1 =&gt; \&amp;handler_1,
      event_2 =&gt; \&amp;handler_2,
    },
    state_2 =&gt; {
      event_1 =&gt; \&amp;handler_3,
      event_2 =&gt; \&amp;handler_4,
    },
  );
</pre>
<p>A single event may be handled by many states. The proper handler will be called depending on the machine's current state. For example, if &quot;event_1&quot; is dispatched while the machine is in &quot;state_2&quot;, then <b>handler_3()</b> will be called to handle the event. The state -&gt; event -&gt; handler map looks like this:</p>

<pre>  $machine{state_2}{event_1} = \&amp;handler_3;
</pre>
<p>Instead of &quot;inline_states&quot;, &quot;object_states&quot; or &quot;package_states&quot; may be used. These map the events of a state to an object or package method respectively.</p>

<pre>  object_states =&gt; {
    state_1 =&gt; [
      $object_1 =&gt; [qw(event_1 event_2)],
    ],
    state_2 =&gt; [
      $object_2 =&gt; {
        event_1 =&gt; method_1,
        event_2 =&gt; method_2,
      }
    ]
  }
</pre>
<p>In the example above, in the case of &quot;event_1&quot; coming in while the machine is in &quot;state_1&quot;, method &quot;event_1&quot; will be called on $object_1. If the machine is in &quot;state_2&quot;, method &quot;method_1&quot; will be called on $object_2.</p>
<p>&quot;package_states&quot; is very similar, but instead of using an $object, you pass in a &quot;Package::Name&quot;</p>
<p>The &quot;runstate&quot; parameter allows &quot;RUNSTATE&quot; to be initialized differently at instantiation time. &quot;RUNSTATE&quot;, like heaps, are usually anonymous hashrefs, but &quot;runstate&quot; may set them to be array references or even objects.</p>
<p>State transitions are not necessarily executed immediately by default. Rather, they are placed in POEs event queue behind any currently pending events. Enabling the &quot;immediate&quot; option causes state transitions to occur immediately, regardless of any queued events.</p> <h3>goto_state NEW_STATE[, ENTRY_EVENT[, EVENT_ARGS]]</h3>
<p><b>goto_state()</b> puts the machine into a new state. If an ENTRY_EVENT is specified, then that event will be dispatched after the machine enters the new state. EVENT_ARGS, if included, will be passed to the entry event's handler via &quot;ARG0..$#_&quot;.</p>

<pre>  # Switch to the next state.
  $_[MACHINE]-&gt;goto_state( 'next_state' );
  # Switch to the next state, and call a specific entry point.
  $_[MACHINE]-&gt;goto_state( 'next_state', 'entry_event' );
  # Switch to the next state; call an entry point with some values.
  $_[MACHINE]-&gt;goto_state( 'next_state', 'entry_event', @parameters );
</pre> <h3>stop</h3>
<p><b>stop()</b> forces a machine to stop. The machine will also stop gracefully if it runs out of things to do, just like POE::Session.</p>
<p><b>stop()</b> is heavy-handed. It will force resources to be cleaned up. However, circular references in the machine's &quot;RUNSTATE&quot; are not POE's responsibility and may cause memory leaks.</p>

<pre>  $_[MACHINE]-&gt;stop();
</pre> <h3>call_state RETURN_EVENT, NEW_STATE[, ENTRY_EVENT[, EVENT_ARGS]]</h3>
<p><b>call_state()</b> is similar to <b>goto_state()</b>, but it pushes the current state on a stack. At some later point, a handler can call <b>return_state()</b> to pop the call stack and return the machine to its old state. At that point, a &quot;RETURN_EVENT&quot; will be posted to notify the old state of the return.</p>

<pre>  $machine-&gt;call_state( 'return_here', 'new_state', 'entry_event' );
</pre>
<p>As with <b>goto_state()</b>, &quot;ENTRY_EVENT&quot; is the event that will be emitted once the machine enters its new state. &quot;ENTRY_ARGS&quot; are parameters passed to the &quot;ENTRY_EVENT&quot; handler via &quot;ARG0..$#_&quot;.</p> <h3>return_state [RETURN_ARGS]</h3>
<p><b>return_state()</b> returns to the most recent state in which <b>call_state()</b> was invoked. If the preceding <b>call_state()</b> included a return event then its handler will be invoked along with some optional &quot;RETURN_ARGS&quot;. The &quot;RETURN_ARGS&quot; will be passed to the return handler via &quot;ARG0..$#_&quot;.</p>

<pre>  $_[MACHINE]-&gt;return_state( 'success', @success_values );
</pre> <h3>Methods that match POE::Session</h3>
<p>The following methods behave identically to the ones in POE::Session.</p>
<dl> 
<dt>ID</dt> 
 
<dt>option</dt> 
 
<dt>postback</dt> 
 
<dt>callback</dt> 

</dl> <h3>About <b>new()</b> and <b>create()</b></h3>
<p>POE::NFA's constructor is <b>spawn()</b>, not <b>new()</b> or <b>create()</b>.</p> <h2>PREDEFINED EVENT FIELDS</h2>
<p>POE::NFA's predefined event fields are the same as POE::Session's with the following three exceptions.</p> <h3>MACHINE</h3>
<p>&quot;MACHINE&quot; is equivalent to Session's &quot;SESSION&quot; field. It holds a reference to the current state machine, and is useful for calling its methods.</p>
<p>See POE::Session's &quot;SESSION&quot; field for more information.</p>

<pre>  $_[MACHINE]-&gt;goto_state( $next_state, $next_state_entry_event );
</pre> <h3>RUNSTATE</h3>
<p>&quot;RUNSTATE&quot; is equivalent to Session's &quot;HEAP&quot; field. It holds an anonymous hash reference which POE is guaranteed not to touch. Data stored in &quot;RUNSTATE&quot; will persist between handler invocations.</p> <h3>STATE</h3>
<p>&quot;STATE&quot; contains the name of the machine's current state. It is not equivalent to anything from POE::Session.</p> <h3>EVENT</h3>
<p>&quot;EVENT&quot; is equivalent to Session's &quot;STATE&quot; field. It holds the name of the event which invoked the current handler. See POE::Session's &quot;STATE&quot; field for more information.</p> <h2>PREDEFINED EVENT NAMES</h2>
<p>POE::NFA defines four events of its own. These events are used internally and may not be overridden by application code.</p>
<p>See POE::Session's &quot;PREDEFINED EVENT NAMES&quot; section for more information about other predefined events.</p>
<p>The events are: &quot;poe_nfa_goto_state&quot;, &quot;poe_nfa_push_state&quot;, &quot;poe_nfa_pop_state&quot;, &quot;poe_nfa_stop&quot;.</p>
<p>Yes, all the internal events begin with &quot;poe_nfa_&quot;. More may be forthcoming, but they will always begin the same way. Therefore please do not define events beginning with &quot;poe_nfa_&quot;.</p> <h2>SEE ALSO</h2>
<p>Many of POE::NFA's features are taken directly from POE::Session. Please see POE::Session for more information.</p>
<p>The SEE ALSO section in POE contains a table of contents covering the entire POE distribution.</p> <h2>BUGS</h2>
<p>See POE::Session's documentation.</p>
<p>POE::NFA is not as feature-complete as POE::Session. Your feedback is appreciated.</p> <h2>AUTHORS &amp; COPYRIGHTS</h2>
<p>Please see POE for more information about authors and contributors.</p>
