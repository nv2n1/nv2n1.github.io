---
title: "Perlanet::Trait::YAMLConfig(3)"
name: "perlanet-trait-yamlconfig"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perlanet-trait-yamlconfig/"
description: "Perlanet::Trait::YAMLConfig – configure Perlanet through a YAML configuration file"
---

<p>Perlanet::Trait::YAMLConfig – configure Perlanet through a YAML configuration file</p> <h2>SYNOPSIS</h2>
<pre><code>   package MyPerlanet;
   extends 'Perlanet';
   with 'Perlanet::Traits::YAMLConfig';
   my $perlanet = MyPerlanet-&gt;new_with_config(
     configfile =&gt; 'whatever.yml'
   );
   $perlanet-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>Allows you to move the configuration of Perlanet to an external YAML configuration file.</p> <h3>Example Configuration File</h3>
<pre>  title: planet test
  description: A Test Planet
  url: http://planet.example.com/
  author:
    name: Dave Cross
    email: dave@dave.org.uk
  entries: 20
  opml: opml.xml
  page:
    file: index.html
    template: index.tt
  feed:
    file: atom.xml
    format: Atom
  cache_dir: /tmp/feeds
  feeds:
    - url: http://blog.dave.org.uk/atom.xml
      title: Dave's Blog
      web: http://blog.dave.org.uk/
    - url: http://use.perl.org/~davorg/journal/rss
      title: Dave's use.perl Journal
      web: http://use.perl.org/~davorg/journal/
    - url: http://www.oreillynet.com/pub/feed/31?au=2607
      title: Dave on O'Reillynet
      web: http://www.oreillynet.com/pub/au/2607
</pre> <h2>METHODS</h2> <h3>get_config_from_file</h3>
<p>Extracts the configuration from a YAML file</p> <h3>read_config</h3>
<p>Actually reads the YAML.</p> <h2>AUTHOR</h2>
<p>Oliver Charles, &lt;oliver.g.charles@googlemail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2010 by Magnum Solutions Ltd.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.10.0 or, at your option, any later version of Perl 5 you may have available.</p>
