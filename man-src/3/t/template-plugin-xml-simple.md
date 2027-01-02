---
title: "Template::Plugin::XML::Simple(3)"
name: "template-plugin-xml-simple"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-plugin-xml-simple/"
description: "Template::Plugin::XML::Simple – Plugin interface to XML::Simple"
---

<p>Template::Plugin::XML::Simple – Plugin interface to XML::Simple</p> <h2>SYNOPSIS</h2>
<pre><code>    # load plugin and specify XML file to parse
    [% USE xml = XML.Simple(xml_file_or_text) %]</code></pre><h2>DESCRIPTION</h2>
<p>This is a Template Toolkit plugin interfacing to the XML::Simple module.</p> <h2>AUTHORS</h2>
<p>This plugin wrapper module was written by Andy Wardley.</p>
<p>The XML::Simple module which implements all the core functionality was written by Grant McLean.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996-2006 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template::Plugin, XML::Simple, XML::Parser</p>
