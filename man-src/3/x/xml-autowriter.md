---
title: "XML::AutoWriter(3)"
name: "xml-autowriter"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-autowriter/"
description: "XML::AutoWriter – DOCTYPE based XML output"
---

<p>XML::AutoWriter – DOCTYPE based XML output</p> <h2>SYNOPSIS</h2>
<pre><code>   use XML::Doctype         NAME =&gt; a, SYSTEM_ID =&gt; 'a.dtd' ;
   use XML::AutoWriter qw( :all :dtd_tags ) ;
   #
   # a.dtd contains:
   #
   #   &lt;!ELEMENT a ( b1, b2?, b3* ) &gt;
   #      &lt;!ATTLIST   a aa1 CDATA       #REQUIRED &gt;
   #   &lt;!ELEMENT b1 ( c1 ) &gt;
   #   &lt;!ELEMENT b2 ( c2 ) &gt;
   #
   b1 ;                # Emits &lt;a&gt;&lt;b1&gt;
   c2( attr=&gt;"val" ) ; # Emits &lt;/b1&gt;&lt;b2&gt;&lt;c2 attr="val"&gt;
   endAllTags ;        # Emits &lt;/c2&gt;&lt;/b2&gt;&lt;/a&gt;
   ## If you've got an XML::Doctype object handy:
   use XML::AutoWriter qw( :dtd_tags ), DOCTYPE =&gt; $doctype ;
   ## If you've saved a preparsed DTD as a perl module
   use FooML::Doctype::v1_0001 ;
   use XML::AutoWriter qw( :dtd_tags ) ;
   ## Or as a normal perl object:
   $writer = XML::AutoWriter-&gt;new( ... ) ;
   $writer-&gt;startTag( 'b1' ) ;
   $writer-&gt;startTag( 'c2' ) ;
   $writer-&gt;end ;</code></pre><h2>STATUS</h2>
<p>Alpha. Use and patch, don't depend on things not changing drastically.</p>
<p>Many methods supplied by XML::Writer are not yet supplied here.</p> <h2>DESCRIPTION</h2>
<p>This module subclasses XML::ValidWriter and provides automatic start and end tag generation, allowing you to emit only the 'important' tags.</p>
<p>See XML::ValidWriter for the details on all functions not documented here.</p> <h3>XML::Writer API compatibility</h3>
<p>Much of the interface is patterned after XML::Writer so that it can possibly be used as a drop-in replacement. It will take awhile before this module emulates enough of XML::Writer to be a drop-in replacement in situations where the more advanced XML::Writer methods are used.</p> <h3>Automatic start tags</h3>
<p>Automatic start tag creation is done when emitting a start tag that is not allowed to be a child of the currently open tag but is allowed to be contained in the currently open tag's subset. In this case, the minimal number of start tags necessary to allow All start tags between the current tag and the desired tag are automatically emitted with no attributes.</p> <h3>Automatic end tags</h3>
<p>If start tag autogeneration fails, then end tag autogeneration is attempted. <b>startTag()</b> scans the stack of currently open tags trying to close as few as possible before start tag autogeneration suceeds.</p>
<p>Explicit end tags may be emitted to prevent unwanted automatic start tags, and, in the future, warnings or errors will be available in place of automatic start and end tag creation.</p> <h2>METHODS AND FUNCTIONS</h2>
<p>All of the routines in this module can be called as either functions or methods unless otherwise noted.</p>
<p>To call these routines as functions use either the DOCTYPE or :dtd_tags options in the parameters to the use statement:</p>

<pre>   use XML::AutoWriter DOCTYPE =&gt; XML::Doctype-&gt;new( ... ) ;
   use XML::AutoWriter qw( :dtd_tags ) ;
</pre>
<p>This associates an XML::AutoWriter and an XML::Doctype with the package. These are used by the routines when called as functions.</p>
<dl> 
<dt>new</dt> 
<dd> <pre>   $writer = XML::AutoWriter-&gt;new( DTD =&gt; $dtd, OUTPUT =&gt; \*FH ) ;
    </pre> <p>Creates an XML::AutoWriter.</p> <p>All other parameters are passed to the XML::ValidWriter base class constructor.</p> </dd> 
<dt>characters</dt> 
<dd> <pre>   characters( 'yabba dabba dooo' ) ;
   $writer-&gt;characters( 'yabba dabba dooo' ) ;
    </pre> <p>If the currently open tag cannot contain #PCDATA, then start tag autogeneration will be attempted, followed by end tag autogeneration.</p> <p>Start tag autogeneration takes place even if you pass in only '', or even (), the empty list.</p> </dd> 
<dt>endTag</dt> 
<dd> <pre>   endTag ;
   endTag( 'a' ) ;
   $writer-&gt;endTag ;
   $writer-&gt;endTag( 'a' ) ;
    </pre> <p>Prints one or more end tags. The tag name is optional and defaults to the most recently emitted start tag if not present.</p> <p>This will emit as many close tags as necessary to close the supplied tag name, or will emit an error if the tag name specified is not open in the output document.</p> </dd> 
<dt>startTag</dt> 
<dd> <pre>   startTag( 'a', attr =&gt; val ) ;  # use default XML::AutoWriter for
                                   # current package.
   $writer-&gt;startTag( 'a', attr =&gt; val ) ;
    </pre> <p>Emits a named start tag with optional attributes. If the named tag cannot be a child of the most recently started tag, then any tags that need to be opened between that one and the named tag are opened.</p> <p>If the named tag cannot be enclosed within the most recently opened tag, no matter how deep, then <b>startTag()</b> tries to end as few started tags as necessary to allow the named tag to be emitted within a tag already on the stack.</p> <p>This warns (once) if no &lt;?xml?&gt; declaration has been emitted. It does not check to see if a &lt;!DOCTYPE...&gt; has been emitted. It dies if an attempt is made to emit a second root element.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Barrie Slaymaker &lt;barries@slaysys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>This module is Copyright 2000, 2005, 2009 Barrie Slaymaker. Some rights reserved.</p>
<p>This module is licensed under your choice of the Artistic, BSD or General Public License.</p>
