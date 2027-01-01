---
title: "Catmandu::Exporter::TSV(3)"
name: "catmandu-exporter-tsv"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-exporter-tsv/"
description: "Catmandu::Exporter::TSV – a tab-delimited TSV exporter"
---

<p>Catmandu::Exporter::TSV – a tab-delimited TSV exporter</p> <h2>SYNOPSIS</h2>
<pre><code>    # From the command line
    # Provide a hint to the exporter which fields to export from the JSON
    # input. By default the TSV exporter will export the fields that are
    # found in the first JSON record.
    $ catmandu convert JSON to TSV --fields "id,title,year" &lt; data.json
    # In a Perl script
    use Catmandu;
    my $exporter = Catmandu-&gt;exporter(
                'TSV',
                fix =&gt; 'myfix.txt',
                fields =&gt; "f1,f2,f3",
                header =&gt; 1);
    my $exporter = Catmandu-&gt;exporter(
                'TSV',
                fields =&gt; [qw(f1 f2 f3)]);
    $exporter-&gt;add_many($arrayref);
    $exporter-&gt;add_many($iterator);
    $exporter-&gt;add_many(sub { });
    $exporter-&gt;add($hashref);
    printf "exported %d items\n" , $exporter-&gt;count;</code></pre><h2>DESCRIPTION</h2>
<p>This &quot;Catmandu::Exporter&quot; exports items as rows with tab-separated values (TSV). A header line with field names will be included if option &quot;header&quot; is set. See Catmandu::TabularExporter on how to configure the field mapping and column names. Newlines and tabulator values in field values are escaped as &quot;\n&quot;, &quot;\r&quot;, and &quot;\t&quot;.</p>
<p>Hint: by default, the exporter will output all the fields that are found in the first record of the data input. This can be changed by setting the &quot;fields&quot; option of the exporter.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>file</dt> 
<dd>Write output to a local file given by its path or file handle. Alternatively a scalar reference can be passed to write to a string and a code reference can be used to write to a callback function.</dd> 
<dt>fh</dt> 
<dd>Write the output to an IO::Handle. If not specified, Catmandu::Util::io is used to create the output handle from the &quot;file&quot; argument or by using STDOUT.</dd> 
<dt>fix</dt> 
<dd>An ARRAY of one or more fixes or file scripts to be applied to exported items.</dd> 
<dt>encoding</dt> 
<dd>Binmode of the output stream &quot;fh&quot;. Set to &quot;&quot;:utf8&quot;&quot; by default.</dd> 
<dt>fields</dt> 
<dd>See Catmandu::TabularExporter.</dd> 
<dt>columns</dt> 
<dd>See Catmandu::TabularExporter.</dd> 
<dt>header</dt> 
<dd>Include a header line with column names. Enabled by default.</dd> 
<dt>sep_char</dt> 
<dd>Column separator (&quot;tab&quot; by default)</dd>
</dl> <h2>METHODS</h2>
<p>See Catmandu::TabularExporter, Catmandu::Exporter, Catmandu::Addable, Catmandu::Fixable, Catmandu::Counter, and Catmandu::Logger for a full list of methods.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Importer::TSV</p>
