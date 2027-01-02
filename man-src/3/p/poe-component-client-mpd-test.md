---
title: "POE::Component::Client::MPD::Test(3)"
name: "poe-component-client-mpd-test"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-client-mpd-test/"
description: "POE::Component::Client::MPD::Test – automate pococ-mpd testing"
---

<p>POE::Component::Client::MPD::Test – automate pococ-mpd testing</p> <h2>VERSION</h2>
<p>version 2.001</p> <h2>SYNOPSIS</h2>
<pre><code>    POE::Component::Client::MPD-&gt;spawn( ... );
    POE::Component::Client::MPD::Test-&gt;new( { tests =&gt; [
        [ 'event', [ $arg1, $arg2, ... ], $sleep, \&amp;check_results ],
        ...
    ] } );
    POE::Kernel-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a POE::Session used to schedule tests according to a plan, calling hooks used to check whether a given test was successful.</p>
<p>To use it, you need to first spawn a POE::Component::Client::MPD session - it's this session that will be tested. And don't forget to call POE's mainloop!</p>
<p>Once started, it will fire the first event to the MPD session, wait for the return message, call the check callback, and wait a bit... before starting again with the next event in the list.</p>
<p>When all events have been sent, the session will shut down itself.</p> <h2>ATTRIBUTES</h2> <h3>alias</h3>
<p>The session alias. Defaults to &quot;tester&quot;.</p> <h3>tests</h3>
<p>The list (array ref) of tests to run. It is required in the constructor call. Each list item is an array reference with the following sub-items:</p>
<ul> <li>event - the event to send to the POE::Component::Client::MPD session</li> <li>args - event arguments (an array reference)</li> <li>sleep - number of seconds to wait before calling next events</li> <li>callback - a sub reference to check the results of current event. The real tests should be done in this sub. It will be called with the message received and the message payload.</li>
</ul> <h2>PUBLIC EVENTS ACCEPTED</h2> <h3>next_test( )</h3>
<p>Called to schedule the next test.</p> <h3>mpd_result( $msg )</h3>
<p>Called when mpd talks back, with $msg as a POE::Component::Client::MPD::Message param.</p> <h2>AUTHOR</h2>
<p>Jerome Quelin</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Jerome Quelin.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
