---
title: "Badger::Data::Facet::List::MaxSize(3)"
name: "badger-data-facet-list-maxsize"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-data-facet-list-maxsize/"
description: "Badger::Data::Facet::List::MaxSize – validation facet for the size of a list"
---

<p>Badger::Data::Facet::List::MaxSize – validation facet for the size of a list</p> <h2>DESCRIPTION</h2>
<p>This module implements a validation facets that checks the size of a list to assert that it is equal to or above a certain size in terms of items it contains.</p> <h2>METHODS</h2>
<p>This module implement the following method in addition to those inherited from the Badger::Data::Facet::List, Badger::Data::Facet and Badger::Base base classes.</p> <h3>validate($list_ref, $type)</h3>
<p>This method validates that the size of the list (i.e. number of elements) passed by reference as the first argument is less than or equal to the pre- defined maximum limit.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2008-2012 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Badger::Base, Badger::Data::Facet, Badger::Data::Facet::List.</p>
