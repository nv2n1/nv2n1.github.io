---
title: "POE::Test::Sequence(3)"
name: "poe-test-sequence"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-test-sequence/"
description: "POE::Test::Sequence – POE test helper to verify a sequence of events"
---

<p>POE::Test::Sequence – POE test helper to verify a sequence of events</p> <h2>SYNOPSIS</h2>
<pre><code>  Sorry, there isn't a synopsis at this time.
  However, see t/90_regression/whjackson-followtail.t in POE's test
  suite for a full example.</code></pre><h2>DESCRIPTION</h2>
<p>POE::Test::Sequence is a test helper that abstracts a lot of the tedious trickery needed to verify the relative ordering of events.</p>
<p>With this module, one can test the sequence of events without necessarily relying on specific times elapsing between them.</p> <h3>create_generic_session</h3>
<p>The <b>create_generic_session()</b> method creates a POE::Session that routes all vents through the POE::Test::Sequence object. It returns the POE::Session object, but the test program does not need to store it anywhere. In fact, it's recommended not to do that without understanding the implications.</p>
<p>The implications can be found in the documentation for POE::Kernel and POE::Session.</p>
<p>An example of <b>create_generic_session()</b> can be found in POE's t/90_regression/leolo-alarm-adjust.t test program.</p> <h3>new</h3>
<p>Create a new sequence object. Takes named parameter pairs, currently just &quot;sequence&quot;, which references an array of steps. Each step is an array reference containing the expected event, a required parameter to that event, and a code reference for the optional next step to take after testing for that event.</p>

<pre>  my $sequence = POE::Test::Sequence-&gt;new(
    sequence =&gt; [
    [ got_idle_event =&gt; 0, sub { append_to_log(&quot;text&quot;) } ],
    ...,
  ]
  );
</pre>
<p><b>next()</b> uses the first two step elements to verify that steps are occurring in the order in which they should. The third element is returned by <b>next()</b> and is suitable for use as a <b>goto()</b> target. See the <b>next()</b> method for more details.</p> <h3>next</h3>
<p>The <b>next()</b> method requires an event name and a scalar parameter. These are compared to the first two elements of the next sequence step to make sure events are happening in the order in which they should.</p>

<pre>  sub handle_start_event {
    goto $sequence-&gt;next(&quot;got_start_event&quot;, 0);
  }
</pre> <h3>test_count</h3>
<p><b>test_count()</b> returns the number of test steps in the sequence object. It's intended to be used for test planning.</p>

<pre>  use Test::More;
  my $sequence = POE::Test::Sequence-&gt;new( ... );
  plan tests =&gt; $sequence-&gt;test_count();
</pre> <h2>BUGS</h2>
<p><b>create_generic_session()</b> is hard-coded to pass only the event name and the numeric value 0 to <b>next()</b>. This is fine for only the most generic sequences.</p> <h2>AUTHORS &amp; LICENSING</h2>
<p>Please see POE for more information about authors, contributors, and POE's licensing.</p>
