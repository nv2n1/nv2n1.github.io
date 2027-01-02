---
title: "MooX::Cmd::Tester(3)"
name: "moox-cmd-tester"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moox-cmd-tester/"
description: "MooX::Cmd::Tester – MooX cli app commands tester"
---

<p>MooX::Cmd::Tester – MooX cli app commands tester</p> <h2>SYNOPSIS</h2>
<pre><code>  use MooX::Cmd::Tester;
  use Test::More;
  use MyFoo;
  # basic tests as instance check, initialization check etc. is done there
  my $rv = test_cmd( MyFoo =&gt; [ command(s) option(s) ] );
  like( $rv-&gt;stdout, qr/operation successful/, "Command performed" );
  like( $rv-&gt;stderr, qr/patient dead/, "Deal with expected command error" );
  is_deeply( $rv-&gt;execute_rv, \@expected_return_values, "got what I deserve?" );
  cmp_ok( $rv-&gt;exit_code, "==", 0, "Command successful" );</code></pre><h2>DESCRIPTION</h2>
<p>The test coverage of most CLI apps is somewhere between poor and wretched. With the same approach as App::Cmd::Tester comes MooX::Cmd::Tester to ease writing tests for CLI apps.</p> <h2>FUNCTIONS</h2> <h3>test_cmd</h3>
<pre>  my $rv = test_cmd( MyApp =&gt; \@argv );
</pre>
<p>test_cmd invokes the app with given argv as if would be invoked from command line and captures the output, the return values and exit code.</p>
<p>Some minor tests are done to prove whether class matches, execute succeeds, command_name and command_chain are not totally scrambled.</p>
<p>It returns an object with following attributes/accessors:</p>
<p><i>app</i></p>
<p>Name of package of App</p>
<p><i>cmd</i></p>
<p>Name of executed (1st level) command</p>
<p><i>stdout</i></p>
<p>Content of stdout</p>
<p><i>stderr</i></p>
<p>Content of stderr</p>
<p><i>output</i></p>
<p>Content of merged stdout and stderr</p>
<p><i>error</i></p>
<p>the exception thrown by running the application (if any)</p>
<p><i>execute_rv</i></p>
<p>return values from execute</p>
<p><i>exit_code</i></p>
<p>0 on success, $! when error occurred and $! available, -1 otherwise</p> <h3>test_cmd_ok</h3>
<pre>  my $rv = test_cmd_ok( MyApp =&gt; \@argv );
</pre>
<p>Runs &quot;test_cmd&quot; and expects it being successful - command_name must be in command_commands, etc.</p>
<p>Returns the same object &quot;test_cmd&quot; returns.</p>
<p>If an error occurred, no additional test is done (behavior as &quot;test_cmd&quot;).</p> <h3>result_class</h3>
<p>Builder for result class to use. Returns &quot;MooX::Cmd::Tester::Result&quot; by default.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>MooX::Cmd::Tester is <i>inspired</i> by App::Cmd::Tester from Ricardo Signes. In fact, I reused the entire design and adopt it to the requirements of MooX::Cmd.</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2013-2017 Jens Rehsack.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See &lt;http://dev.perl.org/licenses/&gt; for more information.</p>
