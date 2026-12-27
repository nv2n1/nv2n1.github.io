---
title: "TAP::Formatter::Color(3)"
name: "tap-formatter-color"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tap-formatter-color/"
description: "TAP::Formatter::Color – Run Perl test scripts with color"
---

<p>TAP::Formatter::Color – Run Perl test scripts with color</p> <h2>VERSION</h2>
<p>Version 3.50</p> <h2>DESCRIPTION</h2>
<p>Note that this harness is <i>experimental</i>. You may not like the colors I've chosen and I haven't yet provided an easy way to override them.</p>
<p>This test harness is the same as TAP::Harness, but test results are output in color. Passing tests are printed in green. Failing tests are in red. Skipped tests are blue on a white background and TODO tests are printed in white.</p>
<p>If Term::ANSIColor cannot be found (and Win32::Console::ANSI if running under Windows) tests will be run without color.</p> <h2>SYNOPSIS</h2>
<pre><code> use TAP::Formatter::Color;
 my $harness = TAP::Formatter::Color-&gt;new( \%args );
 $harness-&gt;runtests(@tests);</code></pre><h2>METHODS</h2> <h3>Class Methods</h3>
<p><i>&quot;new&quot;</i><i></i></p>
<p>The constructor returns a new &quot;TAP::Formatter::Color&quot; object. If Term::ANSIColor is not installed, returns undef.</p>
<p><i>&quot;can_color&quot;</i><i></i></p>

<pre>  Test::Formatter::Color-&gt;can_color()
</pre>
<p>Returns a boolean indicating whether or not this module can actually generate colored output. This will be false if it could not load the modules needed for the current platform.</p>
<p><i>&quot;set_color&quot;</i><i></i></p>
<p>Set the output color.</p>
