---
title: "OWL::DirectSemantics::Element(3)"
name: "owl-directsemantics-element"
section: "3"
letter: "o"
url: "/docs/linux/man/3-owl-directsemantics-element/"
description: "OWL::DirectSemantics::Element – base class for OWL elements."
---

<p>OWL::DirectSemantics::Element – base class for OWL elements.</p> <h2>DESCRIPTION</h2>
<p>This could porssibly be refactored into a Moose::Role - not sure yet.</p> <h3>Constructor</h3>
<dl> 
<dt>&quot;new(%attributes)&quot;</dt> 
<dd>Don't construct this base class directly. Constract a subclass instead.</dd>
</dl> <h3>Attributes</h3>
<dl> 
<dt>&quot;annotations&quot;</dt> 
<dd>A list of annotations associated with this object. The value is a ArrayRef.</dd> 
<dt>&quot;metadata&quot;</dt> 
<dd>This metadata may be used by Writers, etc if available.</dd>
</dl> <h3>Method</h3>
<dl> 
<dt>&quot;element_name&quot;</dt> 
<dd>Returns undef on the base class or any abstract subclasses. Returns the element name (e.g. 'ClassAssertion' or 'Declaration') on other subclasses.</dd>
</dl> <h2>SEE ALSO</h2>
<p>OWL::DirectSemantics.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2011-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
