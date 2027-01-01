---
title: "Catmandu::Exporter(3)"
name: "catmandu-exporter"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-exporter/"
description: "Catmandu::Exporter – Namespace for packages that can export"
---

<p>Catmandu::Exporter – Namespace for packages that can export</p> <h2>SYNOPSIS</h2>
<pre><code>    # From the command line
    # JSON is an importer and YAML an exporter
    $ catmandu convert JSON to YAML &lt; data.json
    # OAI is an importer and JSON an exporter
    $ catmandu convert OAI --url http://biblio.ugent.be/oai to JSON
    # From Perl
    use Catmandu;
    my $importer = Catmandu-&gt;importer('JSON', file =&gt; 'data.json');
    my $exporter = Catmandu-&gt;exporter('YAML');
    $exporter-&gt;add({ record =&gt; "one"});
    $exporter-&gt;add_many([ { record =&gt; "one" } , { record =&gt; "two" } ]);
    $exporter-&gt;add_many($importer);
    $exporter-&gt;commit;
    undef($exporter); # Clean up memory</code></pre><h2>DESCRIPTION</h2>
<p>A Catmandu::Exporter is a Perl package that can export data into JSON, YAML, XML or many other formats. By default, data is to STDOUT. Optionally provide a &quot;file&quot; or &quot;fh&quot; parameter to write to a file, string, or handle.</p>
<p>Every Catmandu::Exporter is a Catmandu::Fixable thus provides a &quot;fix&quot; parameter and method to apply fixes to exported items:</p>

<pre>    my $exporter = Catmandu-&gt;exporter('JSON', fix =&gt; ['upcase(title)']);
    # This will be printed to STDOUT like: {&quot;title&quot;:&quot;MY TITLE&quot;}
    $exporter-&gt;add({ title =&gt; &quot;my title&quot;});
</pre>
<p>Every Catmandu::Exporter is a Catmandu::Addable thus inherits the methods &quot;add&quot; and &quot;add_many&quot;.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>file</dt> 
<dd>Write output to a local file given by its path or file handle. Alternatively a scalar reference can be passed to write to a string and a code reference can be used to write to a callback function.</dd> 
<dt>fh</dt> 
<dd>Write the output to an IO::Handle. If not specified, Catmandu::Util::io is used to create the output handle from the &quot;file&quot; argument or by using STDOUT. <p>It is the task of the Perl programmer to close any opened IO::Handles. Catmandu will not do this by itself.</p> </dd> 
<dt>encoding</dt> 
<dd>Binmode of the output stream &quot;fh&quot;. Set to &quot;&quot;:utf8&quot;&quot; by default.</dd> 
<dt>fix</dt> 
<dd>An ARRAY of one or more fixes or file scripts to be applied to exported items.</dd>
</dl> <h2>METHODS</h2> <h3>add</h3>
<p>Adds one item to be exported.</p> <h3>add_many</h3>
<p>Adds many items to be exported. This can be either an ARRAY-ref or an Catmandu::Iterator. Returns a true value when the export was successful or undef on error.</p> <h3>count</h3>
<p>Returns the number of items exported by this Catmandu::Exporter.</p> <h3>log</h3>
<p>Returns the current logger.</p> <h3>commit</h3>
<p>Commit all buffers to the output handle.</p> <h2>CODING</h2>
<p>Create your own exporter by creating a Perl package in the Catmandu::Exporter namespace that implements &quot;Catmandu::Exporter&quot;. Basically, you need to create a method add which writes a Perl hash to a file handle:</p>

<pre>    package Catmandu::Exporter::Foo;
    use Catmandu::Sane;
    use Moo;
    with 'Catmandu::Exporter'
    sub add {
        my ($self, $data) = @_;
        my $fh = $self-&gt;fh;
        $fh-&gt;print( &quot;Hello, World!&quot;);
    }
    sub commit {
        my ($self) = @_;
        # this will be called at the end of the record stream
    }
    1;
</pre>
<p>This exporter can be called from the command line as:</p>

<pre>    $ catmandu convert JSON to Foo &lt; data.json
</pre>
<p>Or, via Perl</p>

<pre>    use Catmandu;
    my $exporter = Catmandu-&gt;exporter('Foo', file =&gt; &quot;/tmp/output.txt&quot;);
    $exporter-&gt;add({test =&gt; 123});
    $exporter-&gt;commit;
    undef($exporter);
</pre> <h2>SEE ALSO</h2>
<p>See function export_to_string in module Catmandu.</p>
<p>The exporters Catmandu::Exporter::JSON, Catmandu::Exporter::YAML, Catmandu::Exporter::CSV, and Catmandu::Exporter::Text are included in Catmandu core.</p>
<p>See Catmandu::Importer for the opposite action.</p>
