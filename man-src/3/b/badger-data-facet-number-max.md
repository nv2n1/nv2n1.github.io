---
title: "Badger::Data::Facet::Number::Max(3)"
name: "badger-data-facet-number-max"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-data-facet-number-max/"
description: "Badger::Data::Facet::Number::Min – validation facet for a minimum numerical value"
---

<p>Badger::Data::Facet::Number::Min – validation facet for a minimum numerical value</p> <h2>DESCRIPTION</h2>
<p>This module implements a validation facet that assert that a numeric value is less than or equal to a pre-defined value.</p> <h2>METHODS</h2>
<p>This module implement the following method in addition to those inherited from the Badger::Data::Facet::Number, Badger::Data::Facet and Badger::Base base classes.</p> <h3>validate($value_ref, $type)</h3>
<p>This method validates that the number passed by reference as the first argument is less than or equal to the pre-defined maximum limit.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2008-2012 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Badger::Base, Badger::Data::Facet, Badger::Data::Facet::Number.</p>
