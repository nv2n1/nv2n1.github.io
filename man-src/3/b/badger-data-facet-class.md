---
title: "Badger::Data::Facet::Class(3)"
name: "badger-data-facet-class"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-data-facet-class/"
description: "Badger::Data::Facet::Class – metaprogramming module for data facet classes"
---

<p>Badger::Data::Facet::Class – metaprogramming module for data facet classes</p> <h2>SYNOPSIS</h2>
<pre><code>    package Badger::Data::Facet::Text::Example;
    use Badger::Data::Facet::Class
        version   =&gt; 0.01,
        type      =&gt; 'text',        # base data type
        args      =&gt; 'foo bar',     # mandatory arguments
        opts      =&gt; 'baz bam';     # optional arguments</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a subclass of Badger::Class for creating data validation facets.</p> <h2>METHODS</h2>
<p>This module implements the following methods in addition to those inherited from the Badger::Class base class.</p> <h3>type($type)</h3>
<p>This method implements the &quot;type&quot; import hook for specifying the base data type for a validation facet.</p> <h3>args($args)</h3>
<p>This method implements the &quot;args&quot; import hook for specifying the mandatory configuration arguments for a validation fact.</p> <h3>opts($opts)</h3>
<p>This method implements the &quot;opts&quot; import hook for specifying the optional configuration arguments for a validation facet.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2008-2012 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Badger::Base, Badger::Data::Facet.</p>
