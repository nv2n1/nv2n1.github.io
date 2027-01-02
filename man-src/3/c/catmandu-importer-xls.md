---
title: "Catmandu::Importer::XLS(3)"
name: "catmandu-importer-xls"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-importer-xls/"
description: "Catmandu::Importer::XLS – Package that imports XLS files"
---

<p>Catmandu::Importer::XLS – Package that imports XLS files</p> <h2>SYNOPSIS</h2>
<pre><code>    # On the command line
    $ catmandu convert XLS &lt; ./t/test.xls
    $ catmandu convert XLS --header 0 &lt; ./t/test.xls
    $ catmandu convert XLS --fields 1,2,3 &lt; ./t/test.xls
    $ catmandu convert XLS --columns 1 &lt; ./t/test.xls
    $ catmandu convert XLS --worksheet 1 &lt; ./t/test.xls
    # Or in Perl
    use Catmandu::Importer::XLS;
    my $importer = Catmandu::Importer::XLS-&gt;new(file =&gt; "./t/test.xls");
    my $n = $importer-&gt;each(sub {
        my $hashref = $_[0];
        # ...
    });</code></pre><h2>DESCRIPTION</h2>
<p>Catmandu importer for XLS files.</p> <h2>METHODS</h2>
<p>This module inherits all methods of Catmandu::Importer and by this Catmandu::Iterable.</p> <h2>CONFIGURATION</h2>
<p>In addition to the configuration provided by Catmandu::Importer (&quot;file&quot;, &quot;fh&quot;, etc.) the importer can be configured with the following parameters:</p>
<dl> 
<dt>header</dt> 
<dd>By default object fields are read from the XLS header line. If no header line is avaiable object fields are named as column coordinates (A,B,C,...). Default: 1.</dd> 
<dt>fields</dt> 
<dd>Provide custom object field names as array, hash reference or comma- separated list.</dd> 
<dt>columns</dt> 
<dd>When the 'columns' option is provided, then the object fields are named as column coordinates (A,B,C,...). Default: 0.</dd> 
<dt>empty</dt> 
<dd>How to treat empty fields in the data. When the option value is 'string', the empty values will be empty strings. When the option value is 'nil', the empty values will get turned into undefined fields. When the option is 'ignore', the empty values are ignored. Default is 'string'.</dd> 
<dt>worksheet</dt> 
<dd>If the Excel workbook contains more than one worksheet, you can select a specific worksheet by its index number (0,1,2,...). Default: 0.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Catmandu::Importer, Catmandu::Iterable, Catmandu::Importer::CSV, Catmandu::Importer::XLSX.</p>
