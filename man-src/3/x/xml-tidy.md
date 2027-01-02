---
title: "XML::Tidy(3)"
name: "xml-tidy"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-tidy/"
description: "XML::Tidy – tidy indenting of XML documents"
---

<p>XML::Tidy – tidy indenting of XML documents</p> <h2>VERSION</h2>
<p>This documentation refers to version 1.20 of XML::Tidy, which was released on Sun Jul 9 09:43:30:08 -0500 2017.</p> <h2>SYNOPSIS</h2>
<pre><code>  #!/usr/bin/perl
  use strict;use  warnings;
  use   utf8;use XML::Tidy;
  # create new   XML::Tidy object by loading:  MainFile.xml
  my $tidy_obj = XML::Tidy-&gt;new('filename' =&gt; 'MainFile.xml');
  #   tidy  up  the  indenting
     $tidy_obj-&gt;tidy();
  #             write out changes back     to  MainFile.xml
     $tidy_obj-&gt;write();</code></pre><h2>DESCRIPTION</h2>
<p>This module creates XML document objects (with inheritance from XML::XPath) to tidy mixed-content (i.e., non-data) text node indenting. There are also some other handy member functions to compress and expand your XML document object (into either a compact XML representation or a binary one).</p> <h2>USAGE</h2> <h3><b>new()</b></h3>
<p>This is the standard Tidy object constructor. Except for the added 'binary' option, it can take the same parameters as an XML::XPath object constructor to initialize the XML document object. These can be any one of:</p>

<pre>  'filename' =&gt; 'SomeFile.xml'
  'binary'   =&gt; 'SomeBinaryFile.xtb'
  'xml'      =&gt; $variable_which_holds_a_bunch_of_XML_data
  'ioref'    =&gt; $file_InputOutput_reference
  'context'  =&gt; $existing_node_at_specified_context_to_become_new_obj
</pre> <h3><b>reload()</b></h3>
<p>The <b>reload()</b> member function causes the latest data contained in a Tidy object to be re-parsed (which re-indexes all nodes).</p>
<p>This can be necessary after modifications have been made to nodes which impact the tree node hierarchy because XML::XPath's <b>find()</b> member preserves state information which can get out-of-sync.</p>
<p><b>reload()</b> is probably rarely useful by itself but it is needed by <b>strip()</b> and <b>prune()</b> so it is exposed as a method in case it comes in handy for other uses.</p> <h3><b>strip()</b></h3>
<p>The <b>strip()</b> member function searches the Tidy object for all mixed-content (i.e., non-data) text nodes and empties them out. This will basically unformat any markup indenting.</p>
<p><b>strip()</b> is used by <b>compress()</b> and <b>tidy()</b> but it is exposed because it is also worthwhile by itself.</p> <h3><b>tidy()</b></h3>
<p>The <b>tidy()</b> member function can take a single optional parameter as the string that should be inserted for each indent level. Some examples:</p>

<pre>  # Tidy up indenting with default two  (2) spaces per indent level
     $tidy_obj-&gt;tidy();
  # Tidy up indenting with         four (4) spaces per indent level
     $tidy_obj-&gt;tidy('    ');
  # Tidy up indenting with         one  (1) tab    per indent level
     $tidy_obj-&gt;tidy('tab' );
  # Tidy up indenting with         two  (2) tabs   per indent level
     $tidy_obj-&gt;tidy(&quot;\t\t&quot;);
</pre>
<p>The default behavior is to use two (2) spaces for each indent level. The Tidy object gets all mixed-content (i.e., non-data) text nodes reformatted to appropriate indent levels according to tree nesting depth.</p>
<p>NOTE: <b>tidy()</b> disturbs some XML escapes in whatever ways XML::XPath does. It has been brought to my attention that these modules also strip CDATA tags from XML files / data they operate on. Even though CDATA tags don't seem very common, I would very much like for them to work smoothly too. Hopefully the vast majority of files will work fine and future support for any of the more rare types can be added later.</p>
<p>Additionally, please take notice that every call to <b>tidy()</b> (as well as reload, strip, and most other XML::Tidy functions) leak some memory due to their usage of XPath's findnodes command. This issue was described helpfully at &lt;HTTPS://RT.CPAN.Org/Ticket/Display.html?id=120296&gt;. Thanks to Jozef!</p> <h3><b>compress()</b></h3>
<p>The <b>compress()</b> member function calls <b>strip()</b> on the Tidy object then creates an encoded comment which contains the names of elements and attributes as they occurred in the original document. Their respective element and attribute names are replaced with just the appropriate index throughout the document.</p>
<p><b>compress()</b> can accept a parameter describing which node types to attempt to shrink down as abbreviations. This parameter should be a string of just the first letters of each node type you wish to include as in the following mapping:</p>

