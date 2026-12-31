---

title: "poe-gen-tests(1)"
name: "poe-gen-tests"
section: "1"
letter: "p"
url: "/docs/linux/man/1-poe-gen-tests/"
description: "poe-gen-tests – generate standard POE tests for third-party modules"
---

<p>poe-gen-tests – generate standard POE tests for third-party modules</p> <h2>SYNOPSIS</h2>
<pre><code>  poe-gen-tests --dirbase t/loops \
    --loop Glib \
    --loop Kqueue \
    --loop Event::Lib \
    --loop POE::XS::Loop::Poll</code></pre><h2>DESCRIPTION</h2>
<p>This program and the accompanying POE::Test::Loop::* modules make up POE's tests for POE::Loop subclasses. These tests are designed to run identically regardless of the current event loop. POE uses them to test the event loops it bundles:</p>

<pre>  POE::Loop::Gtk
  POE::Loop::IO_Poll (--loop IO::Poll)
  POE::Loop::Tk
  POE::Loop::Event
  POE::Loop::Select
</pre>
<p>Developers of other POE::Loop modules are encouraged use this package to generate over 420 comprehensive tests for their own work.</p> <h2>USAGE</h2>
<p>poe-gen-tests creates test files for one or more event loops beneath the directory specified in --dirbase. For example,</p>

<pre>  poe-gen-tests --dirbase t/loops --loop Select
</pre>
<p>generates the following test files:</p>

<pre>  t/loops/select/all_errors.t
  t/loops/select/comp_tcp.t
  t/loops/select/comp_tcp_concurrent.t
  t/loops/select/connect_errors.t
  t/loops/select/k_alarms.t
  t/loops/select/k_aliases.t
  t/loops/select/k_detach.t
  t/loops/select/k_selects.t
  t/loops/select/k_sig_child.t
  t/loops/select/k_signals.t
  t/loops/select/k_signals_rerun.t
  t/loops/select/sbk_signal_init.t
  t/loops/select/ses_nfa.t
  t/loops/select/ses_session.t
  t/loops/select/wheel_accept.t
  t/loops/select/wheel_curses.t
  t/loops/select/wheel_readline.t
  t/loops/select/wheel_readwrite.t
  t/loops/select/wheel_run.t
  t/loops/select/wheel_sf_ipv6.t
  t/loops/select/wheel_sf_tcp.t
  t/loops/select/wheel_sf_udp.t
  t/loops/select/wheel_sf_unix.t
  t/loops/select/wheel_tail.t
</pre>
<p>The --loop parameter is either a POE::Loop::... class name or the event loop class that will complete the POE::Loop::... package name.</p>

<pre>  poe-gen-tests --dirbase t/loops --loop Event::Lib
  poe-gen-tests --dirbase t/loops --loop POE::Loop::Event_Lib
</pre>
<p>poe-gen-tests looks for a &quot;=for poe_tests&quot; or &quot;=begin poe_tests&quot; section within the POE::Loop class being tested. If defined, this section should include a single function, <b>skip_tests()</b>, that determines whether any given test should be skipped.</p>
<p>Please see perlpod for syntax for &quot;=for&quot; and &quot;=begin&quot;. Also see PODDITIES for notable differences between POE::Test::Loop's POD support and the standard.</p>
<p><b>skip_tests()</b> is called with one parameter, the base name of the test about to be executed. It returns false if the test should run, or a message that will be displayed to the user explaining why the test will be skipped. This message is passed directly to Test::More's <b>plan()</b> along with &quot;skip_all&quot;. The logic is essentially:</p>

<pre>  if (my $why = skip_tests(&quot;k_signals_rerun&quot;)) {
    plan skip_all =&gt; $why;
  }
</pre>
<p><b>skip_tests()</b> should load any modules required by the event loop. See most of the examples below.</p> <h3>Example poe_tests Directives</h3>
<p>POE::Loop::Event checks whether the Event module exists and can be loaded, then whether specific tests can run under specific operating systems.</p>

<pre>  =for poe_tests
  sub skip_tests {
    return &quot;Event tests require the Event module&quot; if (
      do { eval &quot;use Event&quot;; $@ }
    );
    my $test_name = shift;
    if ($test_name eq &quot;k_signals_rerun&quot; and $^O eq &quot;MSWin32&quot;) {
      return &quot;This test crashes Perl when run with Tk on $^O&quot;;
    }
    if ($test_name eq &quot;wheel_readline&quot; and $^O eq &quot;darwin&quot;) {
      return &quot;Event skips two of its own tests for the same reason&quot;;
    }
  }
</pre>
<p>POE::Loop::Gtk checks whether DISPLAY is set, which implies that X is running. It then checks whether Gtk is available, loadable, and safely initializable before skipping specific tests.</p>

