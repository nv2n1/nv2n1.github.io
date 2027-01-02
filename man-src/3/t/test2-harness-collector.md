---
title: "Test2::Harness::Collector(3)"
name: "test2-harness-collector"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-harness-collector/"
description: "Test2::Harness::Collector – Module that collects test output and provides it as an event stream."
---

<p>Test2::Harness::Collector – Module that collects test output and provides it as an event stream.</p> <h2>DESCRIPTION</h2>
<p>This module is responsible for reading and parsing the output produced by multiple jobs running under yath.</p>
<p>This module is not intended for external use, it is an implementation detail and can change at any time. Currently instances of this module are not passed to any plugins or callbacks.</p>
<p>If you need a collector for a third-party command you should look at App::Yath::Command::collector. When a command needs a collector (such as App::Yath::Command::test does) it normally spawns a collector process by execuing &quot;yath collector&quot;. The start_collector() subroutine in App::Yath::Command::test is a good place to look for more details.</p> <h2>SOURCE</h2>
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
