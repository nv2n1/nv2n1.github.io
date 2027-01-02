---
title: "Template::Plugin::XML::LibXML(3)"
name: "template-plugin-xml-libxml"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-plugin-xml-libxml/"
description: "Template::Plugin::XML::LibXML – XML::LibXML Template Toolkit Plugin"
---

<p>Template::Plugin::XML::LibXML – XML::LibXML Template Toolkit Plugin</p> <h2>SYNOPSIS</h2>
<pre><code>   [% USE docroot = XML.LibXML("helloworld.xml") %]
   The message is: [% docroot.find("/greeting/text") %]</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a plugin for the XML::LibXML module. It can be utilised the same as any other Template Toolkit plugin, by using a USE statement from within a Template. The use statment will return a reference to root node of the parsed document</p> <h3>Specifying a Data Source</h3>
<p>The plugin is capable of using either a string, a filename or a filehandle as a source for either XML data, or HTML data which will be converted to XHTML internally.</p>
<p>The USE statement can take one or more arguments to specify what XML should be processed. If only one argument is passed then the plugin will attempt to guess how what it has been passed should be interpreted.</p>
<p>When it is forced to guess what type of data it is used the routine will first look for an open filehandle, which if it finds it will assume it's a filehandle to a file containing XML. Failing this (in decreasing order) it will look for the chars &quot;&lt;?xml&quot; at the start of what it was passed (and assume it's an XML string,) look for a &quot;&lt;html&gt;&quot; tag (and assume it's HTML string,) look for a &quot;&lt;&quot; (and assume it's XML string without a header,) or assume what it's been passed is the filename to a file containing XML.</p>
<p>In the interests of being explicit, you may specify the type of data you are loading using the same names as in the <b>XML::LibXML</b> documentation:</p>

<pre>   # value contains the xml string
   [% USE docroot = XML.LibXML(string =&gt; value) %]
   # value contains the filename of the xml
   [% USE docroot = XML.LibXML(file =&gt; value) %]
   # value contains an open filehandle to some xml
   [% USE docroot = XML.LibXML(fh =&gt; value) %]
   # value contains the html string
   [% USE docroot = XML.LibXML(html_string =&gt; value) %]
   # value contains the filename of the html
   [% USE docroot = XML.LibXML(html_file =&gt; value) %]
   # value contains an open filehandle to some html
   [% USE docroot = XML.LibXML(html_fh =&gt; value) %]
</pre>
<p>Or, if you want you can use similar names to that the XML.XPath plugin uses:</p>

<pre>   # value contains the xml string
   [% USE docroot = XML.LibXML(xml =&gt; value) %] or
   [% USE docroot = XML.LibXML(text =&gt; value) %]
   # value contains the filename of the xml
   [% USE docroot = XML.LibXML(filename =&gt; value) %]
   # value contains the html string
   [% USE docroot = XML.LibXML(html =&gt; value) %] or
   [% USE docroot = XML.LibXML(html_text =&gt; value) %]
   # value contains the filename of the html
   [% USE docroot = XML.LibXML(html_file =&gt; value) %]
   [% USE docroot = XML.LibXML(html_filename =&gt; value) %]
</pre>
<p>You can provide extra arguments which will be used to set parser options. See XML::LibXML for details on these. I will repeat the following warning however: &quot;LibXML options are global (unfortunately this is a limitation of the underlying implementation, not this interface)...Note that even two forked processes will share some of the same options, so be careful out there!&quot;</p>

