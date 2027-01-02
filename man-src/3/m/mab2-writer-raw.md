---
title: "MAB2::Writer::RAW(3)"
name: "mab2-writer-raw"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mab2-writer-raw/"
description: "MAB2::Writer::RAW – MAB2 RAW format serializer"
---

<p>MAB2::Writer::RAW – MAB2 RAW format serializer</p> <h2>SYNOPSIS</h2>
<p>MAB2::Writer::RAW is a MAB2 serializer.</p><pre><code>    use MAB2::Writer::RAW;
    my @mab_records = (
        [
          ['001', ' ', '_', '2415107-5'],
          ['331', ' ', '_', 'Code4Lib journal'],
          ['655', 'e', 'u', 'http://journal.code4lib.org/', 'z', 'kostenfrei'],
          ...
        ],
        {
          record =&gt; [
              ['001', ' ', '_', '2415107-5'],
              ['331', ' ', '_', 'Code4Lib journal'],
              ['655', 'e', 'u', 'http://journal.code4lib.org/', 'z', 'kostenfrei'],
              ...
          ]
        }
    );
    $writer = MAB2::Writer::RAW-&gt;new( fh =&gt; $fh );
    foreach my $record (@mab_records) {
        $writer-&gt;write($record);
    }</code></pre><h2>Arguments</h2>
<p>See MAB2::Writer::Handle.</p> <h2>METHODS</h2> <h3>new(file =&gt; $file | fh =&gt; $fh [, encoding =&gt; 'UTF-8'])</h3> <h3>_write_record($record)</h3> <h2>SEEALSO</h2>
<p>MAB2::Writer::Handle, Catmandu::Exporter.</p> <h2>AUTHOR</h2>
<p>Johann Rolschewski &lt;jorol@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Johann Rolschewski.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
