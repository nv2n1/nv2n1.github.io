---
title: "XML::TreePuller(3)"
name: "xml-treepuller"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-treepuller/"
description: "XML::TreePuller – Pull interface to work with XML document fragments"
---

<p>XML::TreePuller – Pull interface to work with XML document fragments</p> <h2>SYNOPSIS</h2>
<pre><code>  use XML::TreePuller;
  
  $pull = XML::TreePuller-&gt;new(location =&gt; '/what/ever/filename.xml');
  $pull = XML::TreePuller-&gt;new(location =&gt; 'http://urls.too/data.xml');
  $pull = XML::TreePuller-&gt;new(IO =&gt; \*FH);
  $pull = XML::TreePuller-&gt;new(string =&gt; '&lt;xml/&gt;');
  #parse the document and return the root element
  #takes same arguments as new()
  $element = XML::TreePuller-&gt;parse(%ARGS); 
  $pull-&gt;reader; #return the XML::LibXML::Reader object
  $pull-&gt;iterate_at('/xml', 'short'); #read the first part of an element
  $pull-&gt;iterate_at('/xml', 'subtree'); #read the element and subtree
  
  while($element = $pull-&gt;next) { }
  
  $element-&gt;name;
  $element-&gt;text; #fetch text for the element and all children
  $element-&gt;attribute('attribute_name'); #get attribute value
  $element-&gt;attribute; #returns hashref of attributes
  $element-&gt;get_elements; #return all child elements 
  $element-&gt;get_elements('element/path'); #elements from path
  $element-&gt;xpath('/xml'); #search using a XPath</code></pre><h2>ABOUT</h2>
<p>This module implements a tree oriented XML pull processor providing fast and convenient unmarshalling of extremely large XML documents serially. Unmarshalling means the module is intended to turn the XML document into datastructures, not transform it. Tree oriented means the data is returned from the engine as a tree of data replicating the structure of the original XML document. Pull processor means you sequentially ask the engine for more data (the opposite of SAX). This engine also supports breaking the document into fragments so the trees are small enough to fit into RAM.</p> <h3>Features</h3>
<dl> 
<dt>High speed</dt> 
<dd>This framework has been benchmarked to process XML between 1 meg/sec and 70 meg/sec in real world scenarios using the high level interface.</dd> 
<dt>Work with documents too big to fit into RAM</dt> 
<dd>The interface is nearly identical for large documents and small documents.</dd> 
<dt>High level</dt> 
<dd>The document is mapped to a high level XML element class that is easy to use.</dd> 
<dt>Low level</dt> 
<dd>If you need lower level access to the XML document you can treat the element class as a set of arrays representing the structure of your document or you can work with the XML::LibXML::Reader instance directly.</dd>
</dl> <h3>Justification</h3>
<p>&quot;Another XML processing scheme? Why don't you create a new template parsing framework to go with it!?&quot; -- If I had a trillion dollars for every time I've heard this I could bail out the US Government (as of Apr 26, 2010 that is). When I set out to create the replacement for Parse::MediaWikiDump I started by benchmarking the performance of existing XML processing frameworks (XML::SAX (all of them), XML::Parser, and higher level frameworks such as XML::Twig). The results of my research was that there exists no very fast pull oriented high level framework for processing XML.</p>
<p>I set about building MediaWiki::DumpFile using a base of XML::LibXML::Reader and XML::CompactTree; I wound up with a reconfigurable XML processing engine that I rather liked so I decided to publish it on CPAN.</p> <h2>STATUS</h2>
<p>This software is currently ALPHA quality - the only known use is MediaWiki::DumpFile which is itself becoming tested in production. The API is not stable and there may be bugs: please report success and failure to the author below.</p> <h2>XML::TreePuller</h2> <h3>METHODS</h3>
<dl> 
<dt>new</dt> 
<dd>The constructor for this class returns an instance of itself; all arguments are passed straight on to XML::LibXML::Reader when it is constructed. See the documentation for a full specification of what you can use but for quick reference:</dd>
</dl> <dl> 
<dt>new(location =&gt; '/what/ever/filename.xml');</dt> 
 
<dt>new(location =&gt; 'http://urls.work.too/data.xml');</dt> 
 
<dt>new(string =&gt; $xml_data);</dt> 
 
<dt>new(IO =&gt; \*FH);</dt> 

