---
title: "Catmandu::Importer::MARC::Record(3)"
name: "catmandu-importer-marc-record"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-importer-marc-record/"
description: "Catmandu::Importer::MARC::Record – Package that imports an array of MARC::Record"
---

<p>Catmandu::Importer::MARC::Record – Package that imports an array of MARC::Record</p> <h2>SYNOPSIS</h2>
<pre><code>    # From perl
    use Catmandu;
    use MARC::Record;
    my $record = MARC::Record-&gt;new();
    my $field = MARC::Field-&gt;new('245','','','a' =&gt; 'My title.');
    $record-&gt;append_fields($field);
    # import records from file
    my $importer = Catmandu-&gt;importer('MARC',file =&gt; '/foo/data.mrc' , records =&gt; [$record]);
    my $fixer    = Catmandu-&gt;fixer("marc_map('245a','title')");
    $importer-&gt;each(sub {
        my $item = shift;
        ...
    });
    # or using the fixer
    $fixer-&gt;fix($importer)-&gt;each(sub {
        my $item = shift;
        printf "title: %s\n" , $item-&gt;{title};
    });</code></pre><h2>METHODS</h2> <h3>new(records =&gt; [ &lt;Marc::Record&gt; , ... ] , id =&gt; $field)</h3>
<p>Parse an array of MARC::Record into a Catmandu::Iterable. Optionally provide an id attribute specifying the source of the system identifer '_id' field (e.g. '001').</p> <h2>INHERTED METHODS</h2> <h3>count</h3> <h3>each(&amp;callback)</h3> <h3>...</h3>
<p>Every Catmandu::Importer is a Catmandu::Iterable all its methods are inherited.</p> <h2>SEE ALSO</h2>
<p>MARC::Record</p>
