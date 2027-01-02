---
title: "Test2::Harness::Util::File::Value(3)"
name: "test2-harness-util-file-value"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-harness-util-file-value/"
description: "Test2::Harness::Util::File::Value – Utility class for a file that contains exactly 1 value."
---

<p>Test2::Harness::Util::File::Value – Utility class for a file that contains exactly 1 value.</p> <h2>DESCRIPTION</h2>
<p>This is a subclass of Test2::Harness::Util::File for files expected to have exactly 1 value stored in them.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::Harness::Util::File::Value;
    my $vf = Test2::Harness::Util::File::Value-&gt;new(name =&gt; 'path/to/file');
    my $val = $vf-&gt;read;</code></pre><h2>METHODS</h2>
<dl> 
<dt>$val = $vf-&gt;<b>read()</b></dt> 
<dd>Read all contents from the file, chomp() it, and return it.</dd> 
<dt>$val = $vf-&gt;<b>read_line()</b></dt> 
<dd>Read the first line from the file, chomp() it, and return it. Note, this may not return anything if the value in the file does not terminate with a newline.</dd>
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
