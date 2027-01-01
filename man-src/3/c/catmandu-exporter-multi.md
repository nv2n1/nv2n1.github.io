---
title: "Catmandu::Exporter::Multi(3)"
name: "catmandu-exporter-multi"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-exporter-multi/"
description: "Catmandu::Exporter::Multi – export you data to multiple exporters"
---

<p>Catmandu::Exporter::Multi – export you data to multiple exporters</p> <h2>SYNOPSIS</h2>
<pre><code>    # this will write both a CSV and an XLS file
    my $exporter = Catmandu::Exporter::Multi-&gt;new(exporters =&gt; [
        Catmandu::Exporter::CSV-&gt;new(file =&gt; 'mydata.csv'),
        Catmandu::Exporter::XLS-&gt;new(file =&gt; 'mydata.xls'),
    ]);
    $exporter-&gt;add({col1 =&gt; 'val1', col2 =&gt; 'val2'});
    $exporter-&gt;commit;</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::Exporter</p>
