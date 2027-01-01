---
title: "Catmandu::Importer::Modules(3)"
name: "catmandu-importer-modules"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-importer-modules/"
description: "Catmandu::Importer::Modules – list installed perl modules in a given namespace"
---

<p>Catmandu::Importer::Modules – list installed perl modules in a given namespace</p> <h2>DESCRIPTION</h2>
<p>This Catmandu::Importer list perl modules from all perl library paths with their &quot;name&quot;, &quot;version&quot;, absolute &quot;file&quot;, library &quot;path&quot;, and short description (&quot;about&quot;).</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>file</dt> 
<dd>Read input from a local file given by its path. Alternatively a scalar reference can be passed to read from a string.</dd> 
<dt>fh</dt> 
<dd>Read input from an IO::Handle. If not specified, Catmandu::Util::io is used to create the input stream from the &quot;file&quot; argument or by using STDIN.</dd> 
<dt>encoding</dt> 
<dd>Binmode of the input stream &quot;fh&quot;. Set to &quot;:utf8&quot; by default.</dd> 
<dt>fix</dt> 
<dd>An ARRAY of one or more fixes or file scripts to be applied to imported items.</dd> 
<dt>namespace</dt> 
<dd>Namespace(s) for the modules to list, given as array or comma-separated list</dd> 
<dt>inc</dt> 
<dd>List of library paths (defaults to @INC)</dd> 
<dt>max_depth</dt> 
<dd>Maximum depth to recurse into the namespace e.g. if the namespace is Catmandu::Fix then Catmandu::Fix::add_field has a depth of 1 and Catmandu::Fix::Condition::exists a depth of 2</dd> 
<dt>pattern</dt> 
<dd>Filter modules by the given regex pattern</dd> 
<dt>primary</dt> 
<dd>Filter modules to the first module of each name</dd> 
<dt>about</dt> 
<dd>Include short description as given in the NAME section of each module's documentation. Enabled by default.</dd>
</dl> <h2>METHODS</h2>
<p>Every Catmandu::Importer is a Catmandu::Iterable all its methods are inherited.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Importer::CPAN, Catmandu::Cmd::info</p>
