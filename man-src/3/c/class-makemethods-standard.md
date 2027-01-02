---
title: "Class::MakeMethods::Standard(3)"
name: "class-makemethods-standard"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-makemethods-standard/"
description: "Class::MakeMethods::Standard – Make common object accessors"
---

<p>Class::MakeMethods::Standard – Make common object accessors</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyObject;
  use Class::MakeMethods::Standard::Hash (
    new =&gt; 'new',
    scalar =&gt; [ 'foo', 'bar' ],
    array =&gt; 'my_list',
    hash =&gt; 'my_index',
  );</code></pre><h2>DESCRIPTION</h2>
<p>This document describes the various subclasses of Class::MakeMethods included under the Standard::* namespace, and the method types each one provides.</p>
<p>The Standard subclasses provide a parameterized set of method-generation implementations.</p>
<p>Subroutines are generated as closures bound to a hash containing the method name and (optionally) additional parameters.</p> <h2>USAGE AND SYNTAX</h2>
<p>When you &quot;use&quot; a subclass of this package, the method declarations you provide as arguments cause subroutines to be generated and installed in your module. You can also omit the arguments to &quot;use&quot; and instead make methods at runtime by passing the declarations to a subsequent call to &quot;make()&quot;.</p>
<p>You may include any number of declarations in each call to &quot;use&quot; or &quot;make()&quot;. If methods with the same name already exist, earlier calls to &quot;use&quot; or &quot;make()&quot; win over later ones, but within each call, later declarations superceed earlier ones.</p>
<p>You can install methods in a different package by passing &quot;-target_class =&gt; <i>package</i>&quot; as your first arguments to &quot;use&quot; or &quot;make&quot;.</p>
<p>See &quot;USAGE&quot; in Class::MakeMethods for more details.</p> <h2>SEE ALSO</h2>
<p>See Class::MakeMethods for general information about this distribution.</p>
<p>For distribution, installation, support, copyright and license information, see Class::MakeMethods::Docs::ReadMe.</p>
