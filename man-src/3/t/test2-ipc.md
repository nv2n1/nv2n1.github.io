---
title: "Test2::IPC(3)"
name: "test2-ipc"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-ipc/"
description: "Test2::IPC – Turn on IPC for threading or forking support."
---

<p>Test2::IPC – Turn on IPC for threading or forking support.</p> <h2>SYNOPSIS</h2>
<p>You should "use Test2::IPC;" as early as possible in your test file. If you import this module after API initialization it will attempt to retrofit IPC onto the existing hubs.</p><h3>DISABLING IT</h3><p>You can use "no Test2::IPC;" to disable IPC for good. You can also use the T2_NO_IPC env var.</p><h2>EXPORTS</h2>
<p>All exports are optional.</p>
<dl> 
<dt><b>cull()</b></dt> 
<dd>Cull allows you to collect results from other processes or threads on demand.</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2 can be found at &lt;https://github.com/Test-More/test-more/&gt;.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;https://dev.perl.org/licenses/&gt;</p>
