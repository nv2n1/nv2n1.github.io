---
title: "Badger::Data::Facet::Text::Pattern(3)"
name: "badger-data-facet-text-pattern"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-data-facet-text-pattern/"
description: "Badger::Data::Facet::Text::Pattern – validation facet for text pattern match"
---

<p>Badger::Data::Facet::Text::Pattern – validation facet for text pattern match</p> <h2>DESCRIPTION</h2>
<p>This module implements a validation facets that assert that a text value matches a regular expression pattern.</p> <h2>METHODS</h2>
<p>This module implement the following method in addition to those inherited from the Badger::Data::Facet::Text, Badger::Data::Facet and Badger::Base base classes.</p> <h3>validate($text_ref, $type)</h3>
<p>This method validates that the text passed by reference as the first argument matches the pre-defined regular expression pattern.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001-2012 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Badger::Base, Badger::Data::Facet, Badger::Data::Facet::Text.</p>
