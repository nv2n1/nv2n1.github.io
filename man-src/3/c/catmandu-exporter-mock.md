---
title: "Catmandu::Exporter::Mock(3)"
name: "catmandu-exporter-mock"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-exporter-mock/"
description: "Catmandu::Exporter::Mock – a exporter that doesn't export anything"
---

<p>Catmandu::Exporter::Mock – a exporter that doesn't export anything</p> <h2>SYNOPSIS</h2>
<pre><code>    # From the commandline
    $ catmandu convert JSON --fix myfixes to Mock &lt; /tmp/data.json
    # From Perl
    use Catmandu;
    # Print to STDOUT
    my $exporter = Catmandu-&gt;exporter('Mock',fix =&gt; 'myfix.txt');
    $exporter-&gt;add_many($arrayref);
    $exporter-&gt;add_many($iterator);
    $exporter-&gt;add_many(sub { });
    $exporter-&gt;add($hashref);
    printf "exported %d items\n" , $exporter-&gt;count;
    # Get an array ref of all records exported
    my $data = $exporter-&gt;as_arrayref;</code></pre><h2>DESCRIPTION</h2>
<p>This exporter exports nothing and can be used as in situations where you e.g. export data from a fix. Other the Null exporter, the Mock exporter will keep an internal array of all the records exported which can be retrieved with the 'as_arrayref' method.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Exporter::Null</p>
