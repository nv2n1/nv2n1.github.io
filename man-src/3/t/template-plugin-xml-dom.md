---
title: "Template::Plugin::XML::DOM(3)"
name: "template-plugin-xml-dom"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-plugin-xml-dom/"
description: "Template::Plugin::XML::DOM – Plugin interface to XML::DOM"
---

<p>Template::Plugin::XML::DOM – Plugin interface to XML::DOM</p> <h2>SYNOPSIS</h2>
<pre><code>    # load plugin
    [% USE dom = XML.DOM %]
    # also provide XML::Parser options
    [% USE dom = XML.DOM(ProtocolEncoding = 'ISO-8859-1') %]
    # parse an XML file
    [% doc = dom.parse(filename) %]
    [% doc = dom.parse(file = filename) %]
    # parse XML text
    [% doc = dom.parse(xmltext) %]
    [% doc = dom.parse(text = xmltext) %]
    # call any XML::DOM methods on document/element nodes
    [% FOREACH node = doc.getElementsByTagName('report') %]
       * [% node.getAttribute('title') %]   # or [% node.title %]
    [% END %]
    # define VIEW to present node(s)
    [% VIEW report notfound='xmlstring' %]
       # handler block for a &lt;report&gt;...&lt;/report&gt; element
       [% BLOCK report %]
          [% item.content(view) %]
       [% END %]
       # handler block for a &lt;section title="..."&gt;...&lt;/section&gt; element
       [% BLOCK section %]
       &lt;h1&gt;[% item.title %]&lt;/h1&gt;
       [% item.content(view) %]
       [% END %]
       # default template block converts item to string
       [% BLOCK xmlstring; item.toString; END %]
       
       # block to generate simple text
       [% BLOCK text; item; END %]
    [% END %]
    # now present node (and children) via view
    [% report.print(node) %]
    # or print node content via view
    [% node.content(report) %]
    # following methods are soon to be deprecated in favour of views
    [% node.toTemplate %]
    [% node.childrenToTemplate %]
    [% node.allChildrenToTemplate %]</code></pre><h2>DESCRIPTION</h2>
<p>This is a Template Toolkit plugin interfacing to the XML::DOM module. The plugin loads the XML::DOM module and creates an XML::DOM::Parser object which is stored internally. The <b>parse()</b> method can then be called on the plugin to parse an XML stream into a DOM document.</p>

<pre>    [% USE dom = XML.DOM %]
    [% doc = dom.parse('/tmp/myxmlfile') %]
</pre>
<p>The XML::DOM plugin object (i.e. 'dom' in these examples) acts as a sentinel for the documents it creates ('doc' and any others). When the plugin object goes out of scope at the end of the current template, it will automatically call <b>dispose()</b> on any documents that it has created. Note that if you dispose of the the plugin object before the end of the block (i.e. by assigning a new value to the 'dom' variable) then the documents will also be disposed at that point and should not be used thereafter.</p>

<pre>    [% USE dom = XML.DOM %]
    [% doc = dom.parse('/tmp/myfile') %]
    [% dom = 'new value' %]     # releases XML.DOM plugin and calls
                                # dispose() on 'doc', so don't use it!
</pre>
<p>The plugin constructor will also accept configuration options destined for the XML::Parser object:</p>

<pre>    [% USE dom = XML.DOM(ProtocolEncoding = 'ISO-8859-1') %]
</pre> <h2>METHODS</h2> <h3><b>parse()</b></h3>
<p>The <b>parse()</b> method accepts a positional parameter which contains a filename or XML string. It is assumed to be a filename unless it contains a &lt; character.</p>

<pre>    [% xmlfile = '/tmp/foo.xml' %]
    [% doc = dom.parse(xmlfile) %]
    [% xmltext = BLOCK %]
    &lt;xml&gt;
      &lt;blah&gt;&lt;etc/&gt;&lt;/blah&gt;
      ...
    &lt;/xml&gt;
    [% END %]
    [% doc = dom.parse(xmltext) %]
</pre>
<p>The named parameters 'file' (or 'filename') and 'text' (or 'xml') can also be used:</p>

<pre>    [% doc = dom.parse(file = xmlfile) %]
    [% doc = dom.parse(text = xmltext) %]