<pre>   # turn off expanding entities
   [% USE docroot = XML.LibXML(&quot;file.xml&quot;,
                               expand_entities =&gt; 0);
</pre> <h3>Obtaining Parts of an XML Document</h3>
<p>XML::LibXML provides two simple mechanisms for obtaining sections of the XML document, both of which can be used from within the Template Toolkit</p>
<p>The first of these is to use a XPath statement. Simple values can be found with the &quot;findvalue&quot; routine:</p>

<pre>  # get the title attribute of the first page node
  # (note xpath starts counting from one not zero)
  [% docroot.findvalue(&quot;/website/section/page[1]/@title&quot;); %]
  # get the text contained within a node
  [% htmldoc.findvalue(&quot;/html/body/h1[1]/text()&quot;) %]
</pre>
<p>Nodes of the xml document can be found with the &quot;findnodes&quot;</p>

<pre>  # get all the pages ('pages' is a list of nodes)
  [% pages = docroot.findnodes(&quot;/website/section/page&quot;) %]
  # get the first page (as TT folds single elements arrays
  # to scalars, 'page1' is the one node that matched)
  [% page1 = docroot.findnodes(&quot;/website/section/page[1]&quot;) %]
</pre>
<p>Then further xpath commands can then be applied to those nodes in turn:</p>

<pre>  # get the title attribute of the first page
  [% page1.findvalue(&quot;@title&quot;) %]
</pre>
<p>An alternative approach is to use individual method calls to move around the tree. So the above could be written:</p>

<pre>  # get the text of the h1 node
   [% htmlroot.documentElement
              .getElementsByLocalName(&quot;body&quot;).first
              .getElementsByLocalName(&quot;h1&quot;).first
              .textContent %]
  # get the title of the first page
  [% docroot.documentElement
            .getElementsByLocalName(&quot;section&quot;).first
            .getElementsByLocalName(&quot;page&quot;).first
            .getAttribute(&quot;title&quot;) %]
</pre>
<p>You should use the technique that makes the most since in the particular situation. These approaches can even be mixed:</p>

<pre>  # get the first page title
  [% page1 = htmlroot.findnodes(&quot;/website/section/page[1]&quot;);
     page1.getAttribute(&quot;title&quot;) %]
</pre>
<p>Much more information can be found in XML::LibXML::Node.</p> <h3>Rendering XML</h3>
<p>The simplest way to use this plugin is simply to extract each value you want to print by hand</p>

<pre>   The title of the first page is '[%
    docroot.findvalue(&quot;/website/section/page[1]/@title&quot;) %]'
</pre>
<p>or</p>

<pre>   The title of the first page is '[%
     docroot.documentElement
            .getElementsByLocalName(&quot;section&quot;).first
            .getElementsByLocalName(&quot;page&quot;).first
            .getAttribute(&quot;title&quot;) %]'
</pre>
<p>You might want to discard whitespace from text areas. XPath can remove all leading and following whitespace, and condense all multiple spaces in the text to single spaces.</p>

