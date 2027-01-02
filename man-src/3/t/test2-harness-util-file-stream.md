---
title: "Test2::Harness::Util::File::Stream(3)"
name: "test2-harness-util-file-stream"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-harness-util-file-stream/"
description: "Test2::Harness::Util::File::Stream – Utility class for manipulating a file that serves as an output stream."
---

<p>Test2::Harness::Util::File::Stream – Utility class for manipulating a file that serves as an output stream.</p> <h2>DESCRIPTION</h2>
<p>Subclass of Test2::Harness::File that streams the contents of a file, even if the file is still being written.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::Harness::Util::File::Stream;
    my $stream = Test2::Harness::Util::File::Stream-&gt;new(name =&gt; 'path/to/file');
    # Read some lines
    my @lines = $stream-&gt;poll;
    ...
    # Read more lines, if any.
    push @lines =&gt; $stream-&gt;poll;</code></pre><h2>ATTRIBUTES</h2>
<p>See Test2::Harness::File for additional attributes.</p>
<p>These can be passed in as construction arguments if desired.</p>
<dl> 
<dt>$bool = $stream-&gt;use_write_lock</dt> 
 
<dt>$stream-&gt;use_write_lock($bool)</dt> 
<dd>Lock the file for every write() operation.</dd> 
<dt>$bool = $stream-&gt;tail</dt> 
<dd>Start near the end of the file and only poll for updates appended to it.</dd>
</dl> <h2>METHODS</h2>
<p>See Test2::Harness::File for additional methods.</p>
<dl> 
<dt>@lines = $stream-&gt;<b>read()</b></dt> 
<dd>Read all lines from the beginning. Every time it is called it returns ALL lines.</dd> 
<dt>@lines = $stream-&gt;<b>poll()</b></dt> 
 
<dt>@lines = $stream-&gt;poll(max =&gt; $int)</dt> 
<dd>Poll for lines. This is an iterator, it should not return the same line more than once, you can call it multiple times to get any additional lines that have been added since the last poll.</dd> 
<dt>$stream-&gt;write(@content)</dt> 
<dd>Append @content to the file.</dd>
</dl> <h2>SOURCE</h2>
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
