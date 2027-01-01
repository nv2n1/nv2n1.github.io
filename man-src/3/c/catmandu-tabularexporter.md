---
title: "Catmandu::TabularExporter(3)"
name: "catmandu-tabularexporter"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-tabularexporter/"
description: "Catmandu::TabularExporter – base role for tabular exporters like CSV"
---

<p>Catmandu::TabularExporter – base role for tabular exporters like CSV</p> <h2>DESCRIPTION</h2>
<p>See Catmandu::Exporter for the base functionality of this role. This role adds some functionality tailored to tabular or columnar exporters.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>fields</dt> 
<dd>The fields to be mapped. Can be an arrayref, example hashref or comma separated string. If missing, the fields of the first record encountered will be used. If &quot;collect_fields&quot; is true, all fields names in the record stream will be collected first.</dd> 
<dt>columns</dt> 
<dd>Optional custom column labels. Can be an arrayref, example hashref or comma separated string.</dd> 
<dt>collect_fields</dt> 
<dd>See &quot;fields&quot; for a description. Note that this option will cause all records in the stream to be buffered in memory.</dd> 
<dt>header</dt> 
<dd>Include a header with column names. Enabled by default.</dd>
</dl>
