---
title: "TAP::Formatter::Base(3)"
name: "tap-formatter-base"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tap-formatter-base/"
description: "TAP::Formatter::Base – Base class for harness output delegates"
---

<p>TAP::Formatter::Base – Base class for harness output delegates</p> <h2>VERSION</h2>
<p>Version 3.50</p> <h2>DESCRIPTION</h2>
<p>This provides console orientated output formatting for TAP::Harness.</p> <h2>SYNOPSIS</h2>
<pre><code> use TAP::Formatter::Console;
 my $harness = TAP::Formatter::Console-&gt;new( \%args );</code></pre><h2>METHODS</h2> <h3>Class Methods</h3>
<p><i>&quot;new&quot;</i><i></i></p>

<pre> my %args = (
    verbose =&gt; 1,
 )
 my $harness = TAP::Formatter::Console-&gt;new( \%args );
</pre>
<p>The constructor returns a new &quot;TAP::Formatter::Console&quot; object. If a TAP::Harness is created with no &quot;formatter&quot; a &quot;TAP::Formatter::Console&quot; is automatically created. If any of the following options were given to TAP::Harness-&gt;new they well be passed to this constructor which accepts an optional hashref whose allowed keys are:</p>
<ul> <li>&quot;verbosity&quot; <p>Set the verbosity level.</p> </li> <li>&quot;verbose&quot; <p>Printing individual test results to STDOUT.</p> </li> <li>&quot;timer&quot; <p>Append run time for each test to output. Uses Time::HiRes if available.</p> </li> <li>&quot;failures&quot; <p>Show test failures (this is a no-op if &quot;verbose&quot; is selected).</p> </li> <li>&quot;comments&quot; <p>Show test comments (this is a no-op if &quot;verbose&quot; is selected).</p> </li> <li>&quot;quiet&quot; <p>Suppressing some test output (mostly failures while tests are running).</p> </li> <li>&quot;really_quiet&quot; <p>Suppressing everything but the tests summary.</p> </li> <li>&quot;silent&quot; <p>Suppressing all output.</p> </li> <li>&quot;errors&quot; <p>If parse errors are found in the TAP output, a note of this will be made in the summary report. To see all of the parse errors, set this argument to true:</p>  <pre>  errors =&gt; 1
    </pre> </li> <li>&quot;directives&quot; <p>If set to a true value, only test results with directives will be displayed. This overrides other settings such as &quot;verbose&quot;, &quot;failures&quot;, or &quot;comments&quot;.</p> </li> <li>&quot;stdout&quot; <p>A filehandle for catching standard output.</p> </li> <li>&quot;color&quot; <p>If defined specifies whether color output is desired. If &quot;color&quot; is not defined it will default to color output if color support is available on the current platform and output is not being redirected.</p> </li> <li>&quot;jobs&quot; <p>The number of concurrent jobs this formatter will handle.</p> </li> <li>&quot;show_count&quot; <p>Boolean value. If false, disables the &quot;X/Y&quot; test count which shows up while tests are running.</p> </li>
</ul>
<p>Any keys for which the value is &quot;undef&quot; will be ignored.</p>
<p><i>&quot;prepare&quot;</i><i></i></p>
<p>Called by Test::Harness before any test output is generated.</p>
<p>This is an advisory and may not be called in the case where tests are being supplied to Test::Harness by an iterator.</p>
<p><i>&quot;open_test&quot;</i><i></i></p>
<p>Called to create a new test session. A test session looks like this:</p>

<pre>    my $session = $formatter-&gt;open_test( $test, $parser );
    while ( defined( my $result = $parser-&gt;next ) ) {
        $session-&gt;result($result);
        exit 1 if $result-&gt;is_bailout;
    }
    $session-&gt;close_test;
</pre>
<p><i>&quot;summary&quot;</i><i></i></p>

<pre>  $harness-&gt;summary( $aggregate );
</pre>
<p>&quot;summary&quot; prints the summary report after all tests are run. The first argument is an aggregate to summarise. An optional second argument may be set to a true value to indicate that the summary is being output as a result of an interrupted test run.</p>
