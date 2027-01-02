---
title: "XML::ValidWriter(3)"
name: "xml-validwriter"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-validwriter/"
description: "XML::ValidWriter – DOCTYPE driven valid XML output"
---

<p>XML::ValidWriter – DOCTYPE driven valid XML output</p> <h2>SYNOPSIS</h2>
<pre><code>   ## As a normal perl object:
   $writer = XML::ValidWriter-&gt;new(
      DOCTYPE =&gt; $xml_doc_type,
      OUTPUT =&gt; \*FH
   ) ;
   $writer-&gt;startTag( 'b1' ) ;
   $writer-&gt;startTag( 'c2' ) ;
   $writer-&gt;end ;
   ## Writing to a scalar:
   $writer = XML::ValidWriter-&gt;new(
      DOCTYPE =&gt; $xml_doc_type,
      OUTPUT =&gt; \$buf
   ) ;
   ## Or, in scripting mode:
   use XML::Doctype         NAME =&gt; a, SYSTEM_ID =&gt; 'a.dtd' ;
   use XML::ValidWriter qw( :all :dtd_tags ) ;
   b1 ;                # Emits &lt;a&gt;&lt;b1&gt;
   c2( attr=&gt;"val" ) ; # Emits &lt;/b1&gt;&lt;b2&gt;&lt;c2 attr="val"&gt;
   endAllTags ;        # Emits &lt;/c2&gt;&lt;/b2&gt;&lt;/a&gt;
   ## If you've got an XML::Doctype object handy:
   use XML::ValidWriter qw( :dtd_tags ), DOCTYPE =&gt; $doctype ;
   ## If you've saved a preparsed DTD as a perl module
   use FooML::Doctype::v1_0001 ;
   use XML::ValidWriter qw( :dtd_tags ) ;
   #
   # This all assumes that the DTD contains:
   #
   #   &lt;!ELEMENT a ( b1, b2?, b3* ) &gt;
   #      &lt;!ATTLIST   a aa1 CDATA       #REQUIRED &gt;
   #   &lt;!ELEMENT b1 ( c1 ) &gt;
   #   &lt;!ELEMENT b2 ( c2 ) &gt;
   #</code></pre><h2>STATUS</h2>
<p>Alpha. Use and patch, don't depend on things not changing drastically.</p>
<p>Many methods supplied by XML::Writer are not yet supplied here.</p> <h2>DESCRIPTION</h2>
<p>This module uses the DTD contained in an XML::Doctype to enable compile- and run-time checks of XML output validity. It also provides methods and functions named after the elements mentioned in the DTD. If an XML::ValidWriter uses a DTD that mentions the element type TABLE, that instance will provide the methods</p>

<pre>   $writer-&gt;TABLE( $content, ...attrs... ) ;
   $writer-&gt;start_TABLE( ...attrs... ) ;
   $writer-&gt;end_TABLE() ;
   $writer-&gt;empty_TABLE( ...attrs... ) ;
</pre>
<p>. These are created for undeclared elements--those elements not explicitly declared with an &lt;!ELEMENT ..&gt; declaration--as well. If an element type name conflicts with a method, it will not override the internal method.</p>
<p>When an XML::Doctype is parsed, the name of the doctype defines the root node of the document. This name can be changed, though, see XML::Doctype for details.</p>
<p>In addition to the object-oriented API, a function API is also provided. This allows you to import most of the methods of XML::ValidWriter as functions using standard import specifications:</p>

<pre>   use XML::ValidWriter qw( :all ) ; ## Could list function names instead
</pre>
<p>&quot;:all&quot; does not import the functions named after elements mentioned in the DTD, you need to import those tags using &quot;:dtd_tags&quot;:</p>

<pre>   use XML::Doctype NAME =&gt; 'foo', SYSTEM_ID =&gt; 'fooml.dtd' ;
   use XML::ValidWriter qw( :all :dtd_tags ) ;
</pre>
<p>or</p>

<pre>   BEGIN {
      $doctype = XML::Doctype-&gt;new( ... ) ;
   }
   use XML::ValidWriter DOCTYPE =&gt; $doctype, qw( :all :dtd_tags ) ;