</pre>
<p>The <b>parse()</b> method returns an instance of the XML::DOM::Document object representing the parsed document in DOM form. You can then call any XML::DOM methods on the document node and other nodes that its methods may return. See XML::DOM for full details.</p>

<pre>    [% FOREACH node = doc.getElementsByTagName('CODEBASE') %]
       * [% node.getAttribute('href') %]
    [% END %]
</pre>
<p>This plugin also provides an AUTOLOAD method for XML::DOM::Node which calls <b>getAttribute()</b> for any undefined methods. Thus, you can use the short form of</p>

<pre>    [% node.attrib %]
</pre>
<p>in place of</p>

<pre>    [% node.getAttribute('attrib') %]
</pre> <h2>PRESENTING DOM NODES USING VIEWS</h2>
<p>You can define a VIEW to present all or part of a DOM tree by automatically mapping elements onto templates. Consider a source document like the following:</p>

<pre>    &lt;report&gt;
      &lt;section title=&quot;Introduction&quot;&gt;
        &lt;p&gt;
        Blah blah.
        &lt;ul&gt;
          &lt;li&gt;Item 1&lt;/li&gt;
          &lt;li&gt;item 2&lt;/li&gt;
        &lt;/ul&gt;
        &lt;/p&gt;
      &lt;/section&gt;
      &lt;section title=&quot;The Gory Details&quot;&gt;
        ...
      &lt;/section&gt;
    &lt;/report&gt;
</pre>
<p>We can load it up via the XML::DOM plugin and fetch the node for the &lt;report&gt; element.</p>

<pre>    [% USE dom = XML.DOM;
       doc = dom.parse(file = filename);
       report = doc.getElementsByTagName('report')
    %]
</pre>
<p>We can then define a VIEW as follows to present this document fragment in a particular way. The Template::Manual::Views documentation contains further details on the VIEW directive and various configuration options it supports.</p>

<pre>    [% VIEW report_view notfound='xmlstring' %]
       # handler block for a &lt;report&gt;...&lt;/report&gt; element
       [% BLOCK report %]
          [% item.content(view) %]
       [% END %]
       # handler block for a &lt;section title=&quot;...&quot;&gt;...&lt;/section&gt; element
       [% BLOCK section %]
       &lt;h1&gt;[% item.title %]&lt;/h1&gt;
       [% item.content(view) %]
       [% END %]
       # default template block converts item to string representation
       [% BLOCK xmlstring; item.toString; END %]
       
       # block to generate simple text
       [% BLOCK text; item; END %]
    [% END %]
</pre>
<p>Each BLOCK defined within the VIEW represents a presentation style for a particular element or elements. The current node is available via the 'item' variable. Elements that contain other content can generate it according to the current view by calling [% item.content(view) %]. Elements that don't have a specific template defined are mapped to the 'xmlstring' template via the 'notfound' parameter specified in the VIEW header. This replicates the node as an XML string, effectively allowing general XML/XHTML markup to be passed through unmodified.</p>
<p>To present the report node via the view, we simply call:</p>

<pre>    [% report_view.print(report) %]
</pre>
<p>The output from the above example would look something like this:</p>

<pre>    &lt;h1&gt;Introduction&lt;/h1&gt;
    &lt;p&gt;
    Blah blah.
    &lt;ul&gt;
      &lt;li&gt;Item 1&lt;/li&gt;
      &lt;li&gt;item 2&lt;/li&gt;
    &lt;/ul&gt;
    &lt;/p&gt;
  
    &lt;h1&gt;The Gory Details&lt;/h1&gt;
    ...
</pre>
<p>To print just the content of the report node (i.e. don't process the 'report' template for the report node), you can call:</p>

<pre>    [% report.content(report_view) %]
</pre> <h2>AUTHORS</h2>
<p>This plugin module was written by Andy Wardley and Simon Matthews.</p>
<p>The XML::DOM module is by Enno Derksen and Clark Cooper. It extends the the XML::Parser module, also by Clark Cooper which itself is built on James Clark's expat library.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2000-2006 Andy Wardley, Simon Matthews.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template::Plugin, XML::DOM, XML::Parser</p>
