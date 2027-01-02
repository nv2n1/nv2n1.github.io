---
title: "Catmandu::Importer::RIS(3)"
name: "catmandu-importer-ris"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-importer-ris/"
description: "Catmandu::Importer::RIS – a RIS importer"
---

<p>Catmandu::Importer::RIS – a RIS importer</p> <h2>SYNOPSIS</h2>
<p>Command line interface:</p><pre><code>  catmandu convert RIS &lt; input.txt
  # Use the --human option to translate RIS tags into human readable strings
  catmandu convert RIS --human 1 &lt; input.txt
  # Provide a comma separated mapping file to translate RIS tags
  catmandu convert RIS --human mappings/my_tags.txt &lt; input.txt</code></pre><p>In Perl code:</p><pre><code>  use Catmandu::Importer::RIS;
  my $importer = Catmandu::Importer::RIS-&gt;new(file =&gt; "/foo/bar.txt");
  my $n = $importer-&gt;each(sub {
    my $hashref = $_[0];
    # ...
  });</code></pre><h2>CONFIGURATION</h2>
<dl> 
<dt>sep_char</dt> 
<dd>Set a field separator</dd> 
<dt>human</dt> 
<dd>If set to 1, then RIS tries to translate tags into human readable strings. If set to a file name, then RIS will read the file as a comma delimited lists of tag/string translations. E.g.  <pre>    catmandu convert RIS --human mappings/my_tags.txt &lt; input.txt
    </pre> <p>where mappings/my_tags.txt like:</p>  <pre>    A2,Secondary-Author 
    A3,Tertiary-Author 
    A4,Subsidiary-Author 
    AB,Abstract 
    AD,Author-Address 
    AF,Notes
    .
    .
    .
    </pre> </dd>
</dl> <h2>METHODS</h2> <h3>new(file =&gt; $filename, fh =&gt; $fh , fix =&gt; [...])</h3>
<p>Create a new RIS importer for $filename. Use STDIN when no filename is given.</p>
<p>The constructor inherits the fix parameter from Catmandu::Fixable. When given, then any fix or fix script will be applied to imported items.</p> <h3>count</h3> <h3>each(&amp;callback)</h3> <h3>...</h3>
<p>Every Catmandu::Importer is a Catmandu::Iterable all its methods are inherited.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Iterable</p>
