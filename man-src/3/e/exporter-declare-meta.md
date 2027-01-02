---
title: "Exporter::Declare::Meta(3)"
name: "exporter-declare-meta"
section: "3"
letter: "e"
url: "/docs/linux/man/3-exporter-declare-meta/"
description: "Exporter::Declare::Meta – The meta object which stores meta-data for all exporters."
---

<p>Exporter::Declare::Meta – The meta object which stores meta-data for all exporters.</p> <h2>DESCRIPTION</h2>
<p>All classes that use Exporter::Declare have an associated Meta object. Meta objects track available exports, tags, and options.</p> <h2>METHODS</h2>
<dl> 
<dt>$class-&gt;new( $package )</dt> 
<dd>Created a meta object for the specified package. Also injects the <b>export_meta()</b> sub into the package namespace that returns the generated meta object.</dd> 
<dt>$class-&gt;new_from_exporter( $package )</dt> 
<dd>Create a meta object for a package that already uses Exporter.pm. This will not turn the class into an Exporter::Declare package, but it will create a meta object and <b>export_meta()</b> method on it. This si primarily used for reexport purposes.</dd> 
<dt>$package = $meta-&gt;<b>package()</b></dt> 
<dd>Get the name of the package with which the meta object is associated.</dd> 
<dt>$meta-&gt;<b>add_alias()</b></dt> 
<dd>Usually called at construction to add a package alias function to the exports.</dd> 
<dt>$meta-&gt;add_export( $name, $ref )</dt> 
<dd>Add an export, name should be the item name with sigil (assumed to be sub if there is no sigil). $ref should be a ref blessed as an Exporter::Declare::Export subclass.</dd> 
<dt>$meta-&gt;get_export( $name )</dt> 
<dd>Retrieve the Exporter::Declare::Export object by name. Name should be the item name with sigil, assumed to be sub when sigil is missing.</dd> 
<dt>$meta-&gt;export_tags_push( $name, @items )</dt> 
<dd>Add @items to the specified tag. Tag will be created if it does not already exist. $name should be the tag name <b>WITHOUT</b> -/: prefix.</dd> 
<dt>@list = $meta-&gt;export_tags_get( $name )</dt> 
<dd>Get the list of items associated with the specified tag. $name should be the tag name <b>WITHOUT</b> -/: prefix.</dd> 
<dt>@list = $meta-&gt;<b>export_tags_list()</b></dt> 
<dd>Get a list of all export tags.</dd> 
<dt>$bool = $meta-&gt;is_tag( $name )</dt> 
<dd>Check if a tag with the given name exists. $name should be the tag name <b>WITHOUT</b> -/: prefix.</dd> 
<dt>$meta-&gt;options_add( $name )</dt> 
<dd>Add import options by name. These will be boolean options that take no arguments.</dd> 
<dt>my @list = $meta-&gt;<b>options_list()</b></dt> 
 
<dt>$meta-&gt;arguments_add( $name )</dt> 
<dd>Add import options that slurp in the next argument as a value.</dd> 
<dt>$bool = $meta-&gt;is_option( $name )</dt> 
<dd>Check if the specified name is an option.</dd> 
<dt>$bool = $meta-&gt;is_argument( $name )</dt> 
<dd>Check if the specified name is an option that takes an argument.</dd> 
<dt>$meta-&gt;add_parser( $name, sub { ... })</dt> 
<dd>Add a parser sub that should be associated with exports via Devel::Declare</dd> 
<dt>$meta-&gt;get_parser( $name )</dt> 
<dd>Get a parser by name.</dd> 
<dt>$ref = $meta-&gt;get_ref_from_package( $item )</dt> 
<dd>Returns a reference to a specific package variable or sub.</dd> 
<dt>$meta-&gt;reexport( $package )</dt> 
<dd>Re-export the exports in the provided package. Package may be an Exporter::Declare based package or an Exporter based package.</dd> 
<dt>$meta-&gt;merge( $meta2 )</dt> 
<dd>Merge-in the exports and tags of the second meta object.</dd>
</dl> <h2>AUTHORS</h2>
<p>Chad Granum exodist7@gmail.com</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010 Chad Granum</p>
<p>Exporter-Declare is free software; Standard perl licence.</p>
<p>Exporter-Declare is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the license for more details.</p>
