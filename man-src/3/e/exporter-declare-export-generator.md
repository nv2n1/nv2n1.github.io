---
title: "Exporter::Declare::Export::Generator(3)"
name: "exporter-declare-export-generator"
section: "3"
letter: "e"
url: "/docs/linux/man/3-exporter-declare-export-generator/"
description: "Exporter::Declare::Export::Generator – Export class for exports that should be generated when imported."
---

<p>Exporter::Declare::Export::Generator – Export class for exports that should be generated when imported.</p> <h2>DESCRIPTION</h2>
<p>Export class for exports that should be generated when imported.</p> <h2>OVERRIDEN METHODS</h2>
<dl> 
<dt>$class-&gt;new( $ref, $ref, exported_by =&gt; $package, type =&gt; $type, %data )</dt> 
<dd>You must specify the type as 'sub' or 'variable'.</dd> 
<dt>$export-&gt;inject( $package, $name, @args )</dt> 
<dd>Calls <b>generate()</b> with @args to create a generated export. The new export is then injected.</dd>
</dl> <h2>ADDITIONAL METHODS</h2>
<dl> 
<dt>$new = $export-&gt;generate( $import_class, @args )</dt> 
<dd>Generates a new export object.</dd> 
<dt>$type = $export-&gt;<b>type()</b></dt> 
<dd>Returns the type of object to be generated (sub or variable)</dd>
</dl> <h2>AUTHORS</h2>
<p>Chad Granum exodist7@gmail.com</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010 Chad Granum</p>
<p>Exporter-Declare is free software; Standard perl licence.</p>
<p>Exporter-Declare is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the license for more details.</p>
