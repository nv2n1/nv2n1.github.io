---
title: "Exporter::Declare::Export(3)"
name: "exporter-declare-export"
section: "3"
letter: "e"
url: "/docs/linux/man/3-exporter-declare-export/"
description: "Exporter::Declare::Export – Base class for all export objects."
---

<p>Exporter::Declare::Export – Base class for all export objects.</p> <h2>DESCRIPTION</h2>
<p>All exports are refs, and all are blessed. This class tracks some per-export information via an inside-out objects system. All things an export may need to do, such as inject itself into a package are handled here. This allows some complicated, or ugly logic to be abstracted out of the exporter and metadata classes.</p> <h2>METHODS</h2>
<dl> 
<dt>$class-&gt;new( $ref, exported_by =&gt; $package, %data )</dt> 
<dd>Create a new export from $ref. You must specify the name of the class doing the exporting.</dd> 
<dt>$export-&gt;inject( $package, $name, @args )</dt> 
<dd>This will inject the export into $package under $name. @args are ignored in most cases. See Exporter::Declare::Export::Generator for an example where they are used.</dd> 
<dt>$package = $export-&gt;<b>exported_by()</b></dt> 
<dd>Returns the name of the package from which this export was originally exported.</dd> 
<dt>@params = $export-&gt;<b>required_specs()</b></dt> 
<dd>Documented for subclassing purposes. This should always return a list of required parameters at construction time.</dd> 
<dt>$export-&gt;<b>DESTROY()</b></dt> 
<dd>Documented for subclassing purposes. This takes care of cleanup related to storing data in an inside-out objects system.</dd>
</dl> <h2>AUTHORS</h2>
<p>Chad Granum exodist7@gmail.com</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010 Chad Granum</p>
<p>Exporter-Declare is free software; Standard perl licence.</p>
<p>Exporter-Declare is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the license for more details.</p>
