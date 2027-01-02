---
title: "Autodia::Handler::umbrello(3)"
name: "autodia-handler-umbrello"
section: "3"
letter: "a"
url: "/docs/linux/man/3-autodia-handler-umbrello/"
description: "Autodia::Handler::umbrello – AutoDia handler for umbrello"
---

<p>Autodia::Handler::umbrello – AutoDia handler for umbrello</p> <h2>DESCRIPTION</h2>
<p>This provides Autodia with the ability to read umbrello files, allowing you to convert them via the Diagram Export methods to images (using GraphViz and VCG) or html/xml using custom templates.</p>
<p>The umbrello handler will parse umbrello xml/xmi files using XML::Simple and populating the diagram object with class, superclass and package objects.</p>
<p>the umbrello handler is registered in the Autodia.pm module, which contains a hash of language names and the name of their respective language - in this case:</p> <h2>SYNOPSIS</h2>
<pre><code>use Autodia::Handler::umbrello;
my $handler = Autodia::Handler::umbrello-&gt;New(\%Config);</code></pre><p>$handler-&gt;Parse(filename); # where filename includes full or relative path.</p><h2>METHODS</h2> <h3>CONSTRUCTION METHOD</h3>
<p>use Autodia::Handler::umbrello;</p>
<p>my $handler = Autodia::Handler::umbrello-&gt;New(\%Config); This creates a new handler using the Configuration hash to provide rules selected at the command line.</p> <h3>ACCESS METHODS</h3>
<p>$handler-&gt;Parse(filename); # where filename includes full or relative path.</p>
<p>This parses the named file and returns 1 if successful or 0 if the file could not be opened.</p> <h2>SEE ALSO</h2>
<p>Autodia::Handler</p>
<p>Autodia::Diagram</p> <h2>AUTHOR</h2>
<p>Aaron Trevena, &lt;aaron.trevena@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2001-2007 by Aaron Trevena</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.1 or, at your option, any later version of Perl 5 you may have available.</p>
