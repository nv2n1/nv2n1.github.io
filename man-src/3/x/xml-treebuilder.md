---
title: "XML::TreeBuilder(3)"
name: "xml-treebuilder"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-treebuilder/"
description: "XML::TreeBuilder – Parser that builds a tree of XML::Element objects"
---

<p>XML::TreeBuilder – Parser that builds a tree of XML::Element objects</p> <h2>SYNOPSIS</h2>
<pre><code>  foreach my $file_name (@ARGV) {
    my $tree = XML::TreeBuilder-&gt;new({ 'NoExpand' =&gt; 0, 'ErrorContext' =&gt; 0 }); # empty tree
    $tree-&gt;parse_file($file_name);
    print "Hey, here's a dump of the parse tree of $file_name:\n";
    $tree-&gt;dump; # a method we inherit from XML::Element
    print "And here it is, bizarrely rerendered as XML:\n",
      $tree-&gt;as_XML, "\n";
    
    # Now that we're done with it, we must destroy it.
    $tree = $tree-&gt;delete;
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module uses XML::Parser to make XML document trees constructed of XML::Element objects (and XML::Element is a subclass of HTML::Element adapted for XML). XML::TreeBuilder is meant particularly for people who are used to the HTML::TreeBuilder / HTML::Element interface to document trees, and who don't want to learn some other document interface like XML::Twig or XML::DOM.</p>
<p>The way to use this class is to:</p>
<p>1. start a new (empty) XML::TreeBuilder object.</p>
<p>2. set any of the &quot;store&quot; options you want.</p>
<p>3. then parse the document from a source by calling &quot;$x-&gt;parsefile(...)&quot; or &quot;$x-&gt;parse(...)&quot; (See XML::Parser docs for the options that these two methods take)</p>
<p>4. do whatever you need to do with the syntax tree, presumably involving traversing it looking for some bit of information in it,</p>
<p>5. and finally, when you're done with the tree, call $tree-&gt;delete to erase the contents of the tree from memory. This kind of thing usually isn't necessary with most Perl objects, but it's necessary for TreeBuilder objects. See HTML::Element for a more verbose explanation of why this is the case.</p> <h2>METHODS AND ATTRIBUTES</h2>
<p>XML::TreeBuilder is a subclass of XML::Element, which in turn is a subclass of HTML:Element. You should read and understand the documentation for those two modules.</p>
<p>An XML::TreeBuilder object is just a special XML::Element object that allows you to call these additional methods:</p>
<dl> 
<dt>$root = XML::TreeBuilder-&gt;<b>new()</b></dt> 
<dd>Construct a new XML::TreeBuilder object. <p>Parameters:</p> </dd>
</dl> <dl> 
<dt>NoExpand</dt> 
<dd> <pre>    Passed to XML::Parser. Do not Expand external entities.
    Default: undef
    </pre> </dd> 
<dt>ErrorContext</dt> 
<dd> <pre>    Passed to XML::Parser. Number of context lines to generate on errors.
    Default: undef
    </pre> </dd> 
<dt>catalog</dt> 
<dd> <pre>    Path to an Oasis XML catalog. Passed to XML::Catalog to resolve entities if NoExpand is not set.
    Default: $ENV{XML_CATALOG_FILES} || '/etc/xml/catalog'
    </pre> </dd>
</dl> 
<dl> 
<dt>$root-&gt;eof</dt> 
<dd>Deletes parser object.</dd> 
<dt>$root-&gt;parse(...options...)</dt> 
<dd>Uses XML::Parser's &quot;parse&quot; method to parse XML from the source(s?) specified by the options. See XML::Parse</dd> 
<dt>$root-&gt;parsefile(...options...)</dt> 
<dd>Uses XML::Parser's &quot;parsefile&quot; method to parse XML from the source(s?) specified by the options. See XML::Parse</dd> 
<dt>$root-&gt;parse_file(...options...)</dt> 
<dd>Simply an alias for &quot;parsefile&quot;.</dd> 
<dt>$root-&gt;store_comments(value)</dt> 
<dd>This determines whether TreeBuilder will normally store comments found while parsing content into $root. Currently, this is off by default.</dd> 
<dt>$root-&gt;store_declarations(value)</dt> 
<dd>This determines whether TreeBuilder will normally store markup declarations found while parsing content into $root. Currently, this is off by default.</dd> 
<dt>$root-&gt;store_pis(value)</dt> 
<dd>This determines whether TreeBuilder will normally store processing instructions found while parsing content into $root. Currently, this is off (false) by default.</dd> 
<dt>$root-&gt;store_cdata(value)</dt> 
<dd>This determines whether TreeBuilder will normally store CDATA sectitons found while parsing content into $root. Adds a ~cdata node. <p>Currently, this is off (false) by default.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>XML::Parser, XML::Element, HTML::TreeBuilder, HTML::DOMbo.</p>
<p>And for alternate XML document interfaces, XML::DOM and XML::Twig.</p> <h2>COPYRIGHT AND DISCLAIMERS</h2>
<p>Copyright (c) 2000,2004 Sean M. Burke. All rights reserved. Copyright (c) 2010,2011,2013 Jeff Fearn. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>AUTHOR</h2>
<p>Current Author: 	Jeff Fearn &lt;jfearn@cpan.org&gt;.</p>
<p>Former Authors: 	Sean M. Burke, &lt;sburke@cpan.org&gt;</p>
