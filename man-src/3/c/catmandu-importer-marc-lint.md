---
title: "Catmandu::Importer::MARC::Lint(3)"
name: "catmandu-importer-marc-lint"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-importer-marc-lint/"
description: "Catmandu::Importer::MARC::Lint – Package that imports USMARC records validated with MARC::Lint"
---

<p>Catmandu::Importer::MARC::Lint – Package that imports USMARC records validated with MARC::Lint</p> <h2>SYNOPSIS</h2>
<pre><code>    # From the command line
    $ catmandu convert MARC --type Lint --fix "marc_map('245a','title')" &lt; /foo/data.mrc
    # From perl
    use Catmandu;
    # import records from file
    my $importer = Catmandu-&gt;importer('MARC',file =&gt; '/foo/data.mrc', type =&gt; 'Lint');
    my $fixer    = Catmandu-&gt;fixer("marc_map('245a','title')");
    $importer-&gt;each(sub {
        my $item = shift;
        ...
    });
    # or using the fixer
    $fixer-&gt;fix($importer)-&gt;each(sub {
        my $item = shift;
        printf "title: %s\n" , $item-&gt;{title};
    });</code></pre><h2>DESCRIPTION</h2>
<p>All items produced with the Catmandu::Importer::MARC::Lint importer contain three keys:</p>

<pre>     '_id'    : the system identifier of the record (usually the 001 field)
     'record' : an ARRAY of ARRAYs containing the record data
     'lint'   : the output of MARC::Lint's check_record on the MARC record
</pre> <h2>CONFIGURATION</h2>
<dl> 
<dt>id</dt> 
<dd>The MARC field which contains the system id (default: 001)</dd> 
<dt>file</dt> 
<dd>Read input from a local file given by its path. Alternatively a scalar reference can be passed to read from a string.</dd> 
<dt>fh</dt> 
<dd>Read input from an IO::Handle. If not specified, Catmandu::Util::io is used to create the input stream from the &quot;file&quot; argument or by using STDIN.</dd> 
<dt>encoding</dt> 
<dd>Binmode of the input stream &quot;fh&quot;. Set to &quot;:utf8&quot; by default.</dd> 
<dt>fix</dt> 
<dd>An ARRAY of one or more fixes or file scripts to be applied to imported items.</dd>
</dl> <h2>METHODS</h2>
<p>Every Catmandu::Importer is a Catmandu::Iterable all its methods are inherited.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Importer, Catmandu::Iterable</p>
