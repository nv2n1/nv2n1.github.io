---
title: "Test2::Plugin::Times(3)"
name: "test2-plugin-times"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-plugin-times/"
description: "Test2::Plugin::Times – Output timing data at the end of the test."
---

<p>Test2::Plugin::Times – Output timing data at the end of the test.</p> <h2>CAVEAT</h2>
<p>It is important to note that this timing data does not include global destruction. This data is only collected up until the point <b>done_testing()</b> is called. If your program takes time for END blocks, garbage collection, and similar, then this timing data will fall short of reality.</p> <h2>DESCRIPTION</h2>
<p>This plugin will output a diagnostics message at the end of testing that tells you how much time elapsed, and how hard the system worked on the test.</p>
<p>This will produce a string like one of these (Note these numbers are completely made up). <i>Which string is used depends on the time elapsed.</i></p>

<pre>    0.12345s on wallclock (0.05 usr 0.00 sys + 0.00 cusr 0.00 csys = 0.05 CPU)
    11.1234s on wallclock (0.05 usr 0.00 sys + 0.00 cusr 0.00 csys = 0.05 CPU)
    01m:54.45s on wallclock (0.05 usr 0.00 sys + 0.00 cusr 0.00 csys = 0.05 CPU)
    18h:22m:54.45s on wallclock (0.05 usr 0.00 sys + 0.00 cusr 0.00 csys = 0.05 CPU)
    04d:18h:22m:54.45s on wallclock (0.05 usr 0.00 sys + 0.00 cusr 0.00 csys = 0.05 CPU)
</pre> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::Plugin::Times;</code></pre><p>This is also useful at the command line for 1-time use:</p><pre><code>    $ perl -MTest2::Plugin::Times path/to/test.t</code></pre><h2>SOURCE</h2>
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
