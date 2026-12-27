---
title: "Test2::Require::Threads(3)"
name: "test2-require-threads"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-require-threads/"
description: "Test2::Require::Threads – Skip a test file unless the system supports threading"
---

<p>Test2::Require::Threads – Skip a test file unless the system supports threading</p> <h2>DESCRIPTION</h2>
<p>It is fairly common to write tests that need to use threads. Not all systems support threads. This library does the hard work of checking if threading is supported on the current system. If threading is not supported then this will skip all tests and exit true.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::Require::Threads;
    ... Code that uses threads ...</code></pre><h2>EXPLANATION</h2>
<p>Checking if the current system supports threading is not simple, here is an example of how to do it:</p>

<pre>    use Config;
    sub CAN_THREAD {
        # Threads are not reliable before 5.008001
        return 0 unless $] &gt;= 5.008001;
        return 0 unless $Config{'useithreads'};
        # Devel::Cover currently breaks with threads
        return 0 if $INC{'Devel/Cover.pm'};
        return 1;
    }
</pre>
<p>Duplicating this non-trivial code in all tests that need to use threads is error-prone. It is easy to forget bits, or get it wrong. On top of these checks you also need to tell the harness that no tests should run and why.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Test2::Require::Fork</dt> 
<dd>Skip the test file if the system does not support forking.</dd> 
<dt>Test2</dt> 
<dd>Test2::Require::Threads uses Test2 under the hood.</dd>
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
