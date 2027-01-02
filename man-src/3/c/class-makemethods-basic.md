---
title: "Class::MakeMethods::Basic(3)"
name: "class-makemethods-basic"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-makemethods-basic/"
description: "Class::MakeMethods::Basic – Make really simple methods"
---

<p>Class::MakeMethods::Basic – Make really simple methods</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyObject;
  use Class::MakeMethods::Basic::Hash (
    'new'     =&gt; [ 'new' ],
    'scalar'  =&gt; [ 'foo', 'bar' ]
  );
  package main;   
 
  my $obj = MyObject-&gt;new( foo =&gt; "Foozle", bar =&gt; "Bozzle" );
  print $obj-&gt;foo();
  $obj-&gt;bar("Barbados");</code></pre><h2>DESCRIPTION</h2>
<p>This document describes the various subclasses of Class::MakeMethods included under the Basic::* namespace, and the method types each one provides.</p>
<p>The Basic subclasses provide stripped-down method-generation implementations.</p>
<p>Subroutines are generated as closures bound to each method name.</p> <h3>Calling Conventions</h3>
<p>When you &quot;use&quot; a subclass of this package, the method declarations you provide as arguments cause subroutines to be generated and installed in your module. You can also omit the arguments to &quot;use&quot; and instead make methods at runtime by passing the declarations to a subsequent call to &quot;make()&quot;.</p>
<p>You may include any number of declarations in each call to &quot;use&quot; or &quot;make()&quot;. If methods with the same name already exist, earlier calls to &quot;use&quot; or &quot;make()&quot; win over later ones, but within each call, later declarations superceed earlier ones.</p>
<p>You can install methods in a different package by passing &quot;-TargetClass =&gt; <i>package</i>&quot; as your first arguments to &quot;use&quot; or &quot;make&quot;.</p>
<p>See &quot;USAGE&quot; in Class::MakeMethods for more details.</p> <h3>Declaration Syntax</h3>
<p>The following types of declarations are supported:</p>
<ul> <li><i>generator_type</i> =&gt; '<i>method_name</i>'</li> <li><i>generator_type</i> =&gt; '<i>name_1</i> <i>name_2</i>...'</li> <li><i>generator_type</i> =&gt; [ '<i>name_1</i>', '<i>name_2</i>', ...]</li>
</ul>
<p>For a list of the supported values of <i>generator_type</i>, see &quot;BASIC CLASSES&quot; in Class::MakeMethods::Docs::Catalog, or the documentation for each subclass.</p>
<p>For each method name you provide, a subroutine of the indicated type will be generated and installed under that name in your module.</p>
<p>Method names should start with a letter, followed by zero or more letters, numbers, or underscores.</p> <h2>SEE ALSO</h2>
<p>See Class::MakeMethods for general information about this distribution.</p>
<p>For distribution, installation, support, copyright and license information, see Class::MakeMethods::Docs::ReadMe.</p>
