---
title: "Badger::Data::Facet::Text::Whitespace(3)"
name: "badger-data-facet-text-whitespace"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-data-facet-text-whitespace/"
description: "Badger::Data::Facet::Text::Whitespace – validation facet for whitespace"
---

<p>Badger::Data::Facet::Text::Whitespace – validation facet for whitespace</p> <h2>DESCRIPTION</h2>
<p>This module implements a validation facets for munging whitespace on text values.</p> <h2>METHODS</h2>
<p>This module implement the following methods in addition to those inherited from the Badger::Data::Facet::Text, Badger::Data::Facet and Badger::Base base classes.</p> <h3>validate($text_ref, $type)</h3>
<p>This method performs whitespace handling on the text passed by reference as the first argument.</p>
<p>If the pre-defined &quot;action&quot; is &quot;preserve&quot; then the text will be unmodified.</p>
<p>If the &quot;action&quot; is &quot;fold&quot; then all whitespace characters in the text (carriage returns, newlines, tabs) will be converted to spaces.</p>
<p>If the &quot;action&quot; is &quot;collapse&quot; then all whitespace characters will first be converted to spaces as per &quot;fold&quot;. Any leading and trailing whitespace is then removed and any sequences of multiple spaces are collapsed to a single space.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001-2012 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Badger::Base, Badger::Data::Facet, Badger::Data::Facet::Text.</p>
