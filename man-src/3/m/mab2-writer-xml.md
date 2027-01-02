---
title: "MAB2::Writer::XML(3)"
name: "mab2-writer-xml"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mab2-writer-xml/"
description: "MAB2::Writer::XML – MAB2 XML format serializer"
---

<p>MAB2::Writer::XML – MAB2 XML format serializer</p> <h2>SYNOPSIS</h2>
<p>MAB2::Writer::XML is a MAB2 XML serializer.</p><pre><code>    use MAB2::Writer::XML;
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
    my $writer = MAB2::Writer::XML-&gt;new( fh =&gt; $fh, xml_declaration =&gt; 1, collection =&gt; 1 );
    
    $writer-&gt;start();
    foreach my $record (@mab_records) {
        $writer-&gt;write($record);
    }
    $writer-&gt;end();</code></pre><h2>Arguments</h2>
<dl> 
<dt>&quot;xml_declaration&quot;</dt> 
<dd>Write XML declaration. Set to 0 or 1. Default: 0. Optional.</dd> 
<dt>&quot;collection&quot;</dt> 
<dd>Wrap records in collection element (&lt;datei&gt;). Set to 0 or 1. Default: 0. Optional.</dd>
</dl>
<p>See also MAB2::Writer::Handle.</p> <h2>METHODS</h2> <h3>new(file =&gt; $file | fh =&gt; $fh [, xml_declaration =&gt; 1, collection =&gt; 1, encoding =&gt; 'UTF-8'])</h3> <h3><b>start()</b></h3>
<p>Writes XML declaration and/or start element for a collection.</p> <h3><b>_write_record()</b></h3> <h3><b>end()</b></h3>
<p>Writes end element for the collection.</p> <h2>SEEALSO</h2>
<p>MAB2::Writer::Handle, Catmandu::Exporter.</p> <h2>AUTHOR</h2>
<p>Johann Rolschewski &lt;jorol@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Johann Rolschewski.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
