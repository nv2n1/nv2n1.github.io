---
title: "Template::Plugin::XML(3)"
name: "template-plugin-xml"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-plugin-xml/"
description: "Template::Plugin::XML – XML plugin for the Template Toolkit"
---

<p>Template::Plugin::XML – XML plugin for the Template Toolkit</p> <h2>SYNOPSIS</h2>
<pre><code>    [% USE XML;
       dom    = XML.dom('foo.xml');
       xpath  = XML.xpath('bar.xml');
       simple = XML.simple('baz.xml');
       rss    = XML.simple('news.rdf');
    %]
    
    [% USE XML(file='foo.xml');
       dom    = XML.dom
       xpath  = XML.xpath
       # ...etc...
    %]
    [% USE XML(dir='/path/to/xml');
       file  = XML.file('foo.xml' );
       dom   = file.dom
       xpath = file.xpath
       # ...etc...
    %]</code></pre><h2>DESCRIPTION</h2>
<p>The Template-XML distribution provides a number of Template Toolkit plugin modules for working with XML.</p>
<p>The Template::Plugin::XML module is a front-end to the various other XML plugin modules. Through this you can access XML files and directories of XML files via the Template::Plugin::XML::File and Template::Plugin::XML::Directory modules (which subclass from the Template::Plugin::File and Template::Plugin::Directory modules respectively). You can then create a Document Object Model (DOM) from an XML file (Template::Plugin::XML::DOM), examine it using XPath queries (Template::Plugin::XML::XPath), turn it into a Perl data structure (Template::Plugin::XML::Simple) or parse it as an RSS (RDF Site Summary) file.</p>
<p>The basic XML plugins were distributed as part of the Template Toolkit until version 2.15 released in May 2006. At this time they were extracted into this separate Template-XML distribution and an alpha version of this Template::Plugin::XML front-end module was added.</p>
<p>The Template::Plugin::XML module is still in development and not guaranteed to work correctly yet. However, all the other XML plugins are more-or-less exactly as they were in TT version 2.14 and should work as normal.</p>
<p>For general information on the Template Toolkit see the documentation for the Template module or &lt;http://template-toolkit.org&gt;. For information on using plugins, see Template::Plugins and &quot;USE&quot; in Template::Manual::Directives. For further information on XML, see &lt;http://xml.com/&gt;.</p> <h2>METHODS</h2>
<p>The XML plugin module provides a number of methods to create various other XML plugin objects.</p> <h3>file(name)</h3>
<p>Creates a Template::Plugin::XML::File object. This is a subclass of Template::Plugin::File.</p> <h3>dir(path)</h3>
<p>Creates a Template::Plugin::XML::Directory object. This is a subclass of Template::Plugin::Directory.</p> <h3><b>dom()</b></h3>
<p>Generate a Document Object Module from an XML file. This can be called against a directory, file or an XML plugin object, as long as the source XML filename is defined somewhere along the line.</p>

<pre>    [% dom = XML.dom(filename) %]
    [% file = XML.file(filename);
       dom  = file.dom
    %]
    [% dir = XML.dir(dirname);
       dom = dir.dom(filename)
    %]
</pre> <h3><b>xpath()</b></h3>
<p>Perform XPath queries on the file. Like the <b>dom()</b> method, <b>xpath()</b> can be called against a file, directory or an XML plugin object.</p>

<pre>    [% xpath = XML.xpath(filename) %]
    [% file  = XML.file(filename);
       xpath = file.xpath
    %]
    [% dir   = XML.dir(dirname);
       xpath = dir.xpath(filename)
    %]
</pre> <h3><b>simple()</b></h3>
<p>TODO: As per <b>dom()</b> and <b>xpath()</b> but for XML::Simple</p> <h3><b>rss()</b></h3>
<p>TODO: As per <b>dom()</b>, <b>xpath()</b> and <b>simple()</b> but for XML::RSS</p> <h2>XML PLUGINS</h2>
<p>These are the XML plugins provided in this distribution.</p> <h3>Template::Plugin::XML</h3>
<p>Front-end module to the XML plugin collection.</p> <h3>Template::Plugin::XML::File</h3>
<p>This plugin module is used to represent individual XML files. It is a subclass of the Template::Plugin::File module, providing the additional <b>dom()</b>, <b>xpath()</b>, <b>simple()</b> and other methods relevant to XML files.</p> <h3>Template::Plugin::XML::Directory</h3>
<p>This plugin module is used to represent directories of XML files. It is a subclass of the Template::Plugin::Directory module and provides the same additional XML related methods as Template::Plugin::XML::File.</p> <h3>Template::Plugin::XML::DOM</h3>
<p>Plugin interface providing access to the XML::DOM module.</p>

<pre>    [% USE XD = XML.Dom %]
    [% dom = XD.parse_file('example.xml') %]
    [% pages = dom.getElementsByTagName('page') %]
</pre> <h3>Template::Plugin::XML::RSS</h3>
<p>Plugin interface providing access to the XML::RSS module.</p>

<pre>    [% USE news = XML.RSS('news.rdf') -%]
    [% FOREACH item IN news.items -%]
       * [% item.title %]
    [% END %]
</pre> <h3>Template::Plugin::XML::Simple</h3>
<p>Plugin interface providing access to the XML::Simple module.</p>

<pre>    [%  USE xml = XML.Simple('example.xml') %]
</pre> <h3>Template::Plugin::XML::XPath</h3>
<p>Plugin interface providing access to the XML::XPath module.</p>

<pre>    [% USE xpath = XML.XPath('example.xml');
       bar = xpath.find('/foo/bar');
    %]
</pre> <h2>AUTHORS</h2>
<p>Andy Wardley wrote the Template Toolkit plugin modules, with assistance from Simon Matthews in the case of the XML::DOM plugin. Matt Sergeant wrote the XML::XPath module. Enno Derksen and Clark Cooper wrote the XML::DOM module. Jonathan Eisenzopf wrote the XML::RSS module. Grant McLean wrote the XML::Simple module. Clark Cooper and Larry Wall wrote the XML::Parser module. James Clark wrote the expat library.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996-2007 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template, Template::Plugins, Template::Plugin::XML::DOM, Template::Plugin::XML::RSS, Template::Plugin::XML::Simple, Template::Plugin::XML::XPath</p>
