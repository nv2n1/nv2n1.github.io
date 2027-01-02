---
title: "Catmandu::Importer::SRU::Parser::struct(3)"
name: "catmandu-importer-sru-parser-struct"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-importer-sru-parser-struct/"
description: "Catmandu::Importer::SRU::Parser::struct – transform SRU responses into structured XML records"
---

<p>Catmandu::Importer::SRU::Parser::struct – transform SRU responses into structured XML records</p> <h2>SYNOPSIS</h2>
<pre><code>    my $importer = Catmandu::Importer::SRU-&gt;new(
        base   =&gt; $base,
        query  =&gt; $query,
        parser =&gt; 'struct'
    );</code></pre><h2>DESCRIPTION</h2>
<p>Each SRU response record will be transformed into order-preserving, structured XML as defined by XML::Struct.</p> <h2>CONFIGURATION</h2>
<p>Options of XML::Struct::Reader are not supported. As workaround wrap the reader as following, if needed:</p>

<pre>    my $reader = XML::Struct::Reader-&gt;new( %options );
    my $importer = Catmandu::Importer::SRU-&gt;new(
        base   =&gt; $base,
        query  =&gt; $query,
        parser =&gt; sub {
            $reader-&gt;readDocument(
                XML::LibXML::Reader-&gt;new( string =&gt; $_[0]-&gt;{recordData} )
            );
        },
    );
</pre> <h2>AUTHOR</h2>
<p>Jakob Voss &quot;voss@gbv.de&quot;</p>
