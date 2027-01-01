---
title: "Catmandu::Importer::Null(3)"
name: "catmandu-importer-null"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-importer-null/"
description: "Catmandu::Importer::Null – Null importer used for testing purposes"
---

<p>Catmandu::Importer::Null – Null importer used for testing purposes</p> <h2>SYNOPSIS</h2>
<pre><code>    # From the command line
    catmandu convert Null --fix 'add_field(foo,bar)'   
    # creates { "foo": "bar" }
    # In a Perl script
    use Catmandu;
    my $importer = Catmandu-&gt;importer('Null');
    my $n = $importer-&gt;each(sub {
        my $hashref = $_[0];
        # ...
    });</code></pre><h2>DESCRIPTION</h2>
<p>The importer generates one empty record and then exists. This importer can be used to test fix functions, generating a single record.</p> <h2>METHODS</h2>
<p>Every Catmandu::Importer is a Catmandu::Iterable all its methods are inherited.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Exporter::Null</p>
