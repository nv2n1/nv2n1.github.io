---
title: "Exporter::Declare::Specs(3)"
name: "exporter-declare-specs"
section: "3"
letter: "e"
url: "/docs/linux/man/3-exporter-declare-specs/"
description: "Exporter::Declare::Specs – Import argument parser for Exporter::Declare"
---

<p>Exporter::Declare::Specs – Import argument parser for Exporter::Declare</p> <h2>DESCRIPTION</h2>
<p>Import arguments can get complicated. All arguments are assumed to be exports unless they have a - or : prefix. The prefix may denote a tag, a boolean option, or an option that takes the next argument as a value. In addition almost all these can be negated with the ! prefix.</p>
<p>This class takes care of parsing the import arguments and generating data structures that can be used to find what the exporter needs to know.</p> <h2>METHODS</h2>
<dl> 
<dt>$class-&gt;new( $package, @args )</dt> 
<dd>Create a new instance and parse @args.</dd> 
<dt>$specs-&gt;<b>package()</b></dt> 
<dd>Get the name of the package that should do the exporting.</dd> 
<dt>$hashref = $specs-&gt;<b>config()</b></dt> 
<dd>Get the configuration hash, All specified options and tags are the keys. The value will be true/false/undef for tags/boolean options. For options that take arguments the value will be that argument. When a config hash is provided to a tag it will be the value.</dd> 
<dt>@names = $specs-&gt;<b>arguments()</b></dt> 
 
<dt>@names = $specs-&gt;<b>options()</b></dt> 
 
<dt>@names = $specs-&gt;<b>tags()</b></dt> 
<dd>Get the argument, option, or tag names that were specified for the import.</dd> 
<dt>$hashref = $specs-&gt;<b>argument_info()</b></dt> 
<dd>Get the arguments that were specified for the import. The key is the name of the argument and the value is what the user supplied during import.</dd> 
<dt>$hashref = $specs-&gt;<b>option_info()</b></dt> 
<dd>Get the options that were specified for the import. The key is the name of the user supplied option and the value will evaluate to true.</dd> 
<dt>$hashref = $specs-&gt;<b>tag_info()</b></dt> 
<dd>Get the values associated with the tags used during import. The key is the name of the tag and the value is an array ref containing the values given to <b>export_tag()</b> for the associated name.</dd> 
<dt>$hashref = $specs-&gt;<b>exports()</b></dt> 
<dd>Get the exports hash. The keys are names of the exports. Values are an array containing the export, item specific config hash, and arguments array. This is generally not intended for direct consumption.</dd> 
<dt>$arrayref = $specs-&gt;<b>excludes()</b></dt> 
<dd>Get the arrayref containing the names of all excluded exports.</dd> 
<dt>$specs-&gt;export( $package )</dt> 
<dd>Do the actual exporting. All exports will be injected into $package.</dd> 
<dt>$specs-&gt;add_export( $name, $value )</dt> 
 
<dt>$specs-&gt;add_export( $name, $value, \%config )</dt> 
<dd>Add an export. Name is required, including sigil. Value is required, if it is a sub it will be blessed as a ::Sub, otherwise blessed as a ::Variable.  <pre>    $specs-&gt;add_export( '&amp;foo' =&gt; sub { return 'foo' });
    </pre> </dd>
</dl> <h2>AUTHORS</h2>
<p>Chad Granum exodist7@gmail.com</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010 Chad Granum</p>
<p>Exporter-Declare is free software; Standard perl licence.</p>
<p>Exporter-Declare is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the license for more details.</p>
