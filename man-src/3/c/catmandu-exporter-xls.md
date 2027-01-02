---
title: "Catmandu::Exporter::XLS(3)"
name: "catmandu-exporter-xls"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-exporter-xls/"
description: "Catmandu::Exporter::XLS – Package that exports XLS files"
---

<p>Catmandu::Exporter::XLS – Package that exports XLS files</p> <h2>SYNOPSIS</h2>
<pre><code>    # On the command line
    $ printf "a,b,c\n1,2,3" | catmandu convert CSV to XLS --file test.xls
    $ printf "a,b,c\n1,2,3" | catmandu convert CSV to XLS --file test.xls --header 0
    $ printf "a,b,c\n1,2,3" | catmandu convert CSV to XLS --file test.xls --fields a,c
    $ printf "a,b,c\n1,2,3" | catmandu convert CSV to XLS --file test.xls --fields a,c --columns ALPHA,CHARLIE
    # Or in Perl
    use Catmandu::Exporter::XLS;
    my $exporter = Catmandu::Exporter::XLS-&gt;new(
                file =&gt; 'test.xls',
                fields =&gt; 'a,b,c',
                columns =&gt; 'ALPHA,BRAVO,CHARLIE',
                header =&gt; 1);
    $exporter-&gt;add({a =&gt; 1, b =&gt; 2, c =&gt; 3});
    $exporter-&gt;add_many($arrayref);
    $exporter-&gt;commit;
    printf "exported %d objects\n" , $exporter-&gt;count;</code></pre><h2>DESCRIPTION</h2>
<p>Catmandu exporter for Excel XLS files.</p> <h2>METHODS</h2>
<p>See Catmandu::Exporter, Catmandu::Addable, Catmandu::Fixable, Catmandu::Counter, and Catmandu::Logger for a full list of methods.</p> <h2>CONFIGURATION</h2>
<p>In addition to the configuration provided by Catmandu::Exporter (&quot;file&quot;, &quot;fh&quot;, etc.) the importer can be configured with the following parameters:</p>
<dl> 
<dt>header</dt> 
<dd>Include a header line with column names, if set to 1 (default).</dd> 
<dt>fields</dt> 
<dd>List of fields to be used as columns, given as array reference or comma-separated string</dd> 
<dt>columns</dt> 
<dd>List of custom column names, given as array reference or comma-separated list.</dd> 
<dt>collect_fields</dt> 
<dd>This option will first read the complete stream to create a complete list of fields to export. When this option is not set, only the fields of the first record (or the ones provided in the &quot;fields&quot; option will be exported).</dd>
</dl> <h2>SEE ALSO</h2>
<p>Catmandu::Exporter::CSV, Catmandu::Exporter::XLSX.</p>
