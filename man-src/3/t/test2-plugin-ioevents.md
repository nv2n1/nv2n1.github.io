---
title: "Test2::Plugin::IOEvents(3)"
name: "test2-plugin-ioevents"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-plugin-ioevents/"
description: "Test2::Plugin::IOEvents – Turn STDOUT and STDERR into Test2 events."
---

<p>Test2::Plugin::IOEvents – Turn STDOUT and STDERR into Test2 events.</p> <h2>DESCRIPTION</h2>
<p>This plugin turns prints to STDOUT and STDERR (including warnings) into proper Test2 events.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::Plugin::IOEvents;</code></pre><p>This is also useful at the command line for 1-time use:</p><pre><code>    $ perl -MTest2::Plugin::IOEvents path/to/test.t</code></pre><h2>CAVEATS</h2>
<p>The magic of this module is achieved via tied variables.</p> <h2>SOURCE</h2>
<p>The source code repository for Test2-Plugin-IOEvents can be found at <i>https://github.com/Test-More/Test2-Plugin-IOEvents/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2020 Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
