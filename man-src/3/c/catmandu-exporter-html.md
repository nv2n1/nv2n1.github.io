---
title: "Catmandu::Exporter::HTML(3)"
name: "catmandu-exporter-html"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-exporter-html/"
description: "Catmandu::Exporter::HTML – a HTML exporter"
---

<p>Catmandu::Exporter::HTML – a HTML exporter</p> <h2>SYNOPSIS</h2>
<pre><code>    # From the commandline
    $ catmandu convert HTML --fix myfixes to HTML &lt; ex/test.html
    # From Perl
    use Catmandu;
    # Print to STDOUT
    my $exporter = Catmandu-&gt;exporter('HTML');
    $exporter-&gt;add_many($arrayref);
    $exporter-&gt;add_many($iterator);
    $exporter-&gt;add_many(sub { });
    $exporter-&gt;add($hashref);
    printf "exported %d objects\n" , $exporter-&gt;count;
    # Get an array ref of all records exported
    my $data = $exporter-&gt;as_arrayref;</code></pre><h2>DESCRIPTION</h2>
<p>This is a Catmandu::Exporter for converting Perl into HTML.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Importer::LIDO, HTML::TokeParser</p>