<pre>  e = elements
  a = attribute   keys
  v = attribute values *EXPERIMENTAL*
  t = text       nodes *EXPERIMENTAL*
  c = comment    nodes *EXPERIMENTAL*
  n = namespace  nodes *not-yet-implemented*
</pre>
<p>Attribute values ('v') and text nodes ('t') both seem to work fine with current tokenization. I've still labeled them EXPERIMENTAL because they seem more likely to cause problems than valid element or attribute key names. I have some bugs in the comment node compression which I haven't been able to find yet so that one should be avoided for now. Since these three node types ('vtc') all require tokenization, they are not included in default compression ('ea'). An example call which includes values and text would be:</p>

<pre>  $tidy_obj-&gt;compress('eavt');
</pre>
<p>The original document structure (i.e., node hierarchy) is preserved. <b>compress()</b> significantly reduces the file size of most XML documents for when size matters more than immediate human readability. <b>expand()</b> performs the opposite conversion.</p> <h3><b>expand()</b></h3>
<p>The <b>expand()</b> member function reads any XML::Tidy::compress comments from the Tidy object and uses them to reconstruct the document that was passed to <b>compress()</b>.</p> <h3>bcompress('BinaryOutputFilename.xtb')</h3>
<p>The <b>bcompress()</b> member function stores a binary representation of any Tidy object. The format consists of:</p>

<pre>  0) a null-terminated version string
  1) a byte specifying how many bytes later indices will be
  2) the number of bytes from 1 above to designate the total string  count
  3) the number of null-terminated          strings from 2 above
  4) the number of bytes from 1 above to designate the total integer count
  5) the number of 4-byte                  integers from 4 above
  6) the number of bytes from 1 above to designate the total float   count
  7) the number of 8-byte (double-precision) floats from 6 above
  8) node index sets until the end of the file
</pre>
<p>Normal node index sets consist of two values. The first is an index (again the number of bytes long comes from 1) into the three lists as if they were all linear. The second is a single-byte integer identifying the node type (using standard DOM node type enumerations).</p>
<p>A few special cases exist in node index sets though. If the index is null, it is interpreted as a close-element tag (so no accompanying type value is read). On the other end, when the index is non-zero, the type value is always read. In the event that the type corresponds to an attribute or a processing instruction, the next index is read (without another accompanying type value) in order to complete the data fields required by those node types.</p>
<p>NOTE: Please bear in mind that the encoding of binary integers and floats only works properly if the values are not surrounded by spaces or other delimiters and each is contained in its own single node. This is necessary to enable thorough reconstruction of whitespace from the original document. I recommend storing every numerical value as an isolated attribute value or text node without any surrounding whitespace.</p>

<pre>  # Examples which encode all numbers as binary:
  &lt;friend name=&quot;goodguy&quot; category=&quot;15&quot;&gt;
    &lt;hitpoints&gt;31.255&lt;/hitpoints&gt;
    &lt;location&gt;
      &lt;x&gt;-15.65535&lt;/x&gt;
      &lt;y&gt;16383.7&lt;/y&gt;
      &lt;z&gt;-1023.63&lt;/z&gt;
    &lt;/location&gt;
  &lt;/friend&gt;
  # Examples which encode all numbers as strings:
  &lt;enemy name=&quot;badguy&quot; category=&quot; 666 &quot;&gt;
    &lt;hitpoints&gt; 2.0 &lt;/hitpoints&gt;
    &lt;location&gt; 4.0 -2.0 4.0 &lt;/location&gt;
  &lt;/enemy&gt;
</pre>
<p>The default file extension is .xtb (for XML::Tidy Binary).</p> <h3>bexpand('BinaryInputFilename.xtb')</h3>
<p>The <b>bexpand()</b> member function reads a binary file which was previously written from <b>bcompress()</b>. <b>bexpand()</b> is an XML::Tidy object constructor like <b>new()</b> so it can be called like:</p>

<pre>  my $xtbo = XML::Tidy-&gt;bexpand('BinaryInputFilename.xtb');
</pre> <h3><b>prune()</b></h3>
<p>The <b>prune()</b> member function takes an XPath location to remove (along with all attributes and child nodes) from the Tidy object. For example, to remove all comments:</p>

