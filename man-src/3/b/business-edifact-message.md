---
title: "Business::Edifact::Message(3)"
name: "business-edifact-message"
section: "3"
letter: "b"
url: "/docs/linux/man/3-business-edifact-message/"
description: "Business::Edifact::Message – Class that models Edifact Messages"
---

<p>Business::Edifact::Message – Class that models Edifact Messages</p> <h2>VERSION</h2>
<p>Version 0.07</p> <h2>SYNOPSIS</h2>
<pre><code>Parses an individual Edifact message Message objects are instantiated by Business::Edifact::Interchange and an array of them is returned in its messages function
$interchange-&gt;parse($incoming);
my $m_array = $interchange-&gt;messages();
for my $msg (@{$m_array}) {
...retrieve message data
}</code></pre><h2>SUBROUTINES/METHODS</h2> <h3>new</h3>
<p>Called by Business::Edifact::Interchange to instantiate a new Message object. The caller passes the header fields with the reference number identifier and message type</p> <h3>add_segment</h3>
<p>Process the next data segment</p> <h3>type</h3>
<p>return the message's type e.g. 'QUOTES' or 'ORDERS'</p> <h3>function</h3>
<p>Returns the message's function field May be 'original' or 'retransmission'</p> <h3>message_code</h3>
<p>Returns 3 character message code from the BGM message</p> <h3>currency_code</h3> <h3>reference_number</h3> <h3>date_of_message</h3> <h3>items</h3>
<p>return the list of lineitems</p> <h3>handle_bgm</h3> <h3>handle_dtm</h3>
<p>NB DTM can occur in different segment groups</p> <h3>handle_pat</h3> <h3>handle_rff</h3> <h3>handle_cux</h3> <h3>handle_nad</h3> <h3>handle_lin</h3> <h3>handle_pia</h3> <h3>handle_imd</h3> <h3>handle_qty</h3> <h3>handle_gir</h3> <h3>handle_moa</h3> <h3>handle_tax</h3> <h3>handle_alc</h3> <h3>handle_rte</h3> <h3>handle_loc</h3> <h3>handle_pri</h3> <h3>handle_uns</h3> <h3>handle_cnt</h3> <h3>handle_ftx</h3> <h3>handle_pcd</h3> <h3>clear_item_flags</h3>
<pre> clear flags at start of new item or summary
</pre> <h2>AUTHOR</h2>
<p>Colin Campbell, &quot;&lt;colinsc@cpan.org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-edifact-interchange at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Business-Edifact-Interchange&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Business::Edifact::Message
</pre>  <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2011-2014 Colin Campbell.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
