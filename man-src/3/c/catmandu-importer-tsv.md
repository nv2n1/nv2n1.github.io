---
title: "Catmandu::Importer::TSV(3)"
name: "catmandu-importer-tsv"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-importer-tsv/"
description: "Catmandu::Importer::TSV – Package that imports tab-separated values"
---

<p>Catmandu::Importer::TSV – Package that imports tab-separated values</p> <h2>SYNOPSIS</h2>
<pre><code>    # From the command line
    # convert a TSV file to JSON
    catmandu convert TSV to JSON &lt; journals.tab
    # Or in a Perl script
    use Catmandu;
    my $importer = Catmandu-&gt;importer('TSV', file =&gt; "/foo/bar.tab");
    my $n = $importer-&gt;each(sub {
        my $hashref = $_[0];
        # ...
    });</code></pre><h2>DESCRIPTION</h2>
<p>This package imports tab-separated values (TSV). The object fields are read from the TSV header line or given via the &quot;fields&quot; parameter.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>file</dt> 
<dd>Read input from a local file given by its path. Alternatively a scalar reference can be passed to read from a string.</dd> 
<dt>fh</dt> 
<dd>Read input from an IO::Handle. If not specified, Catmandu::Util::io is used to create the input stream from the &quot;file&quot; argument or by using STDIN.</dd> 
<dt>encoding</dt> 
<dd>Binmode of the input stream &quot;fh&quot;. Set to &quot;:utf8&quot; by default.</dd> 
<dt>fix</dt> 
<dd>An ARRAY of one or more fixes or file scripts to be applied to imported items.</dd> 
<dt>fields</dt> 
<dd>List of fields to be used as columns, given as array reference, comma-separated string, or hash reference. If &quot;header&quot; is 0 and &quot;fields&quot; is &quot;undef&quot; the fields will be named by column index (&quot;0&quot;, &quot;1&quot;, &quot;2&quot;, ...).</dd> 
<dt>header</dt> 
<dd>Read fields from a header line with the column names, if set to 1 (the default).</dd> 
<dt>sep_char</dt> 
<dd>Column separator (&quot;tab&quot; by default)</dd>
</dl> <h2>METHODS</h2>
<p>Every Catmandu::Importer is a Catmandu::Iterable all its methods are inherited. The methods are not idempotent: CSV streams can only be read once.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Exporter::TSV</p>
