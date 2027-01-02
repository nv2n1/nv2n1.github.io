---
title: "Perlanet::Trait::OPML(3)"
name: "perlanet-trait-opml"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perlanet-trait-opml/"
description: "Perlanet::Trait::OPML – generate an OPML file"
---

<p>Perlanet::Trait::OPML – generate an OPML file</p> <h2>SYNOPSIS</h2>
<pre><code>  my $perlanet = Perlanet-&gt;new_with_traits(
    traits =&gt; [ 'Perlanet::Trait::OPML' ]
  );
  $perlanet-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>Generates an OPML file of all feeds that are being aggregated by the planet.</p> <h2>ATTRIBUTES</h2> <h3>opml_generator</h3>
<p>An XML::OPML::SimpleGen object to generate the XML for the OPML file</p> <h3>opml_file</h3>
<p>Where to save the OPML feed when it has been created</p> <h2>METHODS</h2> <h3>update_opml</h3>
<p>Updates the OPML file of all contributors to this planet. If the opml_file attribute does not have a value, this method does nothing, otherwise it inserts each author into the OPML file and saves it to disk.</p> <h3>save_opml</h3>
<p>Save the OPML file, by default to disk.</p> <h2>AUTHOR</h2>
<p>Dave Cross, &lt;dave@perlhacks.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2010 by Magnum Solutions Ltd.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.10.0 or, at your option, any later version of Perl 5 you may have available.</p>
