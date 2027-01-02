---
title: "MARC::Parser::XML(3)"
name: "marc-parser-xml"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marc-parser-xml/"
description: "MARC::Parser::XML – Parser for MARC XML records"
---

<p>MARC::Parser::XML – Parser for MARC XML records</p> <h2>SYNOPSIS</h2>
<pre><code>    use MARC::Parser::XML;
    my $parser = MARC::Parser::XML-&gt;new( 't/marc.xml' );
    while ( my $record = $parser-&gt;next() ) { 
        # do something ...
    }</code></pre><h2>DESCRIPTION</h2>
<p>MARC::Parser::XML is a lightweight, fault tolerant parser for MARC XML records. Tags, indicators and subfield codes are not validated against the MARC standard. The resulting data structure is optimized for usage with the Catmandu data tool kit.</p> <h2>MARC</h2>
<p>The MARC record is parsed into an ARRAY of ARRAYs:</p>

<pre>    $record = [
            [ 'LDR', undef, undef, '_', '00661nam  22002538a 4500' ],
            [ '001', undef, undef, '_', 'fol05865967 ' ],
            ...
            [   '245', '1', '0', 'a', 'Programming Perl /',
                'c', 'Larry Wall, Tom Christiansen &amp; Jon Orwant.'
            ],
            ...
        ];
</pre> <h2>METHODS</h2> <h3>new($file|$fh|$xml)</h3>
<p><i>Configuration</i></p>
<dl> 
<dt>&quot;file&quot;</dt> 
<dd>Path to file with MARC XML records.</dd> 
<dt>&quot;fh&quot;</dt> 
<dd>Open filehandle for MARC XML records.</dd> 
<dt>&quot;xml&quot;</dt> 
<dd>XML string.</dd>
</dl> <h3><b>next()</b></h3>
<p>Reads the next record from MARC input.</p> <h3>_decode($record)</h3>
<p>Deserialize a raw MARC record to an ARRAY of ARRAYs.</p> <h2>AUTHOR</h2>
<p>Johann Rolschewski &lt;jorol@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2016- Johann Rolschewski</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
