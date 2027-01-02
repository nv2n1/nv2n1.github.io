---
title: "Catalyst::ActionChain(3)"
name: "catalyst-actionchain"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-actionchain/"
description: "Catalyst::ActionChain – Chain of Catalyst Actions"
---

<p>Catalyst::ActionChain – Chain of Catalyst Actions</p> <h2>SYNOPSIS</h2>
<pre><code>See Catalyst::Manual::Intro for more info about Chained actions.</code></pre><h2>DESCRIPTION</h2>
<p>This class represents a chain of Catalyst Actions. It behaves exactly like the action at the *end* of the chain except on dispatch it will execute all the actions in the chain in order.</p> <h2>METHODS</h2> <h3>chain</h3>
<p>Accessor for the action chain; will be an arrayref of the Catalyst::Action objects encapsulated by this chain.</p> <h3>dispatch( $c )</h3>
<p>Dispatch this action chain against a context; will dispatch the encapsulated actions in order.</p> <h3>from_chain( \@actions )</h3>
<p>Takes a list of Catalyst::Action objects and constructs and returns a Catalyst::ActionChain object representing a chain of these actions</p> <h3>number_of_captures</h3>
<p>Returns the total number of captures for the entire chain of actions.</p> <h3>match_captures</h3>
<p>Match all the captures that this chain encloses, if any.</p> <h3>scheme</h3>
<p>Any defined scheme for the actionchain</p> <h3>next ( @args)</h3>
<p>Dispatches to the next action in the chain immediately, suspending any remaining code in the action. If there are no more actions in the chain, this is basically a no-op. When the last action in the chain returns, we will return to the last action that called next and continue processing that action's code exactly where it was left off. If more than one action in the chain called &quot;next&quot; then we proceed back up the chain stack in reverse order of calls after the last action completes.</p>
<p>The return value of &quot;next&quot; is the return value of the next action in the chain (that is the action that was called with &quot;next&quot;) or whatever $c-&gt;state is set to.</p>
<p>Please note that since &quot;state&quot; is a scalar, you cannot return a list of values from an action chain. If you want to return a list you must return an arrayref or hashref. This limitation is due to longstanding code in Catalyst that is not easily changed without breaking backwards compatibility.</p>
<p>You can call &quot;next&quot; in as many actions in a long chain as you want and the chain will correctly return to the last action that called &quot;next&quot; based on order of execution. If there are actions inbetween that didn't call &quot;next&quot;, those will be skipped when proceeding back up the call stack. When we've completed walking back up the action call stack the dispatcher will then return to normal processing order (for example processing any &quot;end&quot; action present).</p>
<p>Any arguments you pass to &quot;next&quot; will be passed to the next action in the chain as &quot;$c-&gt;request-&gt;arguments&quot;. You can pass more than one argument. All arguments passed via &quot;next&quot; will be added into the argument list prior to any CaptureArgs or Args that the action itself defines.</p>
<p>Example:</p>

<pre>    sub action_a :Chained('/') CaptureArgs(0) {
      my ($self, $ctx) = @_;
      my $abc = $c-&gt;action-&gt;next('a'); # $abc = &quot;abc&quot;;
    }
    sub action_b :Chained('action_a') CaptureArgs(0) {
      my ($self, $ctx, $a) = @_;
      my $abc = $c-&gt;action-&gt;next(&quot;${a}b&quot;);
      return $abc;
    }
    sub action_c :Chained('action_b') Args(0) {
      my ($self, $ctx, $ab) = @_;
      return &quot;${ab}c&quot;;
    }
</pre> <h3>meta</h3>
<p>Provided by Moose</p> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst.pm</p> <h2>COPYRIGHT</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>
