---
title: "Catmandu::Importer::MAB2(3)"
name: "catmandu-importer-mab2"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-importer-mab2/"
description: "Catmandu::Importer::MAB2 – Package that imports MAB2 data"
---

<p>Catmandu::Importer::MAB2 – Package that imports MAB2 data</p> <h2>SYNOPSIS</h2>
<pre><code>    use Catmandu::Importer::MAB2;
    my $importer = Catmandu::Importer::MAB2-&gt;new(file =&gt; "./t/mab2.dat", type=&gt; "raw");
    my $n = $importer-&gt;each(sub {
        my $hashref = $_[0];
        # ...
    });</code></pre><p>To convert between MAB2 syntax variants with the catmandu command line client:</p><pre><code>    catmandu convert MAB2 --type raw to MAB2 --type xml &lt; mab2.dat</code></pre><h2>MAB2</h2>
<p>The parsed MAB2 record is a HASH containing two keys '_id' containing the 001 field (or the system identifier of the record) and 'record' containing an ARRAY of ARRAYs for every field:</p>

<pre> {
  'record' =&gt; [
                [
                    '001',
                    ' ',
                    '_',
                    'fol05882032 '
                ],
                [
                    245,
                    'a',
                    'a',
                    'Cross-platform Perl /',
                    'c',
                    'Eric F. Johnson.'
                ],
        ],
  '_id' =&gt; 'fol05882032'
 }
</pre> <h2>METHODS</h2>
<p>This module inherits all methods of Catmandu::Importer and by this Catmandu::Iterable.</p> <h2>CONFIGURATION</h2>
<p>In addition to the configuration provided by Catmandu::Importer (&quot;file&quot;, &quot;fh&quot;, etc.) the importer can be configured with the following parameters:</p>
<dl> 
<dt>type</dt> 
<dd>Describes the MAB2 syntax variant. Supported values (case ignored) include the default value &quot;xml&quot; for MABxml, &quot;disk&quot; for human-readable MAB2 serialization (&quot;Diskettenformat&quot;) or &quot;raw&quot; for data-exchange MAB2 serialization (&quot;Bandformat&quot;).</dd>
</dl> <h2>AUTHOR</h2>
<p>Johann Rolschewski &lt;jorol@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Johann Rolschewski.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