</pre> <h3>XML::Writer API compatibility</h3>
<p>Much of the interface is patterned after XML::Writer so that it can possibly be used as a drop-in replacement. It will take awhile before this module emulates enough of XML::Writer to be a drop-in replacement in situations where the more advanced XML::Writer methods are used. If you find you need a method not suported here, write it and send it in!</p>
<p>This was not derived from XML::Writer because XML::Writer does not expose it's stack. Even if it did, it's might be difficult to store enough state in it's stack.</p>
<p>Unlike XML::Writer, this does not call in all of the IO::* family, and method dispatch should be faster. DTD-specific methods are also supported (see &quot;AUTOLOAD&quot;).</p> <h3>Quick and Easy Unix Filter Apps</h3>
<p>For quick applications that provide Unix filter application functionality, XML::ValidWriter and XML::Doctype cooperate to allow you to</p>
<dl> 
<dt>1.</dt> 
<dd>Parse a DTD at compile-time and set that as the default DTD for the current package. This is done using the  <pre>   use XML::Doctype NAME =&gt; 'FooML, SYSTEM_ID =&gt; 'fooml.dtd' ;
    </pre> <p>syntax.</p> </dd> 
<dt>2.</dt> 
<dd>Define and export a set of functions corresponding to start and end tags for all declared and undeclared ELEMENTs in the DTD. This is done by using the &quot;:dtd_tags&quot; export symbol like so:  <pre>   use XML::Doctype     NAME =&gt; 'FooML, SYSTEM_ID =&gt; 'fooml.dtd' ;
   use XML::ValidWriter qw(:dtd_tags) ;
    </pre> <p>If the elements a, b_c, and d-e are referred to in the DTD, the following functions will be exported:</p>  <pre>   a()        end_a()       # like startTag( 'a', ... ) and endTag( 'a' )
   b_c()      end_b_c()
   d_e()      end_d_e()     {'d-e'}()     {'end_d-e'}()
    </pre> <p>These functions emit only tags, unlike the similar functions found in CGI.pm and XML::Generator, which also allow you to pass content in as parameters.</p> <p>See below for details on conflict resolution in the mapping of entity names containing /\W/ to Perl subroutine names.</p> <p>If the elements declared in the DTD might conflict with functions in your package namespace, simple put them in some safe namespace:</p>  <pre>   package FooML ;
   use XML::Doctype         NAME =&gt; 'FooML', SYSTEM_ID =&gt; 'fooml.dtd' ;
   use XML::ValidWriter qw(:dtd_tags) ;
   package Whatever ;
    </pre> <p>The advantage of importing these subroutine names is that perl can then detect use of unknown tags at compile time.</p> <p>If you don't want to use the default DTD, use the &quot;-dtd&quot; option:</p>  <pre>   BEGIN { $dtd = XML::Doctype-&gt;new( .... ) }
   use XML::ValidWriter qw(:dtd_tags), -dtd =&gt; \$dtd ;
    </pre> </dd> 
<dt>3.</dt> 
<dd>Use the default DTD to validate emitted XML. <b>startTag()</b> and <b>endTag()</b> will check the tag being emitted against the list of currently open tags and either emit a minimal set of missing end and start tags necessary to achieve document validity or produce errors or warnings. <p>Since the functions created by the &quot;:dtd_tags&quot; export symbol are wrappers around <b>startTag()</b> and <b>endTag()</b>, they provide this functionality as well.</p> <p>So, if you have a DTD like</p>  <pre>   &lt;!ELEMENT a ( b1, b2?, b3* ) &gt;
       &lt;!ATTLIST   a aa1 CDATA       #REQUIRED &gt;
   &lt;!ELEMENT b1 ( c1 ) &gt;
   &lt;!ELEMENT b2 ( c2 ) &gt;
   &lt;!ELEMENT b3 ( c3 ) &gt;
    </pre> <p>you can do this:</p>  <pre>   use XML::Doctype     NAME =&gt; 'a', SYSTEM_ID =&gt; 'a.dtd' ;
   use XML::ValidWriter ':dtd_tags' ;
   getDoctype-&gt;element_decl('a')-&gt;attdef('aa1')-&gt;default_on_write('foo') ;
   a ;
      b1 ;
         c1 ;
         end_c1 ;
      end_b1 ;
      b3 ;
         c3( -attr =&gt; val ) ;
         end_c3 ;
      end_b3 ;
   end_a ;
    </pre> <p>and emit a document like</p>  <pre>   &lt;a aa1=&quot;foo&quot;&gt;
      &lt;b1&gt;
         &lt;c1 /&gt;
      &lt;/b1&gt;
      &lt;b3&gt;
         &lt;c3 attr =&gt; &quot;val&quot; /&gt;
      &lt;/b3&gt;
   &lt;/a&gt;
    </pre> <p>.</p> </dd>