<pre>  =for poe_tests
  sub skip_tests {
    my $test_name = shift;
    return &quot;Gtk needs a DISPLAY (set one today, okay?)&quot; unless (
      defined $ENV{DISPLAY} and length $ENV{DISPLAY}
    );
    return &quot;Gtk tests require the Gtk module&quot; if do { eval &quot;use Gtk&quot;; $@ };
    return &quot;Gtk init failed.  Is DISPLAY valid?&quot; unless defined Gtk-&gt;init_check;
    if ($test_name eq &quot;z_rt39872_sigchld_stop&quot;) {
      return &quot;Gdk crashes&quot;;
    }
    return;
  }
</pre>
<p>POE::Loop::IO_Poll checks for system compatibility before verifying that IO::Poll is available and loadable.</p>

<pre>  =for poe_tests
  sub skip_tests {
    return &quot;IO::Poll is not 100% compatible with $^O&quot; if $^O eq &quot;MSWin32&quot;;
    return &quot;IO::Poll tests require the IO::Poll module&quot; if (
      do { eval &quot;use IO::Poll&quot;; $@ }
    );
  }
</pre>
<p>POE::Loop::Select has no specific requirements.</p>

<pre>  =for poe_tests
  sub skip_tests { return }
</pre>
<p>POE::Loop::Tk needs an X display (except on Windows). Tk is not safe for <b>fork()</b>, so skip tests that require forking. And finally, check whether the Tk module is available, loadable, and runnable.</p>

<pre>  =for poe_tests
  sub skip_tests {
    return &quot;Tk needs a DISPLAY (set one today, okay?)&quot; unless (
      (defined $ENV{DISPLAY} and length $ENV{DISPLAY}) or $^O eq &quot;MSWin32&quot;
    );
    my $test_name = shift;
    if ($test_name eq &quot;k_signals_rerun&quot; and $^O eq &quot;MSWin32&quot;) {
      return &quot;This test crashes Perl when run with Tk on $^O&quot;;
    }
    return &quot;Tk tests require the Tk module&quot; if do { eval &quot;use Tk&quot;; $@ };
    my $m = eval { Tk::MainWindow-&gt;new() };
    if ($@) {
      my $why = $@;
      $why =~ s/ at .*//;
      return &quot;Tk couldn't be initialized: $why&quot;;
    }
    return;
  }
</pre> <h2>INSTALL SCRIPT INTEGRATION</h2>
<p>The POE::Loop tests started out as part of the POE distribution. All the recommendations and examples that follow are written and tested against ExtUtils::MakeMaker because that's what POE uses. Please adjust these recipes according to your taste and preference.</p> <h3>Calling the Test Generator</h3>
<p>Tests need to be generated prior to the user or CPAN shell running &quot;make test&quot;. A tidy way to do this might be to create a new Makefile target and include that as a dependency for &quot;make test&quot;. POE takes a simpler approach, calling the script from its Makefile.PL:</p>

<pre>  system(
    $^X, &quot;poe-gen-tests&quot;, &quot;--dirbase&quot;, &quot;t/30_loops&quot;,
    &quot;--loop&quot;, &quot;Event&quot;, &quot;--loop&quot;, &quot;Gtk&quot;, &quot;--loop&quot;, &quot;IO::Poll&quot;,
    &quot;--loop&quot;, &quot;Select&quot;, &quot;--loop&quot;, &quot;Tk&quot;,
  ) and die $!;
</pre>
<p>The previous approach generates tests at install time, so it's not necessary to include the generated files in the MANIFEST. Test directories should also be excluded from the MANIFEST. poe-gen-tests will create the necessary paths.</p>
<p>It's also possible to generate the tests prior to &quot;make dist&quot;. The distribution's MANIFEST must include the generated files in this case.</p>
<p>Most people will not need to add the generated tests to their repositories.</p> <h2>Running the Tests</h2>
<p>By default, ExtUtils::MakeMaker generates Makefiles that only run tests matching t/*.t. However authors are allowed to specify other test locations. Add the following parameter to <b>WriteMakefile()</b> so that the tests generated above will be executed:</p>

<pre>  tests =&gt; {
    TESTS =&gt; &quot;t/*.t t/30_loops/*/*.t&quot;,
  }
</pre> <h2>CLEANING UP</h2>
<p>Makefiles will not clean up files that aren't present in the MANIFEST. This includes tests generated at install time. If this bothers you, you'll need to add directives to include the generated tests in the &quot;clean&quot; and &quot;distclean&quot; targets.</p>

