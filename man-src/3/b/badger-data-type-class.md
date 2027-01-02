---
title: "Badger::Data::Type::Class(3)"
name: "badger-data-type-class"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-data-type-class/"
description: "Badger::Data::Type::Class – metaprogramming module for data type classes"
---

<p>Badger::Data::Type::Class – metaprogramming module for data type classes</p>  <h2>DESCRIPTION</h2>
<p>This module implements a subclass of Badger::Class for creating data types.</p> <h2>METHODS</h2>
<p>This module implements the following methods in addition to those inherited from the Badger::Class base class.</p> <h3>type($type)</h3>
<p>This method implements the &quot;type&quot; import hook for specifying the base data type.</p> <h3>size($size)</h3>
<p>This method implements the &quot;type&quot; import hook for specifying the data size. NOTE: subject to change</p> <h3>facets($facets)</h3>
<p>This method implements the &quot;facets&quot; import hook for specifying validation facets for a data type.</p> <h2>IMPORT HOOKS</h2>
<p>The following hooks can be specified when the module is imported via &quot;use&quot;. They correspond directly to the methods documented above.</p> <h3>type</h3> <h3>size</h3> <h3>facets</h3> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2008-2012 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Badger::Base, Badger::Data::Facet.</p>
