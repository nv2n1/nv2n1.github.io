---
title: "Test2::Util::Table::LineBreak(3)"
name: "test2-util-table-linebreak"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-util-table-linebreak/"
description: "Test2::Util::Table::LineBreak – Break up lines for use in tables."
---

<p>Test2::Util::Table::LineBreak – Break up lines for use in tables.</p> <h2>DESCRIPTION</h2>
<p>This is meant for internal use. This package takes long lines of text and splits them so that they fit in table rows.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::Util::Table::LineBreak;
    my $lb = Test2::Util::Table::LineBreak-&gt;new(string =&gt; $STRING);
    $lb-&gt;break($SIZE);
    while (my $part = $lb-&gt;next) {
        ...
    }</code></pre><h2>SOURCE</h2>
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
