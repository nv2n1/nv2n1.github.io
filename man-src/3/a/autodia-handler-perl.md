---
title: "Autodia::Handler::Perl(3)"
name: "autodia-handler-perl"
section: "3"
letter: "a"
url: "/docs/linux/man/3-autodia-handler-perl/"
description: "Autodia::Handler::Perl.pm – AutoDia handler for perl"
---

<p>Autodia::Handler::Perl.pm – AutoDia handler for perl</p> <h2>DESCRIPTION</h2>
<p>HandlerPerl parses files into a Diagram Object, which all handlers use. The role of the handler is to parse through the file extracting information such as Class names, attributes, methods and properties.</p>
<p>HandlerPerl parses files using simple perl rules. A possible alternative would be to write HandlerCPerl to handle C style perl or HandleHairyPerl to handle hairy perl.</p>
<p>HandlerPerl is registered in the Autodia.pm module, which contains a hash of language names and the name of their respective language - in this case:</p>
<p>%language_handlers = { .. , perl =&gt; &quot;perlHandler&quot;, .. };</p> <h2>METHODS</h2> <h3>CONSTRUCTION METHOD</h3>
<p>use Autodia::Handler::Perl;</p>
<p>my $handler = Autodia::Handler::Perl-&gt;New(\%Config);</p>
<p>This creates a new handler using the Configuration hash to provide rules selected at the command line.</p> <h3>ACCESSOR METHODS</h3>
<p>$handler-&gt;Parse(filename); # where filename includes full or relative path.</p>
<p>This parses the named file and returns 1 if successful or 0 if the file could not be opened.</p>
<p>$handler-&gt;<b>output()</b>; # any arguments are ignored.</p>
<p>This outputs the Dia XML file according to the rules in the %Config hash passed at initialisation of the object.</p> <h2>SEE ALSO</h2>
<p>Autodia::Handler</p>
<p>Autodia::Diagram</p> <h2>AUTHOR</h2>
<p>Aaron Trevena, &lt;aaron.trevena@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2001-2007 by Aaron Trevena</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.1 or, at your option, any later version of Perl 5 you may have available.</p>