</dl> <h2>OUTPUT OPTIMIZATION</h2>
<p>XML is a very simple language and does not offer a lot of room for optimization. As the spec says &quot;Terseness in XML markup is of minimal importance.&quot; XML::ValidWriter does optimize the following on output:</p>
<p>&quot;&lt;a...&gt;&lt;/a&gt;&quot; becomes '&lt;a... /&gt;'</p>
<p>Spurious emissions of &quot;]]&gt;&lt;![CDATA[&quot; are supressed.</p>
<p>XML::ValidWriter chooses whether or not to use a &lt;![CDATA[...]]&gt; section or simply escape '&lt;' and '&amp;'. If you are emitting content for an element in multiple calls to &quot;characters&quot;, the first call decides whether or not to use CDATA, so it's to your advantage to emit as much in the first call as possible. You can do</p>

<pre>   characters( @lots_of_segments ) ;
</pre>
<p>if it helps.</p> <h2>METHODS AND FUNCTIONS</h2>
<p>All of the routines in this module can be called as either functions or methods unless otherwise noted.</p>
<p>To call these routines as functions use either the DOCTYPE or :dtd_tags options in the parameters to the use statement:</p>

<pre>   use XML::ValidWriter DOCTYPE =&gt; XML::Doctype-&gt;new( ... ) ;
   use XML::ValidWriter qw( :dtd_tags ) ;
</pre>
<p>This associates an XML::ValidWriter and an XML::Doctype with the package. These are used by the routines when called as functions.</p>
<dl> 
<dt>new</dt> 
<dd> <pre>   $writer = XML::ValidWriter-&gt;new( DTD =&gt; $dtd, OUTPUT =&gt; \*FH ) ;
    </pre> <p>Creates an XML::ValidWriter.</p> <p>The value passed for OUTPUT may be:</p> </dd>
</dl> <dl> 
<dt>a SCALAR ref</dt> 
<dd>if you want to direct output to append to a scalar. This scalar is truncated whenever the XML::ValidWriter object is <b>reset()</b> or <b>DESTROY()</b>ed</dd> 
<dt>a file handle glob ref or a reference to an IO object</dt> 
<dd>XML::ValidWriter does not load IO. This is the only mode compatible with XML::Writer.</dd> 
<dt>a file name</dt> 
<dd>A simple scalar is taken to be a filename to be created or truncated and emitted to. This file will be closed when the XML::ValidWriter object is reset or deatroyed.</dd>
</dl> <p>NOTE: if you leave OUTPUT undefined, then the currently <b>select()</b>ed output is used at each emission (ie calling <b>select()</b> can alter the destination mid-stream). This eases writing command line filter applications, the <b>select()</b> interaction is unintentional, and please don't depend on it. I reserve the right to cache the <b>select()</b>ed filehandle at creation time or at time of first emission at some point in the future.</p> <dl> 
<dt>import</dt> 
<dd>Can't think of why you'd call this method directly, it gets called when you use this module:  <pre>   use XML::ValidWriter qw( :all ) ;
    </pre> <p>In addition to the normal functionality of exporting functions like <b>startTag()</b> and <b>endTag()</b>, XML::ValidWriter's <b>import()</b> can create functions corresponding to all elements in a DTD. This is done using the special &quot;:dtd_tags&quot; export symbol. For example,</p>  <pre>   use XML::Doctype     NAME =&gt; 'FooML', SYSTEM_ID =&gt; 'fooml.dtd' ;
   use XML::ValidWriter qw( :dtd_tags ) ;
    </pre> <p>where fooml.dtd referse to a tag type of 'blurb' causes these functions to be imported:</p>  <pre>   blurb()         # calls defaultWriter-&gt;startTag( 'blurb', @_ ) ;
   blurb_element() # calls defaultWriter-&gt;dataElement( 'blurb', @_ ) ;
   empty_blurb()   # calls defaultWriter-&gt;emptyTag( 'blurb', @_ ) ;
   end_blurb()     # calls defaultWriter-&gt;endTag( 'blurb' ) ;
    </pre> <p>The range of characters for element types is much larger than the range of characters for bareword perl subroutine names, which are limited to [a-zA-Z0-9_]. In this case, XML::ValidWriter will export an oddly named function that you can use a symbolic reference to call (you will need &quot;no strict 'refs' ;&quot; if you are doing a &quot;use strict ;&quot;):</p>  <pre>   &amp;{&quot;space-1999:moonbase&quot;}( ...attributes ... ) ;
    </pre> <p>. XML::ValidWriter will also try to fold the name in to bareword space by converting /\W/ symbols to '_'. If the resulting function name,</p>  <pre>   space_1999_moonbase( ...attributes... ) ;
    </pre> <p>has not been generated and is not the name of an element type, then it will also be exported.</p> <p>If you are using a DTD that might introduce function names that conflict with existing ones, simple export them in to their own namespace:</p>  <pre>   package ML ;
   use XML::Doctype     NAME =&gt; 'foo', SYSTEM_ID =&gt; 'fooml.dtd' ;
   use XML::ValidWriter qw( :dtd_tags ) ;
   package main ;
   use XML::ValidWriter qw( :all ) ;
   ML::foo ;
   ML::c2 ;
   ML::c1 ;
   ML::end_a ;
    </pre> <p>I gave serious thought to converting ':' in element names to '::' in function declarations, which might work well in the functions-in-their-own- namespace case, but not in the default case, since Perl does not (yet) have relative namespaces. Another alternative is to allow a mapping of XML namespaces to Perl namespaces to be done.</p> </dd> 
<dt>characters</dt> 
<dd> <pre>   characters( &quot;escaped text&quot;, &quot;&amp; more&quot; ) ;
   $writer-&gt;characters( &quot;escaped text&quot;, &quot;&amp; more&quot; ) ;
    </pre> <p>Emits character data. Character data will be escaped before output, by either transforming '&lt;' and '&amp;' to &amp;lt; and &amp;amp;, or by enclosing in a '&quot;&lt;![CDATA[...]]&gt;&quot;' bracket, depending on which will be more human-readable, according to the module.</p> </dd> 
<dt>dataElement</dt> 
<dd> <pre>   $writer-&gt;dataElement( $tag ) ;
   $writer-&gt;dataElement( $tag, $content ) ;
   $writer-&gt;dataElement( $tag, $content, attr1 =&gt; $val1, ... ) ;
   dataElement( $tag ) ;
   dataElement( $tag, $content ) ;
   dataElement( $tag, $content, attr1 =&gt; $val1, ... ) ;
    </pre> <p>Does the equivalent to</p>  <pre>   ## Split the optional args in to attributes and elements arrays.
   $writer-&gt;startTag( $tag, @attributes ) ;
   $writer-&gt;characters( $content ) ;
   $writer-&gt;endTag( $tag ) ;
    </pre> <p>This function is exportable as <b>dataElement()</b>, and is also exported for each element 'foo' found in the DTD as <b>foo()</b>.</p> </dd> 
<dt>defaultWriter</dt> 
<dd> <pre>   $writer = defaultWriter ;       ## Not a method!
   $writer = defaultWriter( 'Foo::Bar' ) ;
    </pre> <p>Returns the default XML::ValidWriter for the given package, or the current package if none is specified. This is useful for getting at methods like &quot;reset&quot; that are not also functions.</p> <p>Croaks if no default writer has been defined (see &quot;import&quot;).</p> </dd> 
<dt>doctype</dt> 
<dd> <pre>   # Using the writer's associated DTD:
   doctype ;
   # Ignoring the writer's associated DTD:
   doctype( $type ) ;
   doctype( $type, undef, $system ) ;
   doctype( $type, $public, $system ) ;
   $writer-&gt;doctype ;
   ...etc
    </pre> <p>See &quot;internalDoctype&quot; to emit the entire DTD in the document.</p> <p>This checks to make sure that no doctype or elements have been emitted.</p> <p>A warning is emitted if standalone=&quot;yes&quot; was specified in the &lt;?xml..?&gt; declaration and a system id is specified. This is extremely likely to be an error. If you need to silence the warning, write me (see below).</p> <p>Passing '' or '0' (zero) as a $public_id or as a $system_id also generates a warning, as these are extremely likely to be errors.</p> </dd> 
<dt>emptyTag</dt> 
<dd> <pre>   emptyTag( $tag[, attr1 =&gt; $val1... ] ) ;
   $writer-&gt;emptyTag( $tag[, attr1 =&gt; $val1... ] ) ;
    </pre> <p>Emits an empty tag like '&lt;foo /&gt;'. The extra space is for compatibility with XHTML.</p> </dd> 
<dt>endTag</dt> 
<dd> <pre>   endTag ;
   endTag( 'a' ) ;
   $writer-&gt;endTag ;
   $writer-&gt;endTag( 'a' ) ;
    </pre> <p>Prints one or more end tags. The tag name is optional and defaults to the most recently emitted start tag if not present.</p> <p>This will emit as many close tags as necessary to close the supplied tag name, or will emit an error if the tag name specified is not open in the output document.</p> </dd> 
<dt>end</dt> 
<dd> <pre>   $writer-&gt;end ;      # Not a function!!
    </pre> <p>Emits all necessary end tags to close the document. Available as a method only, since 'end' is a little to generic to be exported as a function name, IMHO. See 'endAllTags' for the plain function equivalent function.</p> </dd> 
<dt>endAllTags</dt> 
<dd> <pre>   endAllTags ;
   $writer-&gt;endAllTags ;
    </pre> <p>A plain function that emits all necessart end tags to close the document. Corresponds to the method &quot;end&quot;, but is exportable as a function/</p> </dd> 
<dt>exportDTDTags</dt> 
<dd> <pre>   $writer-&gt;exportDTDTags() ;
   $writer-&gt;exportDTDTags( $to_pkg ) ;
    </pre> <p>Exports the tags found in the DTD to the caller's namespace.</p> </dd> 
<dt>getDataMode</dt> 
<dd> <pre>   $m = getDataMode ;
   $m = $writer-&gt;getDataMode ;
    </pre> <p>Returns TRUE if the writer is in DATA_MODE.</p> </dd> 
<dt>getDoctype</dt> 
<dd> <pre>   $dtd = getDoctype ;
   $dtd = $writer-&gt;getDoctype ;
    </pre> <p>This is used to get the writer's XML::Doctype object.</p> </dd> 
<dt>getOutput</dt> 
<dd> <pre>   $fh = getOutput ;
   $fh = $writer-&gt;getOutput ;
    </pre> <p>Gets the filehandle an XML::ValidWriter sends output to.</p> </dd> 
<dt>rawCharacters</dt> 
<dd> <pre>   rawCharacters( &quot;&lt;unescaped text&gt;&quot;, &quot;&amp; more text&quot; ) ;
   $writer-&gt;rawCharacters( &quot;&lt;unescaped text&gt;&quot;, &quot;&amp; more text&quot; ) ;
    </pre> <p>This allows you to emit raw text without any escape processing. The text is not examined for tags, so you can invalidate your document and even corrupt it's well-formedness.</p> </dd> 
<dt>reset</dt> 
<dd> <pre>   $writer-&gt;reset ;        # Not a function!
    </pre> <p>Resets a writer to be initialized, but not have emitted anything.</p> <p>This is useful if you need to abort output, but want to reuse the XML::ValidWriter.</p> </dd> 
<dt>setDataMode</dt> 
<dd> <pre>   setDataMode( 1 ) ;
   $writer-&gt;setDataMode( 1 ) ;
    </pre> <p>Enable or disable data mode.</p> </dd> 
<dt>setDoctype</dt> 
<dd> <pre>   setDoctype $doctype ;
   $writer-&gt;setDoctype( $doctype ) ;
    </pre> <p>This is used to set the doctype object.</p> </dd> 
<dt>select_xml</dt> 
<dd> <pre>   select_xml OUTHANDLE ;  # Nnot a method!!
    </pre> <p>Selects a filehandle to send the XML output to when not using the object oriented interface. This is similar to perl's builtin select, but only affects startTag and endTag functions, (not methods).</p> <p>This is only needed if you want to interleave output to the selected output files (usually STDOUT, see &quot;select&quot; in perlfunc and to an XML file on another filehandle.</p> <p>If you want to redirect all output (yours and XML::Writer's) to the same file, just use Perl's built-in <b>select()</b>, since startTag and endTag emit to the currently selected filehandle by default.</p> <p>Like select, this returns the old value.</p> </dd> 
<dt>setOutput</dt> 
<dd> <pre>   setOutput( \*FH ) ;
   $writer-&gt;setOutput( \*FH ) ;
    </pre> <p>Sets the filehandle an XML::ValidWriter sends output to.</p> </dd> 
<dt>startTag</dt> 
<dd> <pre>   startTag( 'a', attr =&gt; val ) ;  # use default XML::ValidWriter for
                                   # current package.
   $writer-&gt;startTag( 'a', attr =&gt; val ) ;
    </pre> <p>Emits a named start tag with optional attributes. If the named tag cannot be a child of the most recently started tag, then any tags that need to be opened between that one and the named tag are opened.</p> <p>If the named tag cannot be enclosed within the most recently opened tag, no matter how deep, then <b>startTag()</b> tries to end as few started tags as necessary to allow the named tag to be emitted within a tag already on the stack.</p> <p>This warns (once) if no &lt;?xml?&gt; declaration has been emitted. It does not check to see if a &lt;!DOCTYPE...&gt; has been emitted. It dies if an attempt is made to emit a second root element.</p> </dd> 
<dt>xmlDecl([[$encoding][, $standalone])</dt> 
<dd> <pre>   xmlDecl ;
   xmlDecl( &quot;UTF-8&quot; ) ;
   xmlDecl( &quot;UTF-8&quot;, &quot;yes&quot; ) ;
   $writer-&gt;xmlDecl( ... ) ;
    </pre> <p>Emits an XML declaration. Must be called before any of the other output routines.</p> <p>If $encoding is not defined, it is not output. This is slightly different than XML::Writer, which outputs 'UTF-8' if you pass in undef, 0, or ''.</p> <p>If $encoding is '' or 0, then it is output as &quot;&quot; or &quot;0&quot; and a warning is generated.</p> <p>If $standalone is defined and is not 'no', 0, or '', it is output as 'yes'. If it is 'no', then it is output as 'no'. If it's 0 or '' it is not output.</p> </dd> 
<dt>AUTOLOAD</dt> 
<dd>This function is called whenever a function or method is not found in XML::ValidWriter. <p>If it was a method being called, and the desired method name is a start or end tag found in the DTD, then a method is cooked up on the fly.</p> <p>These methods are slower than normal methods, but they are cached so that they don't need to be recompiled. The speed penalty is probably not significant since they do I/O and are thus usually orders of magnitude slower than normal Perl methods.</p> </dd> 
<dt>DESTROY</dt> 
<dd>DESTROY is called when an XML::ValidWriter is cleaned up. This is used to automatically close all tags that remain open. This will not work if you have closed the output filehandle that the ValidWriter was using. <p>This method will also warn if anything was emitted bit no root node was emitted. This warning can be silenced by calling</p>  <pre>   $writer-&gt;reset() ;
    </pre> <p>when you abandon output.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Barrie Slaymaker &lt;barries@slaysys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>This module is Copyright 2000, 2005 Barrie Slaymaker. All rights reserved.</p>
<p>This module is licensed under your choice of the Artistic, BSD or General Public License.</p>
