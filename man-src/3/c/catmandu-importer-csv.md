---
title: "Catmandu::Importer::CSV(3)"
name: "catmandu-importer-csv"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-importer-csv/"
description: "Catmandu::Importer::CSV – Package that imports CSV data"
---

<p>Catmandu::Importer::CSV – Package that imports CSV data</p> <h2>SYNOPSIS</h2>
<pre><code>    # From the command line
    # convert a CSV file to JSON
    catmandu convert CSV to JSON &lt; journals.csv
    # set column names if CSV file has no header line
    echo '12157,"The Journal of Headache and Pain",2193-1801' | \
      catmandu convert CSV --header 0 --fields 'id,title,issn' to YAML
    
    # set field separator and quote character 
    echo '12157;$The Journal of Headache and Pain$;2193-1801' | \
      catmandu convert CSV --header 0 --fields 'id,title,issn' --sep_char ';' --quote_char '$' to XLSX --file journal.xlsx
    # In a Perl script
    use Catmandu;
    my $importer = Catmandu-&gt;importer('CSV', file =&gt; "/foo/bar.csv");
    my $n = $importer-&gt;each(sub {
        my $hashref = $_[0];
        # ...
    });</code></pre><h2>DESCRIPTION</h2>
<p>The package imports comma-separated values (CSV). The object fields are read from the CSV header line or given via the &quot;fields&quot; parameter. Strings in CSV are quoted by &quot;quote_char&quot; and fields are separated by &quot;sep_char&quot;.</p> <h2>CONFIGURATION</h2>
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
<dd>Column separator (&quot;,&quot; by default)</dd> 
<dt>quote_char</dt> 
<dd>Quotation character (&quot;&quot;&quot; by default)</dd> 
<dt>escape_char</dt> 
<dd>Character for escaping inside quoted field (&quot;&quot;&quot; by default)</dd> 
<dt>allow_loose_quotes</dt> 
 
<dt>allow_loose_escapes</dt> 
<dd>Allow common bad-practice in CSV escaping</dd>
</dl> <h2>METHODS</h2>
<p>Every Catmandu::Importer is a Catmandu::Iterable all its methods are inherited. The methods are not idempotent: CSV streams can only be read once.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Exporter::CSV, Catmandu::Importer::XLS</p>
