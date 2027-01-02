---
title: "MAB2::Parser::Disk(3)"
name: "mab2-parser-disk"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mab2-parser-disk/"
description: "MAB2::Parser::Disk – MAB2 Diskette format parser"
---

<p>MAB2::Parser::Disk – MAB2 Diskette format parser</p> <h2>SYNOPSIS</h2>
<p>MAB2::Parser::Disk is a parser for MAB2 Diskette records.</p><p>MAB2::Parser::Disk expects UTF-8 encoded files as input. Otherwise provide a filehande with a specified I/O layer.</p><pre><code>    use MAB2::Parser::Disk;
    my $parser = MAB2::Parser::Disk-&gt;new( $filename );
    while ( my $record_hash = $parser-&gt;next() ) {
        # do something        
    }</code></pre><h2>Arguments</h2>
<dl> 
<dt>&quot;file&quot;</dt> 
<dd>Path to file with MAB2 Diskette records.</dd> 
<dt>&quot;fh&quot;</dt> 
<dd>Open filehandle for file with MAB2 Diskette records.</dd>
</dl> <h2>METHODS</h2> <h3>new($filename | $filehandle)</h3> <h3><b>next()</b></h3>
<p>Reads the next record from MAB2 input stream. Returns a Perl hash.</p> <h3>_decode($record)</h3>
<p>Deserialize a raw MAB2 record to an ARRAY of ARRAYs.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Importer::MAB2.</p> <h2>AUTHOR</h2>
<p>Johann Rolschewski &lt;jorol@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Johann Rolschewski.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
