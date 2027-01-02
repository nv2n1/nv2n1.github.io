---
title: "XML::Compile::Schema::BuiltInFacets(3)"
name: "xml-compile-schema-builtinfacets"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-compile-schema-builtinfacets/"
description: "XML::Compile::Schema::BuiltInFacets – handling of built-in facet checks"
---

<p>XML::Compile::Schema::BuiltInFacets – handling of built-in facet checks</p> <h2>INHERITANCE</h2>
<pre> XML::Compile::Schema::BuiltInFacets
   is an Exporter
</pre> <h2>SYNOPSIS</h2>
<pre><code> # Not for end-users
 use XML::Compile::Schema::BuiltInFacets qw/builtin_facet/</code></pre><h2>DESCRIPTION</h2>
<p>This package implements the facet checks. Facets are used to express restrictions on variable content which need to be checked dynamically.</p>
<p>The content is not for end-users, but called by the schema translator.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt><b>builtin_facet</b>( $path, $args, $type, [$value] )</dt> 

</dl> <h2>SEE ALSO</h2>
<p>This module is part of XML-Compile distribution version 1.64, built on October 21, 2024. Website: <i>http://perl.overmeer.net/xml-compile/</i></p> <h2>LICENSE</h2>
<p>Copyrights 2006-2024 by [Mark Overmeer &lt;markov@cpan.org&gt;]. For other contributors see ChangeLog.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See <i>http://dev.perl.org/licenses/</i></p>
