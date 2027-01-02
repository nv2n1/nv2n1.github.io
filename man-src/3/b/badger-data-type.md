---
title: "Badger::Data::Type(3)"
name: "badger-data-type"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-data-type/"
description: "Badger::Data::Type – base class for data types"
---

<p>Badger::Data::Type – base class for data types</p> <h2>DESCRIPTION</h2>
<p>This module implements a base class for data types.</p> <h2>CONFIGURATION OPTIONS</h2> <h3>name</h3>
<p>An optional name for the data type.</p> <h3>namespace</h3>
<p>An optional namespace for the data type.</p> <h3>base</h3>
<p>An optional base data type.</p> <h3>facets</h3>
<p>An optional list of validation facets.</p> <h2>METHODS</h2>
<p>The following methods are defined in addition to those inherited from the Badger::Base base class.</p> <h3><b>init()</b></h3>
<p>This is aliased to the <b>init_type()</b> method.</p> <h3>init_type($config)</h3>
<p>This is the initialisation method for a data type. It is called automatically when a data type object is created via the <b>new()</b> method inherited from the Badger::Base base class.</p> <h3><b>name()</b></h3>
<p>Returns the name of the data type as specified via the name configuration option. If no name was specified then an automatically generated name is returned based on the class name with the &quot;Badger::Data::Type&quot; prefix removed and all &quot;::&quot; sequences replaced with periods, e.g. a data type &quot;Badger::Data::Type::Foo::Bar&quot; would yield a name of &quot;Foo.Bar&quot;.</p> <h3><b>namespace()</b></h3>
<p>Returns the namespace for the data type, or &quot;undef&quot; is none is defined.</p> <h3><b>base()</b></h3>
<p>Returns the base data type, or &quot;undef&quot; is none is defined.</p> <h3><b>facets()</b></h3>
<p>Returns a reference to a list of validation facets defined for the data type.</p> <h3><b>simple()</b></h3>
<p>This constant method always returns the value 0. Subclasses representing simple data types should re-define this to return the value 1.</p> <h3><b>complex()</b></h3>
<p>This constant method always returns the value 0. Subclasses representing complex data types should re-define this to return the value 1.</p> <h3>constrain($facet, @args)</h3>
<p>Applies a new validation facet to the data type.</p> <h3>validate($value_ref)</h3>
<p>Validates the value passed by reference as the first argument. It calls the validate() method of each of the validation facets in turn.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2008-2012 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Badger::Base</p>
