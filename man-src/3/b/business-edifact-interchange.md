---
title: "Business::Edifact::Interchange(3)"
name: "business-edifact-interchange"
section: "3"
letter: "b"
url: "/docs/linux/man/3-business-edifact-interchange/"
description: "Business::Edifact::Interchange – Parse Edifact Messages For Book Ordering"
---

<p>Business::Edifact::Interchange – Parse Edifact Messages For Book Ordering</p> <h2>VERSION</h2>
<p>Version 0.07</p> <h2>SYNOPSIS</h2>
<p>This is a support module for EDI ordering modules being developed for the Koha and Evergreen OS Library Management Systems</p><pre><code>    use Business::Edifact::Interchange;
    my $foo = Business::Edifact::Interchange-&gt;new();
    $foo-&gt;parse($edifact_message);
    or
    $foo-&gt;parse_file($filename);
    ...</code></pre><p>The standards for using Edifact in Library Book Supply are available from</p><pre><code>    www.editeur.org</code></pre><h2>SUBROUTINES/METHODS</h2> <h3>new</h3>
<p>Create an Business::Edifact::Interchange object</p> <h3>parse</h3>
<p>parse the edifact interchange passed in the message</p> <h3>parse_file</h3>
<p>Reads an edifact message from a file and parses it Will strip the lineendings added to files by some suppliers</p> <h3>user_data_segment</h3>
<p>internal method for handling message data segments pass to the current Business::Edifact::Message object for fuller passing</p> <h3>message_header</h3>
<p>create a new Business::Edifact::Message object</p> <h3>message_trailer</h3>
<p>End message add completed message to my messages array</p> <h3>interchange_trailer</h3>
<p>internal method to parse and validate the interchange trailer</p> <h3>read_service_string_advice</h3>
<p>internal method to parse the service string advice and set the separator values for the interchange accordingly</p> <h3>split_components</h3>
<p>internal method to split data field into components</p> <h3>interchange_header</h3>
<p>Internal method to parse the interchange header</p> <h3>message_group_header</h3>
<p>internal method to parse the message group header (Currently a nop )</p> <h3>message_group_trailer</h3>
<p>internal method to parse the message group trailer (Currently a nop )</p> <h3>messages</h3>
<p>Returns and array_ref of Edifact::Message objects representing the contents of the interchange</p> <h2>WARNINGS</h2>
<p>At present this is tested for quotes. Beware suppliers' interpretation of the Edifact Standard can vary considerably. (And the standard is large enough to allow considerable leeway on this). Its intended to expand this module based on practical experience.</p> <h2>AUTHOR</h2>
<p>Colin Campbell, &quot;&lt;colinsc@cpan.org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-edifact-interchange at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Business-Edifact-Interchange&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Business::Edifact::Interchange
</pre>  <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2011-2014 Colin Campbell. &lt;colin.campbell@ptfs-europe.com&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
