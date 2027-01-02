---
title: "Template::Plugin::XML::XPath(3)"
name: "template-plugin-xml-xpath"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-plugin-xml-xpath/"
description: "Template::Plugin::XML::XPath – Plugin interface to XML::XPath"
---

<p>Template::Plugin::XML::XPath – Plugin interface to XML::XPath</p> <h2>SYNOPSIS</h2>
<pre><code>    # load plugin and specify XML file to parse
    [% USE xpath = XML.XPath(xmlfile) %]
    [% USE xpath = XML.XPath(file =&gt; xmlfile) %]
    [% USE xpath = XML.XPath(filename =&gt; xmlfile) %]
    # load plugin and specify XML text to parse
    [% USE xpath = XML.XPath(xmltext) %]
    [% USE xpath = XML.XPath(xml =&gt; xmltext) %]
    [% USE xpath = XML.XPath(text =&gt; xmltext) %]
    # then call any XPath methods (see XML::XPath docs)
    [% FOREACH page = xpath.findnodes('/html/body/page') %]
       [% page.getAttribute('title') %]
    [% END %]
    # define VIEW to present node(s)
    [% VIEW repview notfound='xmlstring' %]
       # handler block for a &lt;report&gt;...&lt;/report&gt; element
       [% BLOCK report %]
          [% item.content(view) %]
       [% END %]
       # handler block for a &lt;section title="..."&gt;...&lt;/section&gt; element
       [% BLOCK section %]
       &lt;h1&gt;[% item.getAttribute('title') | html %]&lt;/h1&gt;
       [% item.content(view) %]
       [% END %]
       # default template block passes tags through and renders
       # out the children recursivly
       [% BLOCK xmlstring; 
          item.starttag; item.content(view); item.endtag;
       END %]
       
       # block to generate simple text
       [% BLOCK text; item | html; END %]
    [% END %]
    # now present node (and children) via view
    [% repview.print(page) %]
    # or print node content via view
    [% page.content(repview) %]</code></pre><h2>DESCRIPTION</h2>
<p>This is a Template Toolkit plugin interfacing to the XML::XPath module.</p>
<p>All methods implemented by the XML::XPath modules are available. In addition, the XML::XPath::Node::Element module implements present($view) and content($view) methods method for seamless integration with Template Toolkit VIEWs. The XML::XPath::Node::Text module is also adorned with a present($view) method which presents itself via the view using the 'text' template.</p>
<p>To aid the reconstruction of XML, methods starttag and endtag are added to XML::XPath::Node::Element which return the start and end tag for that element. This means that you can easily do:</p>

<pre>  [% item.starttag %][% item.content(view) %][% item.endtag %]
</pre>
<p>To render out the start tag, followed by the content rendered in the view &quot;view&quot;, followed by the end tag.</p> <h2>AUTHORS</h2>
<p>This plugin module was written by Andy Wardley.</p>
<p>The XML::XPath module is by Matt Sergeant.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996-2006 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template::Plugin, XML::XPath, XML::Parser</p>
