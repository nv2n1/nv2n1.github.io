---
title: "Badger::Data::Facet::Number::Min(3)"
name: "badger-data-facet-number-min"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-data-facet-number-min/"
description: "Badger::Data::Facet::Number::Min – validation facet for a minimum numerical value"
---

<p>Badger::Data::Facet::Number::Min – validation facet for a minimum numerical value</p> <h2>DESCRIPTION</h2>
<p>This module implements a validation facets that assert that a numeric value is equal to or larger than a pre-defined value.</p> <h2>METHODS</h2>
<p>This module implement the following method in addition to those inherited from the Badger::Data::Facet::Number, Badger::Data::Facet and Badger::Base base classes.</p> <h3>validate($value_ref, $type)</h3>
<p>This method validates that the number passed by reference as the first argument is greater than or equal to the pre-defined minimum limit.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2008-2009 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Badger::Base, Badger::Data::Facet, Badger::Data::Facet::Number.</p>
