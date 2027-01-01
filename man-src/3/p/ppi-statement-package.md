---
title: "PPI::Statement::Package(3)"
name: "ppi-statement-package"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-statement-package/"
description: "PPI::Statement::Package – A package statement"
---

<p>PPI::Statement::Package – A package statement</p> <h2>INHERITANCE</h2>
<pre>  PPI::Statement::Package
  isa PPI::Statement
      isa PPI::Node
          isa PPI::Element
</pre> <h2>DESCRIPTION</h2>
<p>Most PPI::Statement subclasses are assigned based on the value of the first token or word found in the statement. When PPI encounters a statement starting with 'package', it converts it to a &quot;PPI::Statement::Package&quot; object.</p>
<p>When working with package statements, please remember that packages only exist within their scope, and proper support for scoping has yet to be completed in PPI.</p>
<p>However, if the immediate parent of the package statement is the top level PPI::Document object, then it can be considered to define everything found until the next top-level &quot;file scoped&quot; package statement.</p>
<p>A file may, however, contain nested temporary package, in which case you are mostly on your own :)</p> <h2>METHODS</h2>
<p>&quot;PPI::Statement::Package&quot; has a number of methods in addition to the standard PPI::Statement, PPI::Node and PPI::Element methods.</p> <h3>namespace</h3>
<p>Most package declarations are simple, and just look something like</p>

<pre>  package Foo::Bar;
</pre>
<p>The &quot;namespace&quot; method returns the name of the declared package, in the above case 'Foo::Bar'. It returns this exactly as written and does not attempt to clean up or resolve things like ::Foo to main::Foo.</p>
<p>If the package statement is done any different way, it returns false.</p> <h3>version</h3>
<p>Some package declarations may include a version:</p>

<pre>  package Foo::Bar 1.23;
  package Baz v1.23;
</pre>
<p>The &quot;version&quot; method returns the stringified version as seen in the document (if any), otherwise the empty string.</p> <h3>file_scoped</h3>
<p>Regardless of whether it is named or not, the &quot;file_scoped&quot; method will test to see if the package declaration is a top level &quot;file scoped&quot; statement or not, based on its location.</p>
<p>In general, returns true if it is a &quot;file scoped&quot; package declaration with an immediate parent of the top level Document, or false if not.</p>
<p>Note that if the PPI DOM tree <b>does not</b> have a PPI::Document object at as the root element, this will return false. Likewise, it will also return false if the root element is a PPI::Document::Fragment, as a fragment of a file does not represent a scope.</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
