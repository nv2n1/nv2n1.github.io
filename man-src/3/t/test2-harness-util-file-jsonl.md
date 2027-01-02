---
title: "Test2::Harness::Util::File::JSONL(3)"
name: "test2-harness-util-file-jsonl"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-harness-util-file-jsonl/"
description: "Test2::Harness::Util::File::JSONL – Utility class for a JSONL file (stream)"
---

<p>Test2::Harness::Util::File::JSONL – Utility class for a JSONL file (stream)</p> <h2>DESCRIPTION</h2>
<p>Subclass of Test2::Harness::Util::File and Test2::Harness::Util::File::Stream which automatically handles encoding/decoding JSONL data.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::Harness::Util::File::JSONL;
    my $jsonl = Test2::Harness::Util::File::JSONL-&gt;new(name =&gt; '/path/to/file.jsonl');
    while (1) {
        my @items = $jsonl-&gt;poll(max =&gt; 1000) or last;
        for my $item (@items) {
            ... handle $item ...
        }
    }</code></pre><p>or</p><pre><code>    use Test2::Harness::Util::File::JSONL;
    my $jsonl = Test2::Harness::Util::File::JSONL-&gt;new(name =&gt; '/path/to/file.jsonl');
    $jsonl-&gt;write({my =&gt; 'item', ... });
    ...</code></pre><h2>SEE ALSO</h2>
<p>See the base classes Test2::Harness::Util::File and Test2::Harness::Util::File::Stream for methods.</p> <h2>SOURCE</h2>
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
