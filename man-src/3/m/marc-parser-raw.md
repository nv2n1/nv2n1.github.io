---
title: "MARC::Parser::RAW(3)"
name: "marc-parser-raw"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marc-parser-raw/"
description: "MARC::Parser::RAW – Parser for ISO 2709 encoded MARC records"
---

<p>MARC::Parser::RAW – Parser for ISO 2709 encoded MARC records</p> <h2>SYNOPSIS</h2>
<pre><code>    use MARC::Parser::RAW;
    my $parser = MARC::Parser::RAW-&gt;new( $file );
    while ( my $record = $parser-&gt;next() ) {
        # do something        
    }</code></pre><h2>DESCRIPTION</h2>
<p>MARC::Parser::RAW is a lightweight, fault tolerant parser for ISO 2709 encoded MARC records. Tags, indicators and subfield codes are not validated against the MARC standard. Record length from leader and field lengths from the directory are ignored. Records with a faulty structure will be skipped with a warning. The resulting data structure is optimized for usage with the Catmandu data tool kit.</p>
<p>MARC::Parser::RAW expects UTF-8 encoded files as input. Otherwise provide a filehande with a specified I/O layer or specify encoding.</p> <h2>MARC</h2>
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
</pre> <h2>METHODS</h2> <h3>new($file|$fh|$scalarref [, $encoding])</h3>
<p><i>Configuration</i></p>
<dl> 
<dt>&quot;file&quot;</dt> 
<dd>Path to file with raw MARC records.</dd> 
<dt>&quot;fh&quot;</dt> 
<dd>Open filehandle for raw MARC records.</dd> 
<dt>&quot;scalarref&quot;</dt> 
<dd>Reference to scalar with raw MARC records.</dd> 
<dt>&quot;encoding&quot;</dt> 
<dd>Set encoding. Default: UTF-8. Optional.</dd>
</dl> <h3><b>next()</b></h3>
<p>Reads the next record from MARC input stream. Returns a Perl hash.</p> <h3>_decode($record)</h3>
<p>Deserialize a raw MARC record to an ARRAY of ARRAYs.</p> <h3>_field($field)</h3>
<p>Split MARC field string in individual components.</p> <h2>AUTHOR</h2>
<p>Johann Rolschewski &lt;jorol@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2014- Johann Rolschewski</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEEALSO</h2>
<p>Catmandu, Catmandu::Importer::MARC.</p> <h2>ACKNOWLEDGEMENT</h2>
<p>The parser methods are adapted from Marc Chantreux's MARC::MIR module.</p>
