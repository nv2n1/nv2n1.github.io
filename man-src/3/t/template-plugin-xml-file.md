---
title: "Template::Plugin::XML::File(3)"
name: "template-plugin-xml-file"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-plugin-xml-file/"
description: "Template::Plugin::XML::File – TT plugin for XML files"
---

<p>Template::Plugin::XML::File – TT plugin for XML files</p> <h2>SYNOPSIS</h2>
<pre><code>    # different want to specify an XML file name
    [% USE xf = XML.File( filename ) %]
    [% USE xf = XML.File( file     = filename ) %]
    [% USE xf = XML.File( name     = filename ) %]
    [% USE xf = XML.File( xml_file = filename ) %]
    # different want to specify an XML file handle
    [% USE xf = XML.File( handle ) %]
    [% USE xf = XML.File( fh       = handle ) %]
    [% USE xf = XML.File( handle   = handle ) %]
    [% USE xf = XML.File( xml_fh   = handle ) %]
    [% xf.type   %]   # 'name' or 'handle'
    [% xf.name   %]   # filename (if defined)
    [% xf.handle %]   # file handle (if defined)</code></pre><h2>DESCRIPTION</h2>
<p>TODO</p> <h2>METHODS</h2>
<p>TODO</p> <h2>AUTHORS</h2>
<p>Andy Wardley, Mark Fowler and others...</p> <h2>COPYRIGHT</h2>
<p>TODO</p> <h2>SEE ALSO</h2>
<p>Template, Template::Plugins, Template::Plugin::XML::DOM, Template::Plugin::XML::RSS, Template::Plugin::XML::Simple, Template::Plugin::XML::XPath</p>
