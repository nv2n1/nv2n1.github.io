---
title: "Test2::Formatter::Stream(3)"
name: "test2-formatter-stream"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-formatter-stream/"
description: "Test2::Formatter::Stream – Test2 Formatter that directly writes events."
---

<p>Test2::Formatter::Stream – Test2 Formatter that directly writes events.</p> <h2>DESCRIPTION</h2>
<p>This formatter writes all test2 events to event files (one per process/thread) instead of writing them to STDERR/STDOUT. It will output synchronization messages to STDERR/STDOUT every time an event is written. From this data the test output can be properly reconstructed in order with STDERR/STDOUT and events mostly synced so that they appear in the correct order.</p>
<p>This formatter is not usually useful to humans. This formatter is used by Test2::Harness when possible to prevent the loss of data that normally occurs when TAP is used.</p> <h2>SYNOPSIS</h2>
<p>If you really want your test to output this:</p><pre><code>    use Test2::Formatter::Stream;
    use Test2::V0;
    ...</code></pre><p>Otherwise just use App::Yath without the "--no-stream" argument and this formatter will be used when possible.</p><h2>SOURCE</h2>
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
