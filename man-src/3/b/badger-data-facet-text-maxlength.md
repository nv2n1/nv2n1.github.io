---
title: "Badger::Data::Facet::Text::MaxLength(3)"
name: "badger-data-facet-text-maxlength"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-data-facet-text-maxlength/"
description: "Badger::Data::Facet::Text::MaxLength – validation facet for text length"
---

<p>Badger::Data::Facet::Text::MaxLength – validation facet for text length</p> <h2>DESCRIPTION</h2>
<p>This module implements a validation facets that checks the length of a text value to assert that it is less than or equal to a pre-defined length.</p> <h2>METHODS</h2>
<p>This module implement the following method in addition to those inherited from the Badger::Data::Facet::Text, Badger::Data::Facet and Badger::Base base classes.</p> <h3>validate($text_ref, $type)</h3>
<p>This method validates that the length (i.e. number of characters) of the text passed by reference as the first argument is less than or equal to the pre-defined maximum limit.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001-2012 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Badger::Base, Badger::Data::Facet, Badger::Data::Facet::Text.</p>
