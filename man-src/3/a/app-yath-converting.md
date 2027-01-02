---
title: "App::Yath::Converting(3)"
name: "app-yath-converting"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-yath-converting/"
description: "App::Yath::Converting – Things you may need to change in your tests before you can use yath."
---

<p>App::Yath::Converting – Things you may need to change in your tests before you can use yath.</p> <h2>NON-TAP FORMATTER</h2>
<p>By default yath tells any Test2 or Test::Builder tests to use Test2::Formatter::Stream instead of Test2::Formatter::TAP. This is done in order to make sure as much data as possible makes it to yath, TAP is a lossy formater by comparison.</p>
<p>This is not normally a problem, but tests that do strange things with STDERR/STDOUT, or try to intercept output from the regular TAP formatter can have issues with this.</p> <h3>SOLUTIONS</h3>
<p><i>HARNESS-NO-STREAM</i></p>
<p>You can add a harness directive to the top of offending tests that tell the harness those specific tests should still use the TAP formatter.</p>

<pre>    #!/usr/bin/perl
    # HARNESS-NO-STREAM
    ...
</pre>
<p>This directive can come after the &quot;#!&quot; line, and after use statements, but must come BEFORE any empty lines or runtime statements.</p>
<p><i>--no-stream</i></p>
<p>You can run yath with the &quot;--no-stream&quot; option, which will have tests default to TAP. This is not recommended as TAP is lossy.</p> <h2>TESTS ARE RUN VIA FORK BY DEFAULT</h2>
<p>The default mode for yath is to preload a few things, then fork to spawn each test. This is a complicated procedure, and it uses goto::file under the hood. Sometimes you have tests that simply will not work this way, or tests that verify specific libraries are not already loaded.</p> <h3>SOLUTIONS</h3>
<p><i>HARNESS-NO-PRELOAD</i></p>
<p>You can use this harness directive inside your tests to tell yath not to fork, but to instead launch a new perl process to run the test.</p>

<pre>    #!/usr/bin/perl
    # HARNESS-NO-PRELOAD
    ...
</pre>
<p><i>--no-fork</i></p>
<p><i>--no-preload</i></p>
<p>Both these options tell yath not to preload+fork, but to run ALL tests in new processes. This is slow, it is better to mark specific tests that have issues in preload mode.</p> <h2>SOURCE</h2>
<p>The source code repository for Test2-Harness can be found at <i>http://github.com/Test-More/Test2-Harness/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2020 Chad Granum &lt;exodist7@gmail.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