<pre>  $tidy_obj-&gt;prune('//comment()');
</pre>
<p>or to remove the third baz (XPath indexing is 1-based):</p>

<pre>  $tidy_obj-&gt;prune('/foo/bar/baz[3]');
</pre>
<p>Pruning your XML tree is a form of tidying too so it snuck in here. =)</p> <h3><b>write()</b></h3>
<p>The <b>write()</b> member function can take an optional filename parameter to write out any changes to the Tidy object. If no parameters are given, <b>write()</b> overwrites the original XML document file (if a 'filename' parameter was given to the constructor).</p>
<p><b>write()</b> will <b>croak()</b> if no filename can be found to write to.</p>
<p><b>write()</b> can also take a secondary parameter which specifies an XPath location to be written out as the new root element instead of the Tidy object's root. Only the first matching element is written.</p> <h3><b>toString()</b></h3>
<p>The <b>toString()</b> member function is almost identical to <b>write()</b> except that it takes no parameters and simply returns the equivalent XML string as a scalar. It is a little weird because normally only XML::XPath::Node objects have a <b>toString()</b> member but I figure it makes sense to extend the same syntax to the parent object as well, since it is a useful option.</p> <h2>createNode Wrappers</h2>
<p>The following are just aliases to Node constructors. They'll work with just the unique portion of the node type as the member function name.</p> <h3>e() or <b>el()</b> or <b>elem()</b> or <b>createElement()</b></h3>
<p>wrapper for XML::XPath::Node::Element-&gt;<b>new()</b></p> <h3>a() or <b>at()</b> or <b>attr()</b> or <b>createAttribute()</b></h3>
<p>wrapper for XML::XPath::Node::Attribute-&gt;<b>new()</b></p> <h3>c() or <b>cm()</b> or <b>cmnt()</b> or <b>createComment()</b></h3>
<p>wrapper for XML::XPath::Node::Comment-&gt;<b>new()</b></p> <h3>t() or <b>tx()</b> or <b>text()</b> or <b>createTextNode()</b></h3>
<p>wrapper for XML::XPath::Node::Text-&gt;<b>new()</b></p> <h3>p() or <b>pi()</b> or <b>proc()</b> or <b>createProcessingInstruction()</b></h3>
<p>wrapper for XML::XPath::Node::PI-&gt;<b>new()</b></p> <h3>n() or <b>ns()</b> or <b>nspc()</b> or <b>createNamespace()</b></h3>
<p>wrapper for XML::XPath::Node::Namespace-&gt;<b>new()</b></p> <h2>EXPORTED CONSTANTS</h2>
<p>Since they are sometimes needed to compare against, XML::Tidy also exports the same node constants as XML::XPath::Node (which correspond to DOM values). These include:</p> <h3>UNKNOWN_NODE</h3> <h3>ELEMENT_NODE</h3> <h3>ATTRIBUTE_NODE</h3> <h3>TEXT_NODE</h3> <h3>CDATA_SECTION_NODE</h3> <h3>ENTITY_REFERENCE_NODE</h3> <h3>ENTITY_NODE</h3> <h3>PROCESSING_INSTRUCTION_NODE</h3> <h3>COMMENT_NODE</h3> <h3>DOCUMENT_NODE</h3> <h3>DOCUMENT_TYPE_NODE</h3> <h3>DOCUMENT_FRAGMENT_NODE</h3> <h3>NOTATION_NODE</h3> <h3>ELEMENT_DECL_NODE</h3> <h3>ATT_DEF_NODE</h3> <h3>XML_DECL_NODE</h3> <h3>ATTLIST_DECL_NODE</h3> <h3>NAMESPACE_NODE</h3>
<p>XML::Tidy also exports:</p> <h3>STANDARD_XML_DECL</h3>
<p>which returns a reasonable default XML declaration string (assuming typical &quot;utf-8&quot; encoding).</p> <h2>TODO</h2>
<dl> 
<dt>- fix <b>reload()</b> from messing up Unicode escaped &amp;XYZ; components like Copyright &amp;#xA9; and Registered &amp;#xAE; (probably needs pre and post processing)</dt> 
 
<dt>- write many better UTF-8 tests</dt> 
 
<dt>- support namespaces</dt> 
 
<dt>- handle CDATA</dt> 