</dl> 
<dl> 
<dt>parse</dt> 
<dd>This method takes the same arguments as <b>new()</b> but parses the entire document into an element and returns it; you can use this if you don't need to break the document into chunks.</dd> 
<dt>iterate_at</dt> 
<dd>This method allows you to control the configuration of the processing engine; you specify two arguments: a path to an XML element and an instruction. The engine will move along node by node through the document and keep track of the full path to the current element. The combination of the current path of the XML document in the reader and the instruction to use will cause instances of XML::TreePuller::Element to be available from the &quot;next&quot; method. <p>If <b>iterate_at()</b> is never called then the entire document will be read into a single element at the first invocation of <b>next()</b>.</p> </dd>
</dl> <dl> 
<dt>iterate_at('/path/to/element' =&gt; 'short');</dt> 
<dd>When the path of the current XML element matches the path specified the &quot;next&quot; method will return an instance of XML::TreePuller::Element that holds any attributes and will contain textual data up to the start of another element; there will be no child elements in this element.</dd> 
<dt>iterate_at('/ditto' =&gt; 'subtree');</dt> 
<dd>When the path of the current XML element matches the path specified the &quot;next&quot; method will return an instance of XML::TreePuller::Element that holds the attributes for the element and all of the element textual data and child elements.</dd>
</dl> 
<dl> 
<dt>next</dt> 
<dd>This method is the iterator for the processing system. Each time an instruction is matched it will return an instance of XML::TreePuller::Element. When called in scalar context returns a reference to the next available element or undef when no more data is available. When called in list context it returns a two item list with the first item being the path to the node that was matched and the second item being the next available element; returns an empty list when there is no more data to be processed. <p>The returned path will always be a full path in the document starting at the root element and ending in the element that ultimately matched.</p> </dd> 
<dt>reader</dt> 
<dd>Returns the instance of XML::LibXML::Reader that we are using to parse the XML document. You can move the cursor of the reader if you want but keep this in mind: if you move the cursor of the reader to an element in the document that is at a higher level than the reader was sitting at when you moved it then the reader must move the cursor to an element that was at the same depth in the document as it was at the start; this may cause some parts of the document to be thrown out that you are not expecting.</dd>
</dl> <h2>XML::TreePuller::Element</h2>
<p>This class is how you access the data from XML::TreePuller. XML::TreePuller::Element is implemented as a set of methods that operate on arrays as returned by XML::CompactTree; you are free to work with XML::TreePuller::Element objects just as you would work with data returned from <b>XML::CompactTree::readSubtreeToPerl()</b> and such.</p> <h3>METHODS</h3>
<dl> 
<dt>name</dt> 
<dd>Returns the name of the element as a string</dd> 
<dt>text</dt> 
<dd>Returns the text stored in the element and all subelements as a string; returns an empty string if there is no text</dd> 
<dt>attribute</dt> 
<dd>If called with out any arguments returns a hash reference containing the attribute names as keys and the attribute values as the data. If called with an argument returns the value for the attribute by that name or undef if there is no attribute by that name.</dd> 
<dt>get_elements</dt> 
<dd>Searches this element for any child elements as matched by the path supplied as an argument; the path is relative to the current element. The path is of the format 'element1/element2/element3' where each element name is separated by a forward slash and there are no trailing or leading forward slashes. If no path is specified it returns all of the child elements for the current element. <p>If called in scalar context returns the first element that matches the path; if called in array context returns a list of all elements that matched.</p> </dd> 
<dt>xpath</dt> 
<dd>Perform an XPath query on the element and return the results; if called in list context you'll get all of the elements that matched. If called in scalar context you'll get the first element that matched. XPath support is currently EXPERIMENTAL. <p>The XPath query is rooted at the element so you must include the current element name as part of the path if you are specifying an absolute path to a subelement.</p> </dd>
</dl> <h2>IMPROVING PERFORMANCE</h2>
<p>First of all if you want to improve the throughput of this XML processing system be sure to install XML::CompactTree::XS - once installed this module is used automatically and drastically improves overall performance of unmarshalling the XML from the document (this does not involve XML::TreePuller::Element).</p>
<p>Secondly there are a number of ways to solve problems with this module, see XML::TreePuller::CookBook::Performance for information.</p> <h2>FURTHER READING</h2>
<dl> 
<dt>XML::TreePuller::CookBook::Intro</dt> 
<dd>Gentle introduction to parsing using Atom as an example.</dd> 
<dt>XML::TreePuller::CookBook::Performance</dt> 
<dd>High performance processing of Wikipedia dump files.</dd> 
<dt>XML::TreePuller::CookBook::Patterns</dt> 
 
<dt>XPath Tutorial</dt> 

</dl> <ul> <li>http://www.zvon.org/xxl/XPathTutorial/Output/example1.html</li> <li>http://www.w3schools.com/xpath/</li>
</ul> 
<dl> 
<dt>MediaWiki::DumpFile::Pages</dt> 
<dd>Object oriented recursive descent parser that maps Mediawiki XML dump files into high level Perl objects for working with the data.</dd>
</dl> <h2>LIMITATIONS</h2>
<ul> <li>This module is not XML compliant though it is built from XML compliant components. There may be unexpected behavior compared to proper XML behavior and if this is encountered please open a bug report.</li> <li>XPath support is EXPERIMENTAL (even more so than the rest of this module)</li> <li>There is only support for elements, text in elements, and CDATA blocks - other features of XML are not part of the API and are not tested but may bleed through from the underlying modules used to build this system. If you have an idea on how to add support for these extra features the author is soliciting feedback and patches.</li> <li>Things are pretty arbitrary right now as this module started life as the heart of MediaWiki::DumpFile; it would be nice to bring in more formal XML processing concepts.</li>
</ul> <h2>ATTRIBUTION</h2>
<p>With out the following people this module would not be possible:</p>
<dl> 
<dt>Andrew Rodland</dt> 
<dd>My Perl mentor and friend, his influence has helped me everywhere.</dd> 
<dt>Petr Pajas</dt> 
<dd>As the maintainer of XML::LibXML and creator of XML::CompactTree this module would not be possible with out building on his great work.</dd> 
<dt>Michel Rodriguez</dt> 
<dd>For creating Tree::XPathEngine which made adding XPath support a one day exercise.</dd>
</dl> <h2>AUTHOR</h2>
<p>Tyler Riddle, &quot;&lt;triddle at cpan.org&gt;&quot;</p>
