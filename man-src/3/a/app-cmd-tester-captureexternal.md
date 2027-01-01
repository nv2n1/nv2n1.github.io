---
title: "App::Cmd::Tester::CaptureExternal(3)"
name: "app-cmd-tester-captureexternal"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-cmd-tester-captureexternal/"
description: "App::Cmd::Tester::CaptureExternal – Extends App::Cmd::Tester to capture from external subprograms"
---

<p>App::Cmd::Tester::CaptureExternal – Extends App::Cmd::Tester to capture from external subprograms</p> <h2>VERSION</h2>
<p>version 0.340</p> <h2>SYNOPSIS</h2>
<pre><code>  use Test::More tests =&gt; 4;
  use App::Cmd::Tester::CaptureExternal;
  use YourApp;
  my $result = test_app(YourApp =&gt; [ qw(command --opt value) ]);
  like($result-&gt;stdout, qr/expected output/, 'printed what we expected');
  is($result-&gt;stderr, '', 'nothing sent to sderr');
  ok($result-&gt;output, "STDOUT concatenated with STDERR");</code></pre><h2>DESCRIPTION</h2>
<p>App::Cmd::Tester provides a useful scaffold for testing applications, but it is unable to capture output generated from any external subprograms that are invoked from the application.</p>
<p>This subclass uses an alternate mechanism for capturing output (Capture::Tiny) that does capture from external programs, with one major limitation.</p>
<p>It is not possible to capture externally from both STDOUT and STDERR while also having appropriately interleaved combined output. Therefore, the &quot;output&quot; from this subclass simply concatenates the two.</p>
<p>You can still use &quot;output&quot; for testing if there is any output at all or for testing if something appeared in either output stream, but you can't rely on the ordering being correct between lines to STDOUT and lines to STDERR.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
