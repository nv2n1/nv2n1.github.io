---
title: "Test2::Require::RealFork(3)"
name: "test2-require-realfork"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-require-realfork/"
description: "Test2::Require::RealFork – Skip a test file unless the system supports true forking"
---

<p>Test2::Require::RealFork – Skip a test file unless the system supports true forking</p> <h2>DESCRIPTION</h2>
<p>It is fairly common to write tests that need to fork. Not all systems support forking. This library does the hard work of checking if forking is supported on the current system. If forking is not supported then this will skip all tests and exit true.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::Require::RealFork;
    ... Code that forks ...</code></pre><h2>SEE ALSO</h2>
<dl> 
<dt>Test2::Require::Fork</dt> 
<dd>Similar to this module, but will allow fork emulation.</dd> 
<dt>Test2::Require::Threads</dt> 
<dd>Skip the test file if the system does not support threads.</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2-Suite can be found at <i>https://github.com/Test-More/test-more/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
