---
title: "Class::MakeMethods::Evaled(3)"
name: "class-makemethods-evaled"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-makemethods-evaled/"
description: "Class::MakeMethods::Evaled – Make methods with simple string evals"
---

<p>Class::MakeMethods::Evaled – Make methods with simple string evals</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyObject;
  use Class::MakeMethods::Evaled::Hash (
    new =&gt; 'new',
    scalar =&gt; [ 'foo', 'bar' ],
    array =&gt; 'my_list',
    hash =&gt; 'my_index',
  );</code></pre><h2>DESCRIPTION</h2>
<p>This document describes the various subclasses of Class::MakeMethods included under the Evaled::* namespace, and the method types each one provides.</p>
<p>The Evaled subclasses generate methods using a simple string templating mechanism and basic string evals.</p> <h3>Calling Conventions</h3>
<p>When you &quot;use&quot; this package, the method names you provide as arguments cause subroutines to be generated and installed in your module.</p>
<p>See &quot;Calling Conventions&quot; in Class::MakeMethods::Standard for more information.</p> <h3>Declaration Syntax</h3>
<p>To declare methods, pass in pairs of a method-type name followed by one or more method names.</p>
<p>Valid method-type names for this package are listed in &quot;METHOD GENERATOR TYPES&quot;.</p>
<p>See &quot;Declaration Syntax&quot; in Class::MakeMethods::Standard and &quot;Parameter Syntax&quot; in Class::MakeMethods::Standard for more information.</p> <h3>About Evaled Methods</h3> <h2>SEE ALSO</h2>
<p>See Class::MakeMethods for general information about this distribution.</p>
<p>For distribution, installation, support, copyright and license information, see Class::MakeMethods::Docs::ReadMe.</p>
