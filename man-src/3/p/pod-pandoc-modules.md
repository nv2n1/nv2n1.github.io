---
title: "Pod::Pandoc::Modules(3)"
name: "pod-pandoc-modules"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-pandoc-modules/"
description: "Pod::Pandoc::Modules – set of parsed documentation of Perl modules"
---

<p>Pod::Pandoc::Modules – set of parsed documentation of Perl modules</p> <h2>SYNOPSIS</h2>
<pre><code>  use Pod::Simple::Pandoc;
  my $modules = Pod::Simple::Pandoc-&gt;new-&gt;parse_modules('lib');
  $modules-&gt;serialize( { target =&gt; 'doc' }, '--template' =&gt; '...' ] ); # TODO</code></pre><h2>DESCRIPTION</h2>
<p>Module to serialize Pod from a set of parsed Perl or Pod files. Can be configured via templates, document rewriting etc. and used with many output formats (html, markdown, and rst to be embedded in static site generators such as Jekyll).</p>
<p>See Pod::Simple::Pandoc for how to create instances of this module.</p> <h2>METHODS</h2> <h3>add( $name =&gt; $doc )</h3>
<p>Add a module given as Pandoc::Document unless a module of same $name already exists. As an exception a parsed .pod file will override existing entries. The document title is set to the module name if missing.</p> <h3>serialize ( [ $dir ] [, \%options ] [, @args ] )</h3>
<p>Serialize a set of modules into a given directory.</p>
<p>This method is experimental and may change!</p>
<dl> 
<dt>dir</dt> 
<dd>Output directory.</dd> 
<dt>ext</dt> 
<dd>Output file extension. Set to the value of &quot;format&quot; by default.</dd> 
<dt>index</dt> 
<dd>Index filename (with or without extension). Set to &quot;index&quot; by default. Use a false value to disable index generation.</dd> 
<dt>wiki</dt> 
<dd>Don't create subdirectories and use wiki links for references between files. instead.</dd> 
<dt>update</dt> 
<dd>Generate target files even if source files have not been updated.</dd> 
<dt>quiet</dt> 
<dd>Don't emit warnings and status information.</dd>
</dl> <h3>index ( %options )</h3>
<p>Create and return an index document as Pandoc::Document.</p> <h2>SEE ALSO</h2>
<p>This module is part of Pod::Pandoc.</p>
