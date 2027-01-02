---
title: "Badger::Data::Facet::Text(3)"
name: "badger-data-facet-text"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-data-facet-text/"
description: "Badger::Data::Facet::Text – base class for text validation facets"
---

<p>Badger::Data::Facet::Text – base class for text validation facets</p> <h2>DESCRIPTION</h2>
<p>This module implements a base class for text validation facets.</p> <h2>METHODS</h2>
<p>This module implements the following methods in addition to those inherited from the Badger::Data::Facet and Badger::Base base classes.</p> <h3>validate($value)</h3>
<p>Asserts that the $value passed by reference as an argument is a text string or an object with a overloaded auto-stringification operator that allows it to behave like a text string.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2008-2012 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Badger::Base, Badger::Data::Facet.</p>