</dl> <h2>CHANGES</h2>
<p>Revision history for Perl extension XML::Tidy:</p>
<dl> 
<dt>- 1.20 H79M9hU8 Sun Jul 9 09:43:30:08 -0500 2017</dt> 
<dd>* removed broken Build.PL to resolve &lt;HTTPS://RT.CPAN.Org/Ticket/Display.html?id=122406&gt;. (Thank you, Slaven.)</dd> 
<dt>- 1.18 H78M5qm1 Sat Jul 8 05:52:48:01 -0500 2017</dt> 
<dd>* fixed <b>new()</b> to check file or xml to detect standalone in declaration, from &lt;HTTPS://RT.CPAN.Org/Ticket/Display.html?id=122389&gt; (Thanks Alex!) <p>* traced <b>tidy()</b> memory leak from &lt;HTTPS://RT.CPAN.Org/Ticket/Display.html?id=120296&gt; (Thanks Jozef!) which seems to come from every XPath-&gt;<b>findnodes()</b> call</p> <p>* aligned synopsis comments</p> <p>* updated <b>write()</b> to use output encoding UTF-8 since that's what almost all XML should rely on (with thanks to RJBS for teaching me much from his great talk at &lt;HTTPS://YouTube.Com/watch?v=TmTeXcEixEg&gt;)</p> <p>* collapsed trailing curly braces on code blocks</p> <p>* added croak for any failed file open attempt</p> </dd> 
<dt>- 1.16 G6LM4EST Tue Jun 21 04:14:28:29 -0500 2016</dt> 
<dd>* stopped using my old fragile package generation and manually updated all distribution files (though Dist::Zilla should let me generate much again) <p>* updated license to GPLv3+</p> <p>* fixed 00pod.t and 01podc.t to eval the Test modules from issue and patch: &lt;HTTPS://RT.CPAN.Org/Public/Bug/Display.html?id=85592&gt; (Thanks again MichielB.)</p> <p>* replaced all old '&amp;&amp;' with 'and' in POD</p> </dd> 
<dt>- 1.14 G6JMERCY Sun Jun 19 14:27:12:34 -0500 2016</dt> 
<dd>* separated old PT from VERSION to fix non-numeric issue: &lt;HTTPS://RT.CPAN.Org/Public/Bug/Display.html?id=56073&gt; (Thanks to Slaven.) <p>* removed Unicode from POD but added encoding utf8 anyway to pass tests and resolve issues: &lt;HTTPS://RT.CPAN.Org/Public/Bug/Display.html?id=92434&gt; and &lt;HTTPS://RT.CPAN.Org/Public/Bug/Display.html?id=85592&gt; (Thanks to Sudhanshu and MichielB.)</p> </dd> 
<dt>- 1.12.B55J2qn Thu May 5 19:02:52:49 2011</dt> 
<dd>* made &quot;1.0&quot; float binarize as float again, rather than just &quot;1&quot; int <p>* cleaned up POD and fixed EXPORTED CONSTANTS heads blocking together</p> </dd> 
<dt>- 1.10.B52FpLx Mon May 2 15:51:21:59 2011</dt> 
<dd>* added tests for undefined non-standard XML declaration to suppress warnings</dd> 
<dt>- 1.8.B2AMvdl Thu Feb 10 22:57:39:47 2011</dt> 
<dd>* aligned .t code <p>* added test for newline before -r to try to resolve: &lt;HTTPS://RT.CPAN.Org/Ticket/Display.html?id=65471&gt; (Thanks, Leandro.)</p> <p>* fixed off-by-one error when new gets a readable (non-newline) filename (that's not &quot;filename&quot; without a pre-'filename' param) to resolve: &lt;HTTPS://RT.CPAN.Org/Ticket/Display.html?id=65151&gt; (Thanks, Simone.)</p> </dd> 
<dt>- 1.6.A7RJKwl Tue Jul 27 19:20:58:47 2010</dt> 
<dd>* added head2 POD for EXPORTED CONSTANTS to try to pass t/00podc.t</dd> 
<dt>- 1.4.A7QCvHw Mon Jul 26 12:57:17:58 2010</dt> 
<dd>* hacked a little test for non-UTF-8 decl str to resolve FrankGoss' need for ISO-8859-1 decl encoding to persist through tidying <p>* md sure META.yml is being generated correctly for the CPAN</p> <p>* updated license to GPLv3</p> </dd> 
<dt>- 1.2.75BACCB Fri May 11 10:12:12:11 2007</dt> 
<dd>* made &quot;1.0&quot; float binarize as just &quot;1&quot; int <p>* made ints signed and bounds checked</p> <p>* added new('binary' =&gt; 'BinFilename.xtb') option</p> </dd> 
<dt>- 1.2.54HJnFa Sun Apr 17 19:49:15:36 2005</dt> 
<dd>* fixed <b>tidy()</b> processing instruction stripping problem <p>* added support for binary ints and floats in <b>bcompress()</b></p> <p>* tightened up binary format and added pod</p> </dd> 
<dt>- 1.2.54HDR1G Sun Apr 17 13:27:01:16 2005</dt> 
<dd>* added <b>bcompress()</b> and <b>bexpand()</b> <p>* added <b>compress()</b> and <b>expand()</b></p> <p>* added <b>toString()</b></p> </dd> 
<dt>- 1.2.4CKBHxt Mon Dec 20 11:17:59:55 2004</dt> 
<dd>* added exporting of XML::XPath::Node (DOM) constants <p>* added node object creation wrappers (like LibXML)</p> </dd> 
<dt>- 1.2.4CCJW4G Sun Dec 12 19:32:04:16 2004</dt> 
<dd>* added optional 'xpath_loc' =&gt; to <b>prune()</b></dd> 
<dt>- 1.0.4CAJna1 Fri Dec 10 19:49:36:01 2004</dt> 
<dd>* added optional 'filename' =&gt; to <b>write()</b></dd> 
<dt>- 1.0.4CAAf5B Fri Dec 10 10:41:05:11 2004</dt> 
<dd>* removed 2nd param from <b>tidy()</b> so that 1st param is just indent string <p>* fixed pod errors</p> </dd> 
<dt>- 1.0.4C9JpoP Thu Dec 9 19:51:50:25 2004</dt> 
<dd>* added xplc option to <b>write()</b> <p>* added <b>prune()</b></p> </dd> 
<dt>- 1.0.4C8K1Ah Wed Dec 8 20:01:10:43 2004</dt> 
<dd>* inherited from XPath so that those methods can be called directly <p>* original version (separating Tidy.pm from Merge.pm)</p> </dd>
</dl> <h2>INSTALL</h2>
<p>From the command shell, please run:</p>

