---
title: "Catmandu::Importer::MARC(3)"
name: "catmandu-importer-marc"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-importer-marc/"
description: "Catmandu::Importer::MARC – Package that imports MARC data"
---

<p>Catmandu::Importer::MARC – Package that imports MARC data</p> <h2>SYNOPSIS</h2>
<pre><code>    # On the command line
    # Convert MARC to JSON (default)
    $ catmandu convert MARC &lt; /foo/bar.mrc
    # Convert MARC to MARC
    $ catmandu convert MARC to MARC &lt; /foo/bar.mrc &gt; /foo/output.mrc
    # Add fixes
    $ catmandu convert MARC to MARC --fix myfixes.txt &lt; /foo/bar.mrc &gt; /foo/output.mrc
    # Create a list of titles
    $ catmandu convert MARC to TSV --fix "marc_map(245,title); retain(title)" &lt; /foo/bar.mrc
    # Convert MARC XML
    $ catmandu convert MARC --type XML &lt; /foo/bar.xml
    # Convert ALEPH sequential
    $ catmandu convert MARC --type ALEPHSEQ &lt; /foo/bar.aleph
    # Convert on format to another format
    $ catmandu convert MARC --type ISO to MARC --type ALEPHSEQ &lt; /foo/bar.mrc &gt; /foo/bar.aleph</code></pre><h2>DESCRIPTION</h2>
<p>Catmandu::Importer::MARC is a Catmandu::Importer to import MARC records from an external source. Each record is imported as HASH containing two keys:</p>
<dl> 
<dt>&quot;_id&quot;</dt> 
<dd>the system identifier of the record (usually the 001 field)</dd> 
<dt>&quot;record&quot;</dt> 
<dd>an ARRAY of ARRAYs containing the record data</dd>
</dl> <h2>EXAMPLE ITEM</h2>
<pre> {
    record =&gt; [
      [
        '001',
        undef,
        undef,
        '_',
        'fol05882032 '
      ],
      [
        '245',
        '1',
        '0',
        'a',
        'Cross-platform Perl /',
        'c',
        'Eric F. Johnson.'
      ],
    ],
    _id' =&gt; 'fol05882032'
 }
</pre> <h2>METHODS</h2>
<p>This module inherits all methods of Catmandu::Importer and by this Catmandu::Iterable.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>file</dt> 
<dd>Read input from a local file given by its path. Alternatively a scalar reference can be passed to read from a string.</dd> 
<dt>fh</dt> 
<dd>Read input from an IO::Handle. If not specified, Catmandu::Util::io is used to create the input stream from the &quot;file&quot; argument or by using STDIN.</dd> 
<dt>fix</dt> 
<dd>An ARRAY of one or more fixes or file scripts to be applied to imported items.</dd> 
<dt>type</dt> 
<dd>The MARC format to parse. The following MARC parsers are available:  <pre>  ISO: L&lt;Catmandu::Importer::MARC::ISO&gt; (default) - a strict ISO 2709 parser
  RAW: L&lt;Catmandu::Importer::MARC::RAW&gt; - a loose ISO 2709 parser that skips faulty records
  ALEPHSEQ: L&lt;Catmandu::Importer::MARC::ALEPHSEQ&gt; - a parser for Ex Libris Aleph sequential files
  Line: L&lt;Catmandu::Importer::MARC::Line&gt; - a parser for Index Data's MARC Line format
  Lint: L&lt;Catmandu::Importer::MARC::Lint&gt; - a MARC syntax checker
  MicroLIF: L&lt;Catmandu::Importer::MARC::MicroLIF&gt; - a parser for the MicroLIF format
  MARCMaker: L&lt;Catmandu::Importer::MARC::MARCMaker&gt; - a parser for MARCMaker/MARCBreaker records
  MiJ: L&lt;Catmandu::Importer::MARC::MiJ&gt; (MARC in JSON) - a parser for the MARC-in-JSON format
  XML: L&lt;Catmandu::Importer::MARC::XML&gt; - a parser for the MARC XML format
    </pre> </dd> 
<dt>skip_errors</dt> 
<dd>If set, then any errors when parsing MARC input will be skipped and ignored. Use the debug setting of catmandu to view all error messages:  <pre>  $ catmandu -D convert MARC --skip_errors 1 &lt; /foo/bar.mrc
    </pre> </dd> 
<dt>&lt;other&gt;</dt> 
<dd>Every MARC importer can have its own options. Check the documentation of the specific importer.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Catmandu::Exporter::MARC</p>
