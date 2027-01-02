---
title: "MAB2::Parser::XML(3)"
name: "mab2-parser-xml"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mab2-parser-xml/"
description: "MAB2::Parser::XML – MAB2 XML parser"
---

<p>MAB2::Parser::XML – MAB2 XML parser</p> <h2>SYNOPSIS</h2>
<p>MAB2::Parser::XML is a parser for MAB2 XML records.</p><pre><code>    use MAB2::Parser::XML;
    my $parser = MAB2::Parser::XML-&gt;new( $filename );
    while ( my $record_hash = $parser-&gt;next() ) {
        # do something        
    }</code></pre><h2>Arguments</h2>
<dl> 
<dt>&quot;file&quot;</dt> 
<dd>Path to file with MAB2 XML records.</dd> 
<dt>&quot;fh&quot;</dt> 
<dd>Open filehandle for file with MAB2 XML records.</dd> 
<dt>&quot;string&quot;</dt> 
<dd>XML string with MAB2 XML records.</dd>
</dl> <h2>METHODS</h2> <h3>new($filename | $filehandle | $string)</h3> <h3><b>next()</b></h3>
<p>Reads the next record from MAB2 XML input stream. Returns a Perl hash.</p> <h3>_decode($record)</h3>
<p>Deserialize a MAB2 XML record to an an ARRAY of ARRAYs.</p> <h2>SEEALSO</h2>
<p>Catmandu::Importer::MAB2.</p> <h2>AUTHOR</h2>
<p>Johann Rolschewski &lt;jorol@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Johann Rolschewski.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