<pre>  clean =&gt; {
    FILES =&gt; &quot;t/30_loops/*/* t/30_loops/*&quot;,
  }
</pre>
<p>This assumes the &quot;t/30_loops&quot; directory contains only generated tests. It's recommended that generated and hand-coded tests not coexist in the same directory.</p>
<p>It seems like a good idea to delete the deeper directories and files before their parents.</p> <h2>Skipping Network Tests</h2>
<p>Some generated tests require a network to be present and accessible. Those tests will be skipped unless the file &quot;run_network_tests&quot; is present in the main distribution directory. You can include that file in your distribution's tarball, but it's better create it at install time after asking the user. Here's how POE does it. Naturally you're free to do it some other way.</p>

<pre>  # Switch to default behavior if STDIN isn't a tty.
  unless (-t STDIN) {
    warn(
      &quot;\n&quot;,
      &quot;=============================================\n\n&quot;,
      &quot;STDIN is not a terminal.  Assuming --default.\n\n&quot;,
      &quot;=============================================\n\n&quot;,
    );
    push @ARGV, &quot;--default&quot;;
  }
  # Remind the user she can use --default.
  unless (grep /^--default$/, @ARGV) {
    warn(
      &quot;\n&quot;,
      &quot;================================================\n\n&quot;,
      &quot;Prompts may be bypassed with the --default flag.\n\n&quot;,
      &quot;================================================\n\n&quot;,
    );
  }
  # Should we run the network tests?
  my $prompt = (
    &quot;Some of POE's tests require a functional network.\n&quot; .
    &quot;You can skip these tests if you'd like.\n\n&quot; .
    &quot;Would you like to skip the network tests?&quot;
  );
  my $ret = &quot;n&quot;;
  if (grep /^--default$/, @ARGV) {
    print $prompt, &quot; [$ret] $ret\n\n&quot;;
  }
  else {
    $ret = prompt($prompt, &quot;n&quot;);
  }
  my $marker = 'run_network_tests';
  unlink $marker;
  unless ($ret =~ /^Y$/i) {
    open(TOUCH,&quot;+&gt;$marker&quot;) and close TOUCH;
  }
  print &quot;\n&quot;;
</pre> <h2>Skipping Other Tests</h2>
<p>POE's loop tests will enable or disable tests based on the event loop's capabilities. Distributions and event loops may set these variables to signal which tests are okay to run.</p> <h3>POE_LOOP_USES_POLL</h3>
<p>Some platforms do not support <b>poll()</b> on certain kinds of filehandles. Event loops that use <b>poll()</b> should set this environment variable to a true value. It will cause the tests to skip this troublesome combination.</p> <h3>PODDITIES</h3>
<p>Previous versions of POE::Test::Loops documented &quot;=for poe_tests&quot; sections terminated by =cut and containing blank lines. This is incorrect POD syntax, and it's the reason the <b>skip_tests()</b> functions showed up in perldoc and on search.cpan.org. The following syntax is wrong and should not have been used. I'm so sorry.</p>

<pre>  =for poe_tests
  sub skip_tests { ... }
  =cut
</pre>
<p>The proper syntax is to terminate &quot;=for poe_tests&quot; with a blank line:</p>

<pre>  =for poe_tests
  sub skip_tests {
    ...
  }
</pre>
<p>Multi-line tests containing blank lines can be specified using POD's &quot;=begin poe_tests&quot; terminated by &quot;=end poe_tests&quot;.</p>

<pre>  =begin poe_tests
  sub skip_tests {
    ...
  }
  =end poe_tests
</pre>
<p>All three syntaxes above are supported as of POE::Test::Loops version 1.034. The incorrect =for syntax is deprecated and will be removed in some future release.</p> <h2>SEE ALSO</h2>
<p>POE::Test::Loops, POE::Loop, perlpod.</p> <h3>BUG TRACKER</h3>
<p>https://rt.cpan.org/Dist/Display.html?Status=Active&amp;Queue=POE-Test-Loops</p> <h3>REPOSITORY</h3>
<p>https://poe.svn.sourceforge.net/svnroot/poe/trunk/poe-test-loops</p> <h3>OTHER RESOURCES</h3>
<p>http://search.cpan.org/dist/POE-Test-Loops/</p> <h2>AUTHOR &amp; COPYRIGHT</h2>
<p>Rocco Caputo &lt;rcaputo@cpan.org&gt;. Benjamin Smith &lt;bsmith@cpan.org&gt;. Countless other people.</p>
<p>These tests are Copyright 1998-2013 by Rocco Caputo, Benjamin Smith, and countless contributors. All rights are reserved. These tests are free software; you may redistribute them and/or modify them under the same terms as Perl itself.</p>
<p>Thanks to Martijn van Beers for beta testing and suggestions.</p>
