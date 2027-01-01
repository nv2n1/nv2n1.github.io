---
title: "App::Cmd::Tester(3)"
name: "app-cmd-tester"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-cmd-tester/"
description: "App::Cmd::Tester – for capturing the result of running an app"
---

<p>App::Cmd::Tester – for capturing the result of running an app</p> <h2>VERSION</h2>
<p>version 0.340</p> <h2>SYNOPSIS</h2>
<pre><code>  use Test::More tests =&gt; 4;
  use App::Cmd::Tester;
  use YourApp;
  my $result = test_app(YourApp =&gt; [ qw(command --opt value) ]);
  like($result-&gt;stdout, qr/expected output/, 'printed what we expected');
  is($result-&gt;stderr, '', 'nothing sent to sderr');
  is($result-&gt;error, undef, 'threw no exceptions');
  my $result = test_app(YourApp =&gt; [ qw(command --opt value --quiet) ]);
  is($result-&gt;output, '', 'absolutely no output with --quiet');</code></pre><h2>DESCRIPTION</h2>
<p>One of the reasons that user-executed programs are so often poorly tested is that they are hard to test. App::Cmd::Tester is one of the tools App-Cmd provides to help make it easy to test App::Cmd-based programs.</p>
<p>It provides one routine: test_app.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>METHODS</h2> <h3>test_app</h3>
<p><b>Note</b>: while &quot;test_app&quot; is a method, it is by default exported as a subroutine into the namespace that uses App::Cmd::Tester. In other words: you probably don't need to think about this as a method unless you want to subclass App::Cmd::Tester.</p>

<pre>  my $result = test_app($app_class =&gt; \@argv_contents);
</pre>
<p>This will locally set @ARGV to simulate command line arguments, and will then call the &quot;run&quot; method on the given application class (or application). Output to the standard output and standard error filehandles will be captured.</p>
<p>$result is an App::Cmd::Tester::Result object, which has methods to access the following data:</p>

<pre>  stdout - the output sent to stdout
  stderr - the output sent to stderr
  output - the combined output of stdout and stderr
  error  - the exception thrown by running the application, or undef
  run_rv - the return value of the run method (generally irrelevant)
  exit_code - the numeric exit code that would've been issued (0 is 'okay')
</pre>
<p>The output is captured using IO::TieCombine, which <i>can</i> ensure that the ordering is preserved in the combined output, but <i>can't</i> capture the output of external programs. You can reverse these tradeoffs by using App::Cmd::Tester::CaptureExternal instead.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
