---
title: "Business::Edifact::Message::LineItem(3)"
name: "business-edifact-message-lineitem"
section: "3"
letter: "b"
url: "/docs/linux/man/3-business-edifact-message-lineitem/"
description: "Business::Edifact::Message::LineItem – Model an individual Item Line in a message"
---

<p>Business::Edifact::Message::LineItem – Model an individual Item Line in a message</p> <h2>VERSION</h2>
<p>Version 0.07</p> <h2>SYNOPSIS</h2>
<pre><code>An edifact Message can caontain a number of line items This is an instance of one</code></pre><h2>SUBROUTINES/METHODS</h2> <h3>new</h3>
<p>Called by Business::Edifact::Message to instantiate a new LineItem object. The caller passes the lineitem fields to the constructor</p> <h3>addsegment</h3>
<p>adds a segment arrayref</p> <h3>order_reference_number</h3> <h3>line_sequence_number</h3> <h3>ean</h3>
<p>Return the lineitem's ean (a 13 digit ISBN)</p> <h3>author_surname</h3> <h3>author_firstname</h3> <h3>author</h3> <h3>title</h3> <h3>subtitle</h3> <h3>edition</h3> <h3>place_of_publication</h3> <h3>publisher</h3> <h3>date_of_publication</h3> <h3>item_format</h3> <h3>shelfmark</h3> <h3>quantity</h3> <h3>price</h3> <h3>related_numbers</h3> <h2>AUTHOR</h2>
<p>Colin Campbell, &quot;&lt;colinsc@cpan.org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-edifact-interchange at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Business-Edifact-Interchange&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Business::Edifact::Message
</pre>  <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2011-2014 Colin Campbell.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
