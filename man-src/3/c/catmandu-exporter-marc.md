---
title: "Catmandu::Exporter::MARC(3)"
name: "catmandu-exporter-marc"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-exporter-marc/"
description: "Catmandu::Exporter::MARC – Exporter for MARC records"
---

<p>Catmandu::Exporter::MARC – Exporter for MARC records</p> <h2>SYNOPSIS</h2>
<pre><code>  # Convert MARC to MARC
  $ catmandu convert MARC to MARC &lt; /foo/bar.mrc &gt; /foo/output.mrc
  # Add fixes
  $ catmandu convert MARC to MARC --fix myfixes.txt &lt; /foo/bar.mrc &gt; /foo/output.mrc
  # Convert on format to another format
  $ catmandu convert MARC --type ISO to MARC --type ALEPHSEQ &lt; /foo/bar.mrc &gt; /foo/bar.aleph</code></pre><h2>DESCRIPTION</h2>
<p>Catmandu::Exporter::MARC is a Catmandu::Exporter to serialize (write) MARC records to a file or the standard output.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>file</dt> 
<dd>Write output to a local file given by its path or file handle. Alternatively a scalar reference can be passed to write to a string and a code reference can be used to write to a callback function.</dd> 
<dt>fh</dt> 
<dd>Write the output to an IO::Handle. If not specified, Catmandu::Util::io is used to create the output handle from the &quot;file&quot; argument or by using STDOUT.</dd> 
<dt>fix</dt> 
<dd>An ARRAY of one or more fixes or file scripts to be applied to exported items.</dd> 
<dt>type</dt> 
<dd>The MARC format to export. The following MARC exporters are available:  <pre>  ISO: L&lt;Catmandu::Exporter::MARC::ISO&gt; (default) - a strict ISO 2709 exporter
  ALEPHSEQ: L&lt;Catmandu::Exporter::MARC::ALEPHSEQ&gt; - an exporter for Ex Libris Aleph sequential files
  Line: L&lt;Catmandu::Exporter::MARC::Line&gt; - an exporter for Index Data's MARC Line format
  MARCMaker: L&lt;Catmandu::Exporter::MARC::MARCMaker&gt; - an exporter for MARCMaker/MARCBreaker records
  MiJ: L&lt;Catmandu::Exporter::MARC::MiJ&gt; (MARC in JSON) - an export for the MARC-in-JSON format
  XML: L&lt;Catmandu::Exporter::MARC::XML&gt; - an exporter for the MARC XML format
    </pre> </dd> 
<dt>skip_errors</dt> 
<dd>If set, then any errors when parsing MARC output will be skipped and ignored. Use the debug setting of catmandu to view all error messages:  <pre>  $ catmandu -D convert MARC to MARC --skip_errors 1 --fix myfixes.txt &lt; /foo/bar.mrc
    </pre> </dd> 
<dt>&lt;other&gt;</dt> 
<dd>Every MARC importer can have its own options. Check the documentation of the specific importer.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Catmandu::Importer::MARC</p>