<pre>  `perl -MCPAN -e &quot;install XML::Tidy&quot;`
</pre>
<p>or uncompress the package and run the standard:</p>

<pre>  `perl Makefile.PL; make; make test; make install`
</pre> <h2>FILES</h2>
<p>XML::Tidy requires:</p>
<p>Carp to allow errors to <b>croak()</b> from calling sub</p>
<p>XML::XPath to use XPath statements to query and update XML</p>
<p>XML::XPath::XMLParser to parse XML documents into XPath objects</p>
<p>Math::BaseCnv to handle base-64 indexing for <b>compress()</b> and <b>expand()</b></p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to bug-XML-Tidy at RT.CPAN.Org, or through the web interface at <br/> &lt;HTTPS://RT.CPAN.Org/NoAuth/ReportBug.html?Queue=XML-Tidy&gt;. I will be notified, and then you can be updated of progress on your bug <br/> as I address fixes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module (after it is installed) with the perldoc command.</p>

<pre>  `perldoc XML::Tidy`
</pre>
<p>You can also look for information at:</p>

<pre>    RT: CPAN's Request Tracker
  HTTPS://RT.CPAN.Org/NoAuth/Bugs.html?Dist=XML-Tidy
    AnnoCPAN: Annotated CPAN documentation
  HTTP://AnnoCPAN.Org/dist/XML-Tidy
    CPAN Ratings
  HTTPS://CPANRatings.Perl.Org/d/XML-Tidy
    Search CPAN
  HTTP://Search.CPAN.Org/dist/XML-Tidy
</pre> <h2>LICENSE</h2>
<p>Most source code should be Free! Code I have lawful authority over is and shall be! Copyright: (c) 2004-2017, Pip Stuart. Copyleft : This software is licensed under the GNU General Public License <br/> (version 3 or later). Please consult &lt;HTTPS://GNU.Org/licenses/gpl-3.0.txt&gt; <br/> for important information about your freedom. This is Free Software: you <br/> are free to change and redistribute it. There is NO WARRANTY, to the <br/> extent permitted by law. See &lt;HTTPS://FSF.Org&gt; for further information.</p> <h2>AUTHOR</h2>
<p>Pip Stuart &lt;Pip@CPAN.Org&gt;</p>
