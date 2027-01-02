---
title: "Catmandu::Importer::MODS(3)"
name: "catmandu-importer-mods"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-importer-mods/"
description: "Catmandu::Importer::MODS – Catmandu Importer for importing mods records"
---

<p>Catmandu::Importer::MODS – Catmandu Importer for importing mods records</p> <h2>SYNOPSIS</h2>
<pre><code>  use Catmandu::Importer::MODS;
  my $importer = Catmandu::Importer::MODS-&gt;new(file =&gt; "modsCollection.xml");
  my $numModsElements = $importer-&gt;each(sub{
      my $modsElement = shift; # a MODS::Element::Mods object
  });</code></pre><h2>DESCRIPTION</h2>
<p>This Catmandu::Importer reads MODS records to be processed with Catmandu. In case of a simple &quot;mods&quot; document, one MODS::Element::Mods item is imported. In case of a &quot;modsCollection&quot;, several items are imported.</p>
<p>See Catmandu::Importer, Catmandu::Iterable, Catmandu::Logger and Catmandu::Fixable for methods and options derived from these modules.</p>
<p>Make sure your files are expressed in UTF-8.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>type</dt> 
<dd>Set to &quot;xml&quot; by default, as MODS is usually expressed in XML. Use &quot;json&quot; (or provide a file with extension &quot;.json&quot;) for a custom JSON format, introduced in module MODS::Record.</dd>
</dl> <h2>SEE ALSO</h2>
<p>See Catmandu::MODS for more information about MODS and Catmandu.</p>