<pre>   &lt;p&gt;[% htmlroot.findvalue(&quot;normalize-space(
                              /html/body/p[1]/text()
                           )&quot; | html %]&lt;/p&gt;
</pre>
<p>Note that, as above, when we're inserting the values extracted into a XML or HTML document we have to be careful to re-encode the attributes we need to escape with something like the html filter. A slightly more advanced technique is to extract a whole node and use the toString method call on it to convert it to a string of XML. This is most useful when you are extracting an existing chunk of XML en mass, as things like &lt;b&gt; and &lt;i&gt; tags will be passed thought correctly and entities will be encoded suitably (for example '&quot;' will be turned into '&amp;quot;')</p>

<pre>  # get the second paragraph and insert it here as XML
  [% htmlroot.findnodes(&quot;/html/body/p[2]&quot;).toString %]
</pre>
<p>The most powerful technique is to use a view (as defined by the VIEW keyword) to recursively render out the XML. By loading this plugin &quot;present&quot; methods will be created in the <b>XML::LibXML::Node</b> classes and subclasses. Calling &quot;present&quot; on a node with a VIEW will cause it to be rendered by the view block matching the local name of that node (with any non alphanumeric charecters turned to underscores. So a &lt;author&gt; tag will be rendered by the 'author' block. Text nodes will call the 'text' block with the text of the node.</p>
<p>As the blocks can refer back to both the node it was called with and the view they can choose to recursively render out it's children using the view again. To better facilitate this technique the extra methods &quot;starttag&quot; (recreate a string of the starting tag, including attributes,) &quot;endtag&quot; (recreate a string of the ending tag) and &quot;content&quot; (when called with a view, will render by calling all the children of that node in turn with that view) have been added.</p>
<p>This is probably best shown with a well commented example:</p>

<pre>  # create the view
  [% VIEW myview notfound =&gt; 'passthru' %]
    # default tag that will recreate the tag 'as is' meaning
    # that unknown tags will 'passed though' by the view
    [% BLOCK passthru; item.starttag;
                       item.content(view);
                       item.endtag;
    END %]
    # convert all sections to headed paragraphs
    [% BLOCK section %]
    &lt;h2&gt;[% item.getAttribute(&quot;title&quot;) %]&lt;/h2&gt;
    &lt;p&gt;[% item.content(view) %]&lt;/p&gt;
    [% END %]
    # urls link to themselves
    [% BLOCK url %]
    &lt;a href=&quot;[% item.content(view) %]&quot;&gt;[% item.content(view) %]&lt;/a&gt;
    [% END %]
    # email link to themselves with mailtos
    [% BLOCK email %]
    &lt;a href=&quot;mailto:[% item.content(view) %]&quot;&gt;[% item.content(view) %]&lt;/a&gt;
    [% END %]
    # make pod links bold
    [% BLOCK pod %]
    &lt;b&gt;[% item.content(view) %]&lt;/b&gt;
    [% END %]
    # render text, re-encoding the attributes as we go
    [% BLOCK text; item | html; END %]
    # render arrays out
    [% BLOCK list; FOREACH i = item; view.print(i); END ; END %]
  [% END %]
  # use it to render the paragraphs
  [% USE doc = XML.LibXML(&quot;mydoc.xml&quot;) %]
  &lt;html&gt;
   &lt;head&gt;
    &lt;title&gt;[% doc.findvalue(&quot;/doc/page[1]/@title&quot;) %]&lt;/title&gt;
   &lt;/head&gt;
   &lt;body&gt;
    [% sections = doc.findnodes(&quot;/doc/page[1]/section&quot;);
       FOREACH section = sections %]
    &lt;!-- next section --&gt;
    [% section.present(myview);
       END %]
   &lt;/body&gt;
  &lt;/html&gt;
</pre> <h2>BUGS</h2>
<p>In order to detect if a scalar is an open filehandle (which is used if the USE isn't explicit about it's data source) this plugin uses the &quot;openhandle&quot; routine from <b>Scalar::Util</b>. If you do not have <b>Scalar::Util</b> installed, or the version of <b>Scalar::Util</b> is sufficiently old that it does not support the &quot;openhandle&quot; routine then a much cruder &quot;defined(fileno $scalar)&quot; check will be employed.</p>
<p>Bugs may be reported either via the CPAN RT at http://rt.cpan.org/NoAuth/Bugs.html?Dist=Template-Plugin-XML-LibXML or via the Template Toolkit mailing list: http://www.template-toolkit.org/mailman/listinfo/templates or direct to the author</p> <h2>AUTHOR</h2>
<p>Written by Mark Fowler &lt;mark@twoshortplanks.com&gt;</p>
<p>Copyright Mark Fowler 2002-3, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>This module wouldn't have been possible without the wonderful work that has been put into the libxml library by the gnome team or the equally wonderful work put in by Matt Sergeant and Christian Glahn in creating XML::LibXML.</p> <h2>SEE ALSO</h2>
<p>Template, Template::Plugin, XML::LibXML, XML::LibXML::Node.</p>
<p>On a similar note, you may want to see Template::Plugin::XML::XPath.</p>
<p>The t/test directory in the Template-Plugin-XML-LibXML distribution contains all the example XML files discussed in this documentation.</p>
