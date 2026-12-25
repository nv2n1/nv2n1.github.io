---
title: "XML::Twig(3)"
name: "xml-twig"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-twig/"
description: "XML::Twig – A perl module for processing huge XML documents in tree mode."
---

<p>XML::Twig – A perl module for processing huge XML documents in tree mode.</p> <h2>SYNOPSIS</h2>
<p>Note that this documentation is intended as a reference to the module.</p><p>Complete docs, including a tutorial, examples, an easier to use HTML version, a quick reference card and a FAQ are available at &lt;http://www.xmltwig.org/xmltwig&gt;.</p><p>Small documents (loaded in memory as a tree):</p><pre><code>  my $twig=XML::Twig-&gt;new();    # create the twig
  $twig-&gt;parsefile( 'doc.xml'); # build it
  my_process( $twig);           # use twig methods to process it
  $twig-&gt;print;                 # output the twig</code></pre><p>Huge documents (processed in combined stream/tree mode):</p><pre><code>  # at most one div will be loaded in memory
  my $twig=XML::Twig-&gt;new(
    twig_handlers =&gt;
      { title   =&gt; sub { $_-&gt;set_tag( 'h2') }, # change title tags to h2
                                               # $_ is the current element
        para    =&gt; sub { $_-&gt;set_tag( 'p')  }, # change para to p
        hidden  =&gt; sub { $_-&gt;delete;       },  # remove hidden elements
        list    =&gt; \&amp;my_list_process,          # process list elements
        div     =&gt; sub { $_[0]-&gt;flush;     },  # output and free memory
      },
    pretty_print =&gt; 'indented',                # output will be nicely formatted
    empty_tags   =&gt; 'html',                    # outputs &lt;empty_tag /&gt;
                         );
  $twig-&gt;parsefile( 'my_big.xml');
  sub my_list_process
    { my( $twig, $list)= @_;
      # ...
    }</code></pre><p>See XML::Twig 101 for other ways to use the module, as a filter for example.</p><h2>DESCRIPTION</h2>
<p>This module provides a way to process XML documents. It is built on top of &quot;XML::Parser&quot;.</p>
<p>The module offers a tree interface to the document, while allowing you to output the parts of it that have been completely processed.</p>
<p>It allows minimal resource (CPU and memory) usage by building the tree only for the parts of the documents that need actual processing, through the use of the &quot;twig_roots &quot; and &quot;twig_print_outside_roots &quot; options. The &quot;finish &quot; and &quot;finish_print &quot; methods also help to increase performance.</p>
<p>XML::Twig tries to make simple things easy, so it tries its best to takes care of a lot of the (usually) annoying (but sometimes necessary) features that come with XML and XML::Parser.</p> <h2>TOOLS</h2>
<p>XML::Twig comes with a few command-line utilities:</p> <h3>xml_pp - xml pretty-printer</h3>
<p>XML pretty-print using XML::Twig.</p> <h3>xml_grep - grep XML files looking for specific elements</h3>
<p>&quot;xml_grep&quot; does a grep on XML files. Instead of using regular expressions it uses XPath expressions (in fact the subset of XPath supported by XML::Twig).</p> <h3>xml_split - cut a big XML file into smaller chunks</h3>
<p>&quot;xml_split&quot; takes a (presumably big) XML file and split it in several smaller files, based on various criteria (level in the tree, size or an XPath expression).</p> <h3>xml_merge - merge back XML files split with xml_split</h3>
<p>&quot;xml_merge&quot; takes several xml files that have been split using &quot;xml_split&quot; and recreates a single file.</p> <h3>xml_spellcheck - spellcheck XML files</h3>
<p>&quot;xml_spellcheck&quot; lets you spell-check the contents of an XML file. It extracts the text (the content of elements and optionally of attributes), call a spell checker on it, then recreates the XML document.</p> <h2>XML::Twig 101</h2>
<p>XML::Twig can be used either on &quot;small&quot; XML documents (that fit in memory), or on huge ones by processing parts of the document and outputting or discarding them once they are processed.</p> <h3>Loading an XML document and processing it</h3>
<pre>  my $t= XML::Twig-&gt;new();
  $t-&gt;parse( '&lt;d&gt;&lt;title&gt;title&lt;/title&gt;&lt;para&gt;p 1&lt;/para&gt;&lt;para&gt;p 2&lt;/para&gt;&lt;/d&gt;');
  my $root= $t-&gt;root;
  $root-&gt;set_tag( 'html');              # change doc to html
  $title= $root-&gt;first_child( 'title'); # get the title
  $title-&gt;set_tag( 'h1');               # turn it into h1
  my @para= $root-&gt;children( 'para');   # get the para children
  foreach my $para (@para)
    { $para-&gt;set_tag( 'p'); }           # turn them into p
  $t-&gt;print;                            # output the document
</pre>
<p>Other useful methods include:</p>
<p>att: &quot;$elt-&gt;att( 'foo')&quot; return the &quot;foo&quot; attribute for an element,</p>
<p>set_att : &quot;$elt-&gt;set_att( foo =&gt; &quot;bar&quot;)&quot; sets the &quot;foo&quot; attribute to the &quot;bar&quot; value,</p>
<p>next_sibling: &quot;$elt-&gt;next_sibling&quot; return the next sibling in the document (in the example &quot;$title-&gt;next_sibling&quot; is the first &quot;para&quot;, you can also (and actually should) use &quot;$elt-&gt;next_sibling( 'para')&quot; to get it.</p>
<p>The document can also be transformed through the use of the cut, copy, paste and move methods: &quot;$title-&gt;cut; $title-&gt;paste( after =&gt; $p);&quot; for example.</p>
<p>And much, much more, see XML::Twig::Elt.</p> <h3>Processing an XML document chunk by chunk</h3>
<p>One of the strengths of XML::Twig is that it lets you work with files that do not fit in memory. Storing an XML document in memory as a tree is quite memory-expensive; the expansion factor being often around 10x.</p>
<p>To do this, you can define handlers that will be called once a specific element has been completely parsed (closed). In these handlers, you can access the element and process it as you see fit, using the navigation and the cut/copy/paste methods, plus lots of convenient ones like &quot;prefix &quot;. Once the element is completely processed, you can then &quot;flush &quot; it, which outputs the element and frees its memory. You can also &quot;purge &quot; it if you don't need to output it (if you are just extracting some data from the document for example). The handler will be called again once the next relevant element has been parsed.</p>

<pre>  my $t= XML::Twig-&gt;new( twig_handlers =&gt;
                          { section =&gt; \&amp;section,
                            para   =&gt; sub { $_-&gt;set_tag( 'p'); }
                          },
                       );
  $t-&gt;parsefile( 'doc.xml');
  # the handler is called once a section is completely parsed, ie when
  # the end tag for section is found, it receives the twig itself and
  # the element (including all its sub-elements) as arguments
  sub section
    { my( $t, $section)= @_;      # arguments for all twig_handlers
      $section-&gt;set_tag( 'div');  # change the tag name
      # let's use the attribute nb as a prefix to the title
      my $title= $section-&gt;first_child( 'title'); # find the title
      my $nb= $title-&gt;att( 'nb'); # get the attribute
      $title-&gt;prefix( &quot;$nb - &quot;);  # easy isn't it?
      $section-&gt;flush;            # outputs the section and frees memory
    }
</pre>
<p>When a handler is called, $_ contains the element matched by the handler.</p>
<p>You can trigger handlers on more elaborate conditions. This handler matches only &quot;title&quot; elements that are in in &quot;section&quot; elements:</p>

<pre>  my $t= XML::Twig-&gt;new( twig_handlers =&gt;
                           { 'section/title' =&gt; sub { $_-&gt;print } }
                       )
                  -&gt;parsefile( 'doc.xml');
</pre>
<p>Here &quot;sub { $_-&gt;print }&quot; simply prints the current element.</p>
<p>Handlers can also test for the presence or content of attributes:</p>

<pre>  my $t= XML::Twig-&gt;new( twig_handlers =&gt;
                      { 'section[@level=&quot;1&quot; or @force]' =&gt; sub { $_-&gt;print } }
                       );
                  -&gt;parsefile( 'doc.xml');
</pre>
<p>You can also use &quot;start_tag_handlers &quot; to process an element as soon as the start tag is found.</p> <h3>Processing just parts of an XML document</h3>
<p>The twig_roots mode builds only the required sub-trees from the document. Anything outside of the twig roots is ignored:</p>

<pre>  my $t= XML::Twig-&gt;new(
       # the twig will include just the root and selected titles
           twig_roots   =&gt; { 'section/title' =&gt; \&amp;print_n_purge,
                             'annex/title'   =&gt; \&amp;print_n_purge
           }
                      );
  $t-&gt;parsefile( 'doc.xml');
  sub print_n_purge
    { my( $t, $elt)= @_;
      print $elt-&gt;text;    # print the text (including sub-element texts)
      $t-&gt;purge;           # frees the memory
    }
</pre>
<p>You can use that mode when you want to process parts of a documents but are not interested in the rest and you don't want to pay the price, either in time or memory, to build the tree for the it.</p> <h3>Building an XML filter</h3>
<p>You can combine the &quot;twig_roots&quot; and the &quot;twig_print_outside_roots&quot; options to build filters, which let you modify selected elements and output the rest of the document as-is.</p>
<p>This would convert prices in $ to prices in Euro in a document:</p>

<pre>  my $t= XML::Twig-&gt;new(
           twig_roots   =&gt; { 'price' =&gt; \&amp;convert, },   # process prices
           twig_print_outside_roots =&gt; 1,               # print the rest
                      );
  $t-&gt;parsefile( 'doc.xml');
  sub convert
    { my( $t, $price)= @_;
      my $currency=  $price-&gt;att( 'currency');          # get the currency
      if( $currency eq 'USD')
        { $usd_price= $price-&gt;text;                     # get the price
          # %rate is just a conversion table
          my $euro_price= $usd_price * $rate{usd2euro};
          $price-&gt;set_text( $euro_price);               # set the new price
          $price-&gt;set_att( currency =&gt; 'EUR');          # don't forget this!
        }
      $price-&gt;print;                                    # output the price
    }
</pre> <h3>XML::Twig and various versions of Perl, XML::Parser and expat:</h3>
<p>XML::Twig is a lot more sensitive to variations in versions of perl, XML::Parser and expat than to the OS, so this should cover some reasonable configurations.</p>
<p>The &quot;recommended configuration&quot; is perl 5.10.0+ (for good Unicode support), XML::Parser 2.31+, and expat 1.95.5+.</p>
<p>See &lt;http://testers.cpan.org/search?request=dist&amp;dist=XML-Twig&gt; for the CPAN testers reports on XML::Twig, which list all tested configurations.</p>
<p>An Atom feed of the CPAN Testers results is available at &lt;http://xmltwig.org/rss/twig_testers.rss&gt;.</p>
<p>Finally:</p>
<dl> 
<dt>XML::Twig does <b>NOT</b> work with expat 1.95.4.</dt> 
 
<dt>XML::Twig only works with XML::Parser 2.27 in perl 5.10.0+.</dt> 
<dd>Note that I can't compile XML::Parser 2.27 anymore, so I can't guarantee that it still works.</dd> 
<dt>XML::Parser 2.28 does not really work.</dt> 

</dl>
<p>When in doubt, upgrade expat, XML::Parser, and Scalar::Util.</p>
<p>Finally, for some optional features, XML::Twig depends on some additional modules. The complete list, which depends somewhat on the version of Perl that you are running, is given by running &quot;t/zz_dump_config.t&quot;.</p> <h2>Simplifying XML processing</h2>
<dl> 
<dt>Whitespaces</dt> 
<dd>Whitespaces that look non-significant are discarded. This behaviour can be controlled using the &quot;keep_spaces &quot;, &quot;keep_spaces_in &quot; and &quot;discard_spaces_in &quot; options.</dd> 
<dt>Encoding</dt> 
<dd>You can specify that you want the output in the same encoding as the input (provided you have valid XML, which means you have to specify the encoding either in the document or when you create the Twig object) using the &quot;keep_encoding &quot; option. <p>You can also use &quot;output_encoding &quot; to convert the internal UTF-8 format to the required encoding.</p> </dd> 
<dt>Comments and Processing Instructions (PI)</dt> 
<dd>Comments and PIs can be hidden from the processing, but still appear in the output (they are carried by the &quot;real&quot; element closer to them). Or, they can be made available to processing as &quot;#COMMENT&quot; and &quot;#PI&quot; elements.</dd> 
<dt>Pretty Printing</dt> 
<dd>XML::Twig can output the document pretty-printed so it is easier to read for us humans.</dd> 
<dt>Surviving an untimely death</dt> 
<dd>XML parsers are supposed to react violently when fed improper XML. XML::Parser just dies. <p>XML::Twig provides the &quot;safe_parse &quot; and the &quot;safe_parsefile &quot; methods which wraps the parse in an &quot;eval&quot; and returns either the parsed twig or 0 in case of failure.</p> </dd> 
<dt>Private attributes</dt> 
<dd>Attributes with a name starting with # (illegal in XML!) will not be output, so you can safely use them to store temporary values during processing. Note that you can store anything in a private attribute, not just text, it's just a regular Perl variable, so a reference to an object or a huge data structure is perfectly fine.</dd>
</dl> <h2>CLASSES</h2>
<p>XML::Twig uses a very limited number of classes. The ones you are most likely to use are &quot;XML::Twig &quot;, which represents a complete XML document, including the document itself (the root of the document itself is &quot;root &quot;), its handlers, its input or output filters... The other main class is &quot;XML::Twig::Elt &quot;, which models an XML element. &quot;Element&quot; here has a very wide definition: it can be a regular element, or text stored in a &quot;#PCDATA&quot; (or &quot;#CDATA&quot;) tag, an entity (tag is &quot;#ENT&quot;), a Processing Instruction (&quot;#PI&quot;), or a comment (&quot;#COMMENT&quot;).</p>
<p>XML::Twig and XML::Twig::Elt are the two commonly used classes.</p>
<p>You might want to look the &quot;elt_class &quot; option if you want to subclass &quot;XML::Twig::Elt&quot;.</p>
<p>Attributes are just attached to their parent element, they are not objects per se. (Please use the provided methods &quot;att &quot; and &quot;set_att &quot; to access them, if you access them as a hash, then your code becomes implementation dependent and might break in the future.)</p>
<p>Other classes that are seldom used are &quot;XML::Twig::Entity_list &quot; and &quot;XML::Twig::Entity &quot;.</p>
<p>If you use &quot;XML::Twig::XPath &quot; instead of &quot;XML::Twig&quot;, elements are then created as &quot;XML::Twig::XPath::Elt &quot;.</p> <h2>METHODS</h2> <h3>XML::Twig</h3>
<p>A twig is a subclass of XML::Parser, so all XML::Parser methods can be called on a twig object, including parse and parsefile. &quot;setHandlers&quot; on the other hand cannot be used, see &quot;BUGS &quot;.</p>
<dl> 
<dt>new</dt> 
<dd>This is a class method, the constructor for XML::Twig. Options are passed as keyword-value pairs. Recognized options are the same as XML::Parser, plus some (in fact a lot!) XML::Twig specifics. <p>New Options:</p> </dd>
</dl> <dl> 
<dt>twig_handlers</dt> 
<dd>This argument consists of a hash &quot;{ expression =&quot; \&amp;handler}&gt; where expression is a an <i>XPath-like expression</i> (+ some others). <p>XPath expressions are limited to using the child and descendant axis (indeed you can't specify an axis), and predicates cannot be nested. You can use the &quot;string&quot;, or string(&lt;tag&gt;) function (except in &quot;twig_roots&quot; triggers).</p> <p>Additionally you can use regexps (/ delimited) to match attribute and string values.</p> <p>Examples:</p>  <pre>  foo
  foo/bar
  foo//bar
  /foo/bar
  /foo//bar
  /foo/bar[@att1 = &quot;val1&quot; and @att2 = &quot;val2&quot;]/baz[@a &gt;= 1]
  foo[string()=~ /^duh!+/]
  /foo[string(bar)=~ /\d+/]/baz[@att != 3]
    </pre> <p>#CDATA can be used to call a handler for a CDATA tag. #COMMENT can be used to call a handler for comments.</p> <p>Some additional (non-XPath) expressions are also provided for convenience:</p> </dd>
</dl> <dl> 
<dt>processing instructions</dt> 
<dd>'?' or '#PI' triggers the handler for any processing instruction, and '?&lt;target&gt;' or '#PI &lt;target&gt;' triggers a handler for processing instruction with the given target( ex: '#PI xml-stylesheet').</dd> 
<dt>level(&lt;level&gt;)</dt> 
<dd>Triggers the handler on any element at that level in the tree (root is level 1).</dd> 
<dt>_all_</dt> 
<dd>Triggers the handler for <b>all</b> elements in the tree.</dd> 
<dt>_default_</dt> 
<dd>Triggers the handler for each element that does NOT have any other handler.</dd>
</dl> <p>Handlers are evaluated and queued against the input document, then executed. Changes made by one handler (such as tag name changes, moving or wrapping the element - even in start-tag handlers) &lt;do not&gt; affect subsequent queued handlers even if the modifications cause their trigger expression to no longer match. There is an exception to this: &quot;private&quot; attributes (whose names start with a '#' and can only be created during processing, as they are not valid XML) are checked against the current twig.</p>
<p>Handlers are triggered in fixed order, sorted by their type (xpath expressions first, then regexps, then level), then by whether they specify a full path (starting at the root element) or not, then by number of steps in the expression, then the number of predicates, then the number of tests in predicates. Handlers where the last step does not specify a step (&quot;foo/bar/*&quot;) are triggered after other XPath handlers. Finally &quot;_all_&quot; handlers are triggered last.</p>
<p><b>Important</b>: Once a handler has been triggered, if it returns 0 then no other handler is called, except the &quot;_all_&quot; handler which is always called.</p>
<p>If a handler returns a true value and other handlers apply, then the next applicable handler will be called. Repeat, rinse, lather..; The exception to that rule is when the &quot;do_not_chain_handlers &quot; option is set, in which case only the first handler will be called.</p>
<p>It is a good idea to explicitly return a short true value (like 1) from handlers; this ensures that other applicable handlers are called even if the last statement for the handler happens to evaluate to false. This can also speed up the code by avoiding the result of the last statement of the code to be copied and passed to the code managing handlers. It can really pay to have 1 instead of a long string returned.</p>
<p>When the closing tag for an element is parsed, the corresponding handler is called with two arguments: the twig and the &quot;Element &quot;. The twig includes the document tree that has been built so far, the element is the complete sub-tree for the element.</p>
<p>Because handlers are called only when the closing tag for the element is found, this means that handlers for inner elements are called before handlers for outer elements.</p>
<p>$_ is also set to the element, so it is easy to write inline handlers like:</p>

<pre>  para =&gt; sub { $_-&gt;set_tag( 'p'); }
</pre>
<p>Text is stored in elements whose tag name is &quot;#PCDATA&quot; (due to mixed content, text and sub-element in an element there is no way to store the text as just an attribute of the enclosing element).</p>
<p><b>Warning</b>: If you have used &quot;purge&quot; or &quot;flush&quot; on the twig, the element might not be complete: some of its children might have been entirely flushed or purged, and the start tag might even have been printed (by &quot;flush&quot;) already, so changing its tag might not give the expected result.</p> <dl> 
<dt>twig_roots</dt> 
<dd>This argument lets you build the tree only for those elements you are interested in.  <pre>  Example: my $t= XML::Twig-&gt;new( twig_roots =&gt; { title =&gt; 1, subtitle =&gt; 1});
           $t-&gt;parsefile( file);
           my $t= XML::Twig-&gt;new( twig_roots =&gt; { 'section/title' =&gt; 1});
           $t-&gt;parsefile( file);
    </pre> <p>returns a twig containing a document including only &quot;title&quot; and &quot;subtitle&quot; elements, as children of the root element.</p> <p>You can use <i>generic_attribute_condition</i>, <i>attribute_condition</i>, <i>full_path</i>, <i>partial_path</i>, <i>tag</i>, <i>tag_regexp</i>, <i>_default_</i> and <i>_all_</i> to trigger the building of the twig. <i>string_condition</i> and <i>regexp_condition</i> cannot be used as the content of the element, and the string, have not yet been parsed when the condition is checked.</p> <p><b>WARNING</b>: Paths are checked for the document. Even if the &quot;twig_roots&quot; option is used, they will be checked against the full document tree, not the virtual tree created by XML::Twig.</p> <p><b>WARNING</b>: twig_roots elements should NOT be nested, that would hopelessly confuse XML::Twig.</p> <p>Note: You can set handlers (twig_handlers) using twig_roots <br/> Example: my $t= XML::Twig-&gt;new( twig_roots =&gt; <br/> { title =&gt; sub { $_[1]-&gt;print;}, <br/> subtitle =&gt; \&amp;process_subtitle <br/> } <br/> ); <br/> $t-&gt;parsefile( file);</p> </dd> 
<dt>twig_print_outside_roots</dt> 
<dd>To be used in conjunction with the &quot;twig_roots&quot; argument. When set to a true value, this prints the document outside of the &quot;twig_roots&quot; elements.  <pre> Example: my $t= XML::Twig-&gt;new( twig_roots =&gt; { title =&gt; \&amp;number_title },
                                twig_print_outside_roots =&gt; 1,
                               );
           $t-&gt;parsefile( file);
           { my $nb;
           sub number_title
             { my( $twig, $title);
               $nb++;
               $title-&gt;prefix( &quot;$nb &quot;);
               $title-&gt;print;
             }
           }
    </pre> <p>This example prints the document outside of the title element, calls &quot;number_title&quot; for each &quot;title&quot; element, prints it, and then resumes printing the document. The twig is built only for the &quot;title&quot; elements.</p> <p>If the value is a reference to a file handle, then the document outside the &quot;twig_roots&quot; elements will be output to this file handle:</p>  <pre>  open( my $out, '&gt;', 'out_file.xml') or die &quot;cannot open out file.xml out_file:$!&quot;;
  my $t= XML::Twig-&gt;new( twig_roots =&gt; { title =&gt; \&amp;number_title },
                         # default output to $out
                         twig_print_outside_roots =&gt; $out,
                       );
         { my $nb;
           sub number_title
             { my( $twig, $title);
               $nb++;
               $title-&gt;prefix( &quot;$nb &quot;);
               $title-&gt;print( $out);    # you have to print to \*OUT here
             }
           }
    </pre> </dd> 
<dt>start_tag_handlers</dt> 
<dd>A hash &quot;&lt;{ expression =&quot; \&amp;handler}&gt;&gt;. Sets element handlers that are called when the element is open (at the end of the XML::Parser &quot;Start&quot; handler). The handlers are called with two parameters: the twig and the element. The element is empty at that point, but its attributes are created. <p>You can use <i>generic_attribute_condition</i>, <i>attribute_condition</i>, <i>full_path</i>, <i>partial_path</i>, <i>tag</i>, <i>tag_regexp</i>, <i>_default_</i> and <i>_all_</i> to trigger the handler.</p> <p><i>string_condition</i> and <i>regexp_condition</i> cannot be used as the content of the element, as the string has not yet been parsed when the condition is checked.</p> <p>The main uses for start tag handlers are to change the tag name (you might have to do it as soon as you find the open tag if you plan to &quot;flush&quot; the twig at some point in the element, and to create temporary attributes that will be used when processing sub-element with regular &quot;twig_handlers&quot;.</p> <p>You should also use it to change tags if you use &quot;flush&quot;. If you change the tag in a regular &quot;twig_handler&quot; then the start tag might already have been flushed.</p> <p><b>Note</b>: &quot;start_tag&quot; handlers can be called outside of &quot;twig_roots&quot; if this argument is used, in this case handlers are called with the following arguments: $t (the twig), $tag (the tag of the element) and %att (a hash of the attributes of the element).</p> <p>If the &quot;twig_print_outside_roots&quot; argument is also used, if the last handler called returns a &quot;true&quot; value, then the start tag will be output as it appeared in the original document; if the handler returns a &quot;false&quot; value, then the start tag will <b>not</b> be printed (so you can print a modified string yourself for example).</p> <p>Note that you can use the ignore method in &quot;start_tag_handlers&quot; (and only there).</p> </dd> 
<dt>end_tag_handlers</dt> 
<dd>A hash &quot;&lt;{ expression =&quot; \&amp;handler}&gt;&gt;. Sets element handlers that are called when the element is closed (at the end of the XML::Parser &quot;End&quot; handler). The handlers are called with two parameters: the twig and the tag of the element. <p><i>twig_handlers</i> are called when an element is completely parsed, so why have this redundant option? There is only one use for &quot;end_tag_handlers&quot;: when using the &quot;twig_roots&quot; option, to trigger a handler for an element <b>outside</b> the roots. It is, for example, very useful to number titles in a document using nested sections:</p>  <pre>  my @no= (0);
  my $no;
  my $t= XML::Twig-&gt;new(
          start_tag_handlers =&gt;
           { section =&gt; sub { $no[$#no]++; $no= join '.', @no; push @no, 0; } },
          twig_roots         =&gt;
           { title   =&gt; sub { $_[1]-&gt;prefix( $no); $_[1]-&gt;print; } },
          end_tag_handlers   =&gt; { section =&gt; sub { pop @no;  } },
          twig_print_outside_roots =&gt; 1
                      );
   $t-&gt;parsefile( $file);
    </pre> <p>Using the &quot;end_tag_handlers&quot; argument without &quot;twig_roots&quot; will result in an error.</p> </dd> 
<dt>do_not_chain_handlers</dt> 
<dd>If this option is set to a true value, then only one handler will be called for each element, even if several satisfy the condition. <p>Note that the &quot;_all_&quot; handler is still called regardless.</p> </dd> 
<dt>ignore_elts</dt> 
<dd>This option lets you ignore elements when building the twig. This is useful in cases where you cannot use &quot;twig_roots&quot; to ignore elements, for example if the element to ignore is a sibling of elements you are interested in. <p>Example:</p>  <pre>  my $twig= XML::Twig-&gt;new( ignore_elts =&gt; { elt =&gt; 'discard' });
  $twig-&gt;parsefile( 'doc.xml');
    </pre> <p>This will build the complete twig for the document, except that all &quot;elt&quot; elements (and their children) will be left out.</p> <p>The keys in the hash are triggers, limited to the same subset as &quot;start_tag_handlers &quot;. The values can be &quot;discard&quot; to discard the element, &quot;print&quot; to output the element as-is, &quot;string&quot; to store the text of the ignored element(s), including markup, in a field of the twig: &quot;$t-&gt;{twig_buffered_string}&quot; or a reference to a scalar, in which case the text of the ignored element(s), including markup, will be stored in the scalar. Any other value will be treated as &quot;discard&quot;.</p> </dd> 
<dt>char_handler</dt> 
<dd>A reference to a subroutine that will be called every time &quot;#PCDATA&quot; is found. <p>The subroutine receives the string as argument, and returns the modified string:</p>  <pre>  # we want all strings in upper case
  sub my_char_handler
    { my( $text)= @_;
      $text= uc( $text);
      return $text;
    }
    </pre> </dd> 
<dt>css_sel</dt> 
<dd>When set to a true value, allows selectors &quot;tag.class&quot; in handlers. <p>The dot is a valid character in element names, eg &quot;div.header&quot; is a completely valid XML name.</p> <p>But since XML::Twig is used quite a bit to process XHTML, and HTML based dialects, it is quite convenient to be able to use &quot;div.header&quot; to trigger on a &quot;div&quot; element with a class &quot;header&quot;, instead of the more cumbersome &quot;div[@class=~/\bheader\b/]&quot;.</p> <p>Note that the &quot;tag.class&quot; syntax is supported in navigation expressions, unless &quot;css_sel&quot; is explicitly set to 0.</p> </dd> 
<dt>elt_class</dt> 
<dd>The name of a class used to store elements. This class should inherit from &quot;XML::Twig::Elt&quot; (and by default it is &quot;XML::Twig::Elt&quot;). This option is used to subclass the element class and extend it with new methods. <p>This option is needed because during the parsing of the XML, elements are created by &quot;XML::Twig&quot; without any control from the user code.</p> </dd> 
<dt>keep_atts_order</dt> 
<dd>Setting this option to a true value causes the attribute hash to be tied to a &quot;Tie::IxHash&quot; object. This means that &quot;Tie::IxHash&quot; needs to be installed for this option to be available. It also means that the hash keeps its order, so you will get the attributes in order. This allows outputting the attributes in the same order as they were in the original document.</dd> 
<dt>keep_encoding</dt> 
<dd>This is a (slightly?) evil option: if the XML document is not UTF-8 encoded and you want to keep it that way, then setting keep_encoding will use the &quot;Expat&quot; original_string method for character, thus keeping the original encoding, as well as the original entities in the strings. <p>See the &quot;t/test6.t&quot; test file to see what results you can expect from the various encoding options.</p> <p><b>WARNING</b>: This option is NOT used when parsing with the non-blocking parser (&quot;parse_start&quot;, &quot;parse_more&quot;, parse_done methods) which you probably should not use with XML::Twig anyway as they are totally untested!</p> </dd> 
<dt>output_encoding</dt> 
<dd>This option generates an output_filter using &quot;Encode&quot;, &quot;Text::Iconv&quot;, or &quot;Unicode::Map8&quot; and &quot;Unicode::Strings&quot;, and sets the encoding in the XML declaration. This is the easiest way to deal with encodings. If you need more sophisticated features, see &quot;output_filter&quot; below.</dd> 
<dt>output_filter</dt> 
<dd>This option is used to convert the character encoding of the output document. It is passed either a string corresponding to a predefined filter or a subroutine reference. The filter will be called every time a document or element is processed by the &quot;print&quot; functions (&quot;print&quot;, &quot;sprint&quot;, &quot;flush&quot;). <p>Pre-defined filters:</p> </dd>
</dl> <dl> 
<dt>latin1</dt> 
<dd>Uses either &quot;Encode&quot;, &quot;Text::Iconv&quot; or &quot;Unicode::Map8&quot; and &quot;Unicode::String&quot; or a regexp (which works only with XML::Parser 2.27), in this order, to convert all characters to ISO-8859-15 (usually latin1 is synonym to ISO-8859-1, but in practice it seems that ISO-8859-15, which includes the euro sign, is more useful and probably what most people want).</dd> 
<dt>html</dt> 
<dd>Does the same conversion as &quot;latin1&quot;, plus encodes entities using &quot;HTML::Entities&quot; (oddly enough you will need to have HTML::Entities installed for it to be available). This should only be used if the tags and attribute names themselves are in US-ASCII, or they will be converted and the output will not be valid XML anymore.</dd> 
<dt>safe</dt> 
<dd>Converts the output to ASCII (US) only plus <i>character entities</i> (&quot;&amp;#nnn;&quot;) this should be used only if the tags and attribute names themselves are in US-ASCII, or they will be converted and the output will not be valid XML anymore.</dd> 
<dt>safe_hex</dt> 
<dd>Same as &quot;safe&quot; except that the character entities are in hex (&quot;&amp;#xnnn;&quot;).</dd> 
<dt>encode_convert ($encoding)</dt> 
<dd>Returns a subref that can be used to convert utf8 strings to $encoding). Uses &quot;Encode&quot;.  <pre>   my $conv = XML::Twig::encode_convert( 'latin1');
   my $t = XML::Twig-&gt;new(output_filter =&gt; $conv);
    </pre> </dd> 
<dt>iconv_convert ($encoding)</dt> 
<dd>This function is used to create a filter subroutine that will be used to convert the characters to the target encoding using &quot;Text::Iconv&quot; (which needs to be installed, see the documentation for the module and for the &quot;iconv&quot; library to find out which encodings are available on your system).  <pre>   my $conv = XML::Twig::iconv_convert( 'latin1');
   my $t = XML::Twig-&gt;new(output_filter =&gt; $conv);
    </pre> </dd> 
<dt>unicode_convert ($encoding)</dt> 
<dd>This function is used to create a filter subroutine that will be used to convert the characters to the target encoding using &quot;Unicode::Strings&quot; and &quot;Unicode::Map8&quot; (which need to be installed, see the documentation for the modules to find out which encodings are available on your system).  <pre>   my $conv = XML::Twig::unicode_convert( 'latin1');
   my $t = XML::Twig-&gt;new(output_filter =&gt; $conv);
    </pre> </dd>
</dl> <p>The &quot;text&quot; and &quot;att&quot; methods do not use the filter, so their result are always in unicode.</p>
<p>Those predeclared filters are based on subroutines that can be used by themselves (as &quot;XML::Twig::foo&quot;).</p>
<dl> 
<dt>html_encode ($string)</dt> 
<dd>Use &quot;HTML::Entities&quot; to encode a utf8 string.</dd> 
<dt>safe_encode ($string)</dt> 
<dd>Use &quot;Encode&quot; to encode non-ascii characters in the string in &quot;&amp;#&lt;nnnn&gt;;&quot; format.</dd> 
<dt>safe_encode_hex ($string)</dt> 
<dd>Use &quot;Encode&quot; to encode non-ascii characters in the string in &quot;&amp;#x&lt;nnnn&gt;;&quot; format.</dd> 
<dt>regexp2latin1 ($string)</dt> 
<dd>Use a regexp to encode a utf8 string into latin 1 (ISO-8859-1).</dd>
</dl> 
<dl> 
<dt>output_text_filter</dt> 
<dd>Same as output_filter, except it doesn't apply to the brackets and quotes around attribute values. This is useful for all filters that could change the tagging, basically anything that does not just change the encoding of the output. &quot;html&quot;, &quot;safe&quot; and &quot;safe_hex&quot; are better used with this option.</dd> 
<dt>input_filter</dt> 
<dd>This option is similar to &quot;output_filter&quot; except the filter is applied to the characters before they are stored in the twig, at parsing time.</dd> 
<dt>remove_cdata</dt> 
<dd>Setting this option to a true value will force the twig to output &quot;#CDATA&quot; sections as regular (escaped) &quot;#PCDATA&quot;.</dd> 
<dt>parse_start_tag</dt> 
<dd>If you use the &quot;keep_encoding&quot; option, then this option can be used to replace the default parsing function. You should provide a coderef (a reference to a subroutine) as the argument. This subroutine takes the original tag (given by XML::Parser::Expat original_string() method) and returns a tag and the attributes in a hash (or in a list attribute_name/attribute value).</dd> 
<dt>no_xxe</dt> 
<dd>Prevents external entities to be parsed. <p>This is a security feature, in case the input XML cannot be trusted. With this option set to a true value defining external entities in the document will cause the parse to fail.</p> <p>This prevents an entity like &quot;&lt;!ENTITY xxe PUBLIC &quot;bar&quot; &quot;/etc/passwd&quot;&gt;&quot; to make the password field available in the document.</p> </dd> 
<dt>expand_external_ents</dt> 
<dd>When this option is used, external entities (that are defined) are expanded when the document is output using &quot;print&quot; functions such as &quot;print &quot;, &quot;sprint &quot;, &quot;flush &quot; and &quot;xml_string &quot;. Note that in the twig the entity will be stored as an element with a '&quot;#ENT&quot;' tag, the entity will not be expanded there, so you might want to process the entities before outputting it. <p>If an external entity is not available, then the parse will fail.</p> <p>A special case is when the value of this option is -1. In that case a missing entity will not cause the parser to die, but its &quot;name&quot;, &quot;sysid&quot; and &quot;pubid&quot; will be stored in the twig as &quot;$twig-&gt;{twig_missing_system_entities}&quot; (a reference to an array of hashes { name =&gt; &lt;name&gt;, sysid =&gt; &lt;sysid&gt;, pubid =&gt; &lt;pubid&gt; }). Yes, this is a bit of a hack, but it's useful in some cases.</p> <p><b>WARNING</b>: setting expand_external_ents to 0 or -1 currently doesn't work as expected; cf. &lt;https://rt.cpan.org/Public/Bug/Display.html?id=118097&gt;. To completelty turn off expanding external entities use &quot;no_xxe&quot;.</p> </dd> 
<dt>load_DTD</dt> 
<dd>If this argument is set to a true value, &quot;parse&quot; or &quot;parsefile&quot; on the twig will load the DTD information. This information can then be accessed through the twig, in a &quot;DTD_handler&quot; for example. This will load even an external DTD. <p>Default and fixed values for attributes will also be filled, based on the DTD.</p> <p>Note that to do this the module will generate a temporary file in the current directory. If this is a problem, let me know and I will add an option to specify an alternate directory.</p> <p>See &quot;DTD Handling&quot; for more information.</p> </dd> 
<dt>DTD_handler</dt> 
<dd>Sets a handler that will be called once the doctype (and the DTD) have been loaded, with two arguments: the twig and the DTD.</dd> 
<dt>no_prolog</dt> 
<dd>Does not output a prolog (XML declaration and DTD).</dd> 
<dt>id</dt> 
<dd>This optional argument gives the name of an attribute that can be used as an ID in the document. Elements whose ID is known can be accessed through the elt_id method. id defaults to 'id'. See &quot;BUGS &quot;.</dd> 
<dt>discard_spaces</dt> 
<dd>If this optional argument is set to a true value, then spaces are discarded when they look non-significant: strings containing only spaces and at least one line feed are discarded. This argument is set to true by default. <p>The exact algorithm to drop spaces is: strings including only spaces (perl \s) and at least one \n right before an open or close tag are dropped.</p> </dd> 
<dt>discard_all_spaces</dt> 
<dd>If this argument is set to a true value, spaces are discarded more aggressively than with &quot;discard_spaces&quot;: strings not including a \n are also dropped. This option is appropriate for data-oriented XML.</dd> 
<dt>keep_spaces</dt> 
<dd>If this optional argument is set to a true value, then all spaces in the document are kept, and stored as &quot;#PCDATA&quot;. <p><b>Warning</b>: Adding this option can result in changes in the twig generated: space that was previously discarded might end up in a new text element. See the difference by calling the following code with 0 and 1 as arguments:</p>  <pre>  perl -MXML::Twig -e'print XML::Twig-&gt;new( keep_spaces =&gt; shift)-&gt;parse( &quot;&lt;d&gt; \n&lt;e/&gt;&lt;/d&gt;&quot;)-&gt;_dump'
    </pre> <p>&quot;keep_spaces&quot; and &quot;discard_spaces&quot; cannot be both set.</p> </dd> 
<dt>discard_spaces_in</dt> 
<dd>This argument sets &quot;keep_spaces&quot; to true, but causes the twig builder to discard spaces in the elements listed. <p>The syntax for using this argument is:</p>  <pre>  XML::Twig-&gt;new( discard_spaces_in =&gt; [ 'elt1', 'elt2']);
    </pre> </dd> 
<dt>keep_spaces_in</dt> 
<dd>This argument sets &quot;discard_spaces&quot; to true, but causes the twig builder to keep spaces in the elements listed. <p>The syntax for using this argument is:</p>  <pre>  XML::Twig-&gt;new( keep_spaces_in =&gt; [ 'elt1', 'elt2']);
    </pre> <p><b>Warning</b>: Adding this option can result in changes in the twig generated: space that was previously discarded might end up in a new text element.</p> </dd> 
<dt>pretty_print</dt> 
<dd>Sets the pretty print method. Values are '&quot;none&quot;' (default), '&quot;nsgmls&quot;', '&quot;nice&quot;', '&quot;indented&quot;', '&quot;indented_c&quot;', '&quot;indented_a&quot;', '&quot;indented_close_tag&quot;', '&quot;cvs&quot;', '&quot;wrapped&quot;', '&quot;record&quot;' and '&quot;record_c&quot;'. <p>pretty_print formats:</p> </dd>
</dl> <dl> 
<dt>none</dt> 
<dd>The document is output as one ling string, with no line breaks except those found within text elements.</dd> 
<dt>nsgmls</dt> 
<dd>Line breaks are inserted in safe places: that is within tags, between a tag and an attribute, between attributes and before the &gt; at the end of a tag. <p>This is quite ugly but better than &quot;none&quot;, and it is very safe, the document will still be valid (conforming to its DTD).</p> <p>This is how the SGML parser &quot;sgmls&quot; splits documents, hence the name.</p> </dd> 
<dt>nice</dt> 
<dd>This option inserts line breaks before any tag that does not contain text (so elements with textual content are not broken as the \n is the significant). <p><b>WARNING</b>: This option leaves the document well-formed but might make it invalid (not conformant to its DTD). If you have elements declared as:</p>  <pre>  &lt;!ELEMENT foo (#PCDATA|bar)&gt;
    </pre> <p>then a &quot;foo&quot; element including a &quot;bar&quot; one will be printed as:</p>  <pre>  &lt;foo&gt;
  &lt;bar&gt;bar is just pcdata&lt;/bar&gt;
  &lt;/foo&gt;
    </pre> <p>This is invalid, as the parser will take the line break after the &quot;foo&quot; tag as a sign that the element contains PCDATA, it will then die when it finds the &quot;bar&quot; tag. This may or may not be important for you, but be aware of it!</p> </dd> 
<dt>indented</dt> 
<dd>Same as &quot;nice&quot; (and with the same warning) but indents elements according to their level.</dd> 
<dt>indented_c</dt> 
<dd>Same as &quot;indented&quot;, but a little more compact: the closing tags are on the same line as the preceding text.</dd> 
<dt>indented_close_tag</dt> 
<dd>Same as &quot;indented&quot;, except that the closing tag is also indented, to line up with the tags within the element.</dd> 
<dt>indented_a</dt> 
<dd>This formats XML files in a line-oriented version control friendly way. The format is described in &lt;http://tinyurl.com/2kwscq&gt; (that's an Oracle document with an insanely long URL). <p>Note that to be totaly conformant to the &quot;spec&quot;, the order of attributes should not be changed, so if they are not already in alphabetical order you will need to use the &quot;keep_atts_order &quot; option.</p> </dd> 
<dt>cvs</dt> 
<dd>Same as &quot;indented_a &quot;.</dd> 
<dt>wrapped</dt> 
<dd>Same as &quot;indented_c&quot;, but lines are wrapped using Text::Wrap::wrap. The default length for lines is the default for $Text::Wrap::columns, and can be changed by changing that variable.</dd> 
<dt>record</dt> 
<dd>This is a record-oriented pretty print that display data in records, one field per line (which looks a LOT like &quot;indented&quot;).</dd> 
<dt>record_c</dt> 
<dd>Stands for record compact, one record per line.</dd>
</dl> 
<dl> 
<dt>empty_tags</dt> 
<dd>Sets the empty tag display style ('&quot;normal&quot;', '&quot;html&quot;' or '&quot;expand&quot;'). <p>&quot;normal&quot; outputs an empty tag '&quot;&lt;tag/&gt;&quot;', &quot;html&quot; adds a space '&quot;&lt;tag /&gt;&quot;' for elements that can be empty in XHTML and &quot;expand&quot; outputs '&quot;&lt;tag&gt;&lt;/tag&gt;&quot;'.</p> </dd> 
<dt>quote</dt> 
<dd>Sets the quote character for attributes ('&quot;single&quot;' or '&quot;double&quot;').</dd> 
<dt>escape_gt</dt> 
<dd>By default XML::Twig does not escape the &gt; character in its output, as it is not mandated by the XML spec. With this option on, &gt; is replaced by &quot;&amp;gt;&quot;.</dd> 
<dt>comments</dt> 
<dd>Sets the way comments are processed: '&quot;drop&quot;' (default), '&quot;keep&quot;' or '&quot;process&quot;'. <p>Comment processing options:</p> </dd>
</dl> <dl> 
<dt>drop</dt> 
<dd>Drops the comments; they are not read, nor printed to the output.</dd> 
<dt>keep</dt> 
<dd>Comments are loaded and will appear on the output; they are not accessible within the twig and will not interfere with processing though. <p><b>Note</b>: Comments in the middle of a text element such as:</p>  <pre>  &lt;p&gt;text &lt;!-- comment --&gt; more text --&gt;&lt;/p&gt;
    </pre> <p>are kept at their original position in the text. Using &quot;print&quot; methods like &quot;print&quot; or &quot;sprint&quot; will return the comments in the text. Using &quot;text&quot; or &quot;field&quot; on the other hand will not.</p> <p>Any use of &quot;set_pcdata&quot; on the &quot;#PCDATA&quot; element (directly or through other methods like &quot;set_content&quot;) will delete the comment(s).</p> </dd> 
<dt>process</dt> 
<dd>Comments are loaded in the twig and are treated as regular elements with a &quot;tag&quot; value of &quot;#COMMENT&quot;. This can interfere with processing if you expect &quot;$elt-&gt;{first_child}&quot; to be an element but find a comment there. Schema validation will not protect you from this as comments can happen anywhere. You can use &quot;$elt-&gt;first_child( 'tag')&quot; (which is a good habit anyway) to get what you want. <p>Consider using &quot;process&quot; if you are outputting SAX events from XML::Twig.</p> </dd>
</dl> 
<dl> 
<dt>pi</dt> 
<dd>Sets the way processing instructions are processed: '&quot;drop&quot;', '&quot;keep&quot;' (default), or '&quot;process&quot;'. <p>Note that you can also set PI handlers in the &quot;twig_handlers&quot; option:</p>  <pre>  '?'       =&gt; \&amp;handler
  '?target' =&gt; \&amp;handler2
    </pre> <p>The handlers will be called with two parameters, the twig and the PI element if &quot;pi&quot; is set to &quot;process&quot;, and with three, the twig, the target and the data if &quot;pi&quot; is set to &quot;keep&quot;. Of course they will not be called if &quot;pi&quot; is set to &quot;drop&quot;.</p> <p>If &quot;pi&quot; is set to &quot;keep&quot;, the handler should return a string that will be used as-is as the PI text (it should look like &quot;&quot; &lt;?target data?&quot; &gt;&quot; or '' if you want to remove the PI),</p> <p>Only one handler will be called, &quot;?target&quot; or &quot;?&quot; if no specific handler for that target is available.</p> </dd> 
<dt>map_xmlns</dt> 
<dd>This option is passed a hashref that maps uris to prefixes. The prefixes in the document will be replaced by the ones in the map. The mapped prefixes can (actually have to) be used to trigger handlers, or navigate or query the document. <p>Example:</p>  <pre>  my $t= XML::Twig-&gt;new( map_xmlns =&gt; {'http://www.w3.org/2000/svg' =&gt; &quot;svg&quot;},
                         twig_handlers =&gt;
                           { 'svg:circle' =&gt; sub { $_-&gt;set_att( r =&gt; 20) } },
                         pretty_print =&gt; 'indented',
                       )
                  -&gt;parse( '&lt;doc xmlns:gr=&quot;http://www.w3.org/2000/svg&quot;&gt;
                              &lt;gr:circle cx=&quot;10&quot; cy=&quot;90&quot; r=&quot;10&quot;/&gt;
                           &lt;/doc&gt;'
                         )
                  -&gt;print;
    </pre> <p>This will output:</p>  <pre>  &lt;doc xmlns:svg=&quot;http://www.w3.org/2000/svg&quot;&gt;
     &lt;svg:circle cx=&quot;10&quot; cy=&quot;90&quot; r=&quot;20&quot;/&gt;
  &lt;/doc&gt;
    </pre> </dd> 
<dt>keep_original_prefix</dt> 
<dd>When used with &quot;map_xmlns &quot;, this option makes &quot;XML::Twig&quot; use the original namespace prefixes when outputting a document. The mapped prefix are still be used for triggering handlers and in navigation and query methods.  <pre>  my $t= XML::Twig-&gt;new( map_xmlns =&gt; {'http://www.w3.org/2000/svg' =&gt; &quot;svg&quot;},
                         twig_handlers =&gt;
                           { 'svg:circle' =&gt; sub { $_-&gt;set_att( r =&gt; 20) } },
                         keep_original_prefix =&gt; 1,
                         pretty_print =&gt; 'indented',
                       )
                  -&gt;parse( '&lt;doc xmlns:gr=&quot;http://www.w3.org/2000/svg&quot;&gt;
                              &lt;gr:circle cx=&quot;10&quot; cy=&quot;90&quot; r=&quot;10&quot;/&gt;
                           &lt;/doc&gt;'
                         )
                  -&gt;print;
    </pre> <p>This outputs:</p>  <pre>  &lt;doc xmlns:gr=&quot;http://www.w3.org/2000/svg&quot;&gt;
     &lt;gr:circle cx=&quot;10&quot; cy=&quot;90&quot; r=&quot;20&quot;/&gt;
  &lt;/doc&gt;
    </pre> </dd> 
<dt>original_uri ($prefix)</dt> 
<dd>Called within a handler, this returns the uri bound to the namespace prefix in the original document.</dd> 
<dt>index ($arrayref or $hashref)</dt> 
<dd>This option creates lists of specific elements during the parsing of the XML. It takes a reference to either a list of triggering expressions or to a hash name =&gt; expression, and for each one generates the list of elements that match the expression. The list can be accessed through the &quot;index &quot; method. <p>Example:</p>  <pre>  # using an array ref
  my $t= XML::Twig-&gt;new( index =&gt; [ 'div', 'table' ])
                  -&gt;parsefile( &quot;foo.xml&quot;);
  my $divs= $t-&gt;index( 'div');
  my $first_div= $divs-&gt;[0];
  my $last_table= $t-&gt;index( table =&gt; -1);
  # using a hashref to name the indexes
  my $t= XML::Twig-&gt;new( index =&gt; { email =&gt; 'a[@href=~/^ \s*mailto:/]'})
                  -&gt;parsefile( &quot;foo.xml&quot;);
  my $last_emails= $t-&gt;index( email =&gt; -1);
    </pre> <p>Note that the index is not maintained after the parsing. If elements are deleted, renamed, or otherwise hurt during processing, the index is NOT updated. (Changing the id element, on the other hand, will update the index).</p> </dd> 
<dt>att_accessors &lt;list of attribute names&gt;</dt> 
<dd>Creates methods that give direct access to attribute:  <pre>  my $t= XML::Twig-&gt;new( att_accessors =&gt; [ 'href', 'src'])
                  -&gt;parsefile( $file);
  my $first_href= $t-&gt;first_elt( 'img')-&gt;src; # same as -&gt;att( 'src')
  $t-&gt;first_elt( 'img')-&gt;src( 'new_logo.png') # changes the attribute value
    </pre> </dd> 
<dt>elt_accessors</dt> 
<dd>Creates methods that give direct access to the first child element (in scalar context) or the list of elements (in list context): <p>The list of accessors to create can be given in two different ways: in an array, or in a hash alias =&gt; expression.</p>  <pre>  my $t=  XML::Twig-&gt;new( elt_accessors =&gt; [ 'head'])
                  -&gt;parsefile( $file);
  my $title_text= $t-&gt;root-&gt;head-&gt;field( 'title');
  # same as $title_text= $t-&gt;root-&gt;first_child( 'head')-&gt;field( 'title');
  my $t=  XML::Twig-&gt;new( elt_accessors =&gt; { warnings =&gt; 'p[@class=&quot;warning&quot;]', d2 =&gt; 'div[2]'}, )
                  -&gt;parsefile( $file);
  my $body= $t-&gt;first_elt( 'body');
  my @warnings= $body-&gt;warnings; # same as $body-&gt;children( 'p[@class=&quot;warning&quot;]');
  my $s2= $body-&gt;d2;             # same as $body-&gt;first_child( 'div[2]')
    </pre> </dd> 
<dt>field_accessors</dt> 
<dd>Creates methods that give direct access to the first child element text:  <pre>  my $t=  XML::Twig-&gt;new( field_accessors =&gt; [ 'h1'])
                  -&gt;parsefile( $file);
  my $div_title_text= $t-&gt;first_elt( 'div')-&gt;title;
  # same as $title_text= $t-&gt;first_elt( 'div')-&gt;field( 'title');
    </pre> </dd> 
<dt>use_tidy</dt> 
<dd>Set this option to use HTML::Tidy instead of HTML::TreeBuilder to convert HTML to XML. For HTML, especially real (real &quot;crap&quot;) HTML found in the wild, one module or the other does a better job at the conversion. Also, HTML::Tidy can be a bit difficult to install, so XML::Twig offers both option. TIMTOWTDI.</dd> 
<dt>output_html_doctype</dt> 
<dd>When using HTML::TreeBuilder to convert HTML, this option causes the DOCTYPE declaration to be output, which may be important for some legacy browsers. Without that option the DOCTYPE definition is NOT output. Also if the definition is completely wrong (ie not easily parsable), it is not output either.</dd>
</dl> <p><b>Note</b>: I _HATE_ the Java-like name of arguments used by most XML modules. So in pure TIMTOWTDI fashion all arguments can be written either as &quot;UglyJavaLikeName&quot; or as &quot;readable_perl_name&quot;: &quot;twig_print_outside_roots&quot; or &quot;TwigPrintOutsideRoots&quot; (or even &quot;twigPrintOutsideRoots&quot; {shudder}). XML::Twig normalizes them before processing them.</p> <dl> 
<dt>parse ( $source)</dt> 
<dd>The $source parameter should either be a string containing the whole XML document, or it should be an open &quot;IO::Handle&quot; (aka a filehandle). <p>A &quot;die&quot; call is thrown if a parse error occurs. Otherwise, it returns the twig built by the parse. Use &quot;safe_parse&quot; if you want the parsing to return even when an error occurs.</p> <p>If this method is called as a class method (&quot;XML::Twig-&gt;parse( $some_xml_or_html)&quot;) then an XML::Twig object is created, using the parameters except the last one (eg &quot;XML::Twig-&gt;parse( pretty_print =&gt; 'indented', $some_xml_or_html)&quot;) and &quot;xparse &quot; is called on it.</p> <p>Note that when parsing a filehandle, the handle should NOT be open with an encoding (ie open with &quot;open( my $in, '&lt;', $filename)&quot;. The file will be parsed by &quot;expat&quot;, so specifying the encoding actually causes problems for the parser (as in: it can crash it, see https://rt.cpan.org/Ticket/Display.html?id=78877). For parsing a file it is actually recommended to use &quot;parsefile&quot; on the file name, instead of &lt;parse&gt; on the open file.</p> </dd> 
<dt>parsestring</dt> 
<dd>Same as &quot;parse&quot; (for backwards compatibility).</dd> 
<dt>parsefile (FILE [, OPT =&gt; OPT_VALUE [...]])</dt> 
<dd>Opens &quot;FILE&quot; for reading, then calls &quot;parse&quot; with the open handle. The file is closed no matter how &quot;parse&quot; returns. <p>A &quot;die&quot; call is thrown if a parse error occurs. Otherwise it returns the twig built by the parse. Use &quot;safe_parsefile&quot; if you want the parsing to return even when an error occurs.</p> </dd> 
<dt>parsefile_inplace ( $file, $optional_extension)</dt> 
<dd>Parses and updates a file &quot;in place&quot;. It does this by creating a temporary file, selecting it as the default for <b>print()</b> statements (and methods), then parsing the input file. If the parsing is successful, then the temporary file is moved to replace the input file. <p>If an extension is given, then the original file is backed-up (the rules for the extension are the same as the rule for the -i option in perl).</p> </dd> 
<dt>parsefile_html_inplace ( $file, $optional_extension)</dt> 
<dd>Same as parsefile_inplace, except that it parses HTML instead of XML.</dd> 
<dt>parseurl ($url $optional_user_agent)</dt> 
<dd>Gets the data from $url and parses it. The data is piped to the parser in chunks the size of the XML::Parser::Expat buffer, so memory consumption and hopefully speed are optimal. <p>For most (read &quot;small&quot;) XML it is probably as efficient (and easier to debug) to just &quot;get&quot; the XML file and then parse it as a string:</p>  <pre>  use XML::Twig;
  use LWP::Simple;
  my $twig= XML::Twig-&gt;new();
  $twig-&gt;parse( LWP::Simple::get( $URL ));
    </pre> <p>or:</p>  <pre>  use XML::Twig;
  my $twig= XML::Twig-&gt;nparse( $URL);
    </pre> <p>If the $optional_user_agent argument is given, then it is used, otherwise a new one is created.</p> </dd> 
<dt>safe_parse ( SOURCE [, OPT =&gt; OPT_VALUE [...]])</dt> 
<dd>This method is similar to &quot;parse&quot; except that it wraps the parsing in an &quot;eval&quot; block. It returns the twig on success and 0 on failure (the twig object also contains the parsed twig). $@ contains the error message on failure. <p>Note that the parsing still stops as soon as an error is detected, there is no way to keep going after an error.</p> </dd> 
<dt>safe_parsefile (FILE [, OPT =&gt; OPT_VALUE [...]])</dt> 
<dd>This method is similar to &quot;parsefile&quot; except that it wraps the parsing in an &quot;eval&quot; block. It returns the twig on success and 0 on failure (the twig object also contains the parsed twig) . $@ contains the error message on failure. <p>Note that the parsing still stops as soon as an error is detected; there is no way to keep going after an error.</p> </dd> 
<dt>safe_parseurl ($url $optional_user_agent)</dt> 
<dd>Same as &quot;parseurl&quot; except that it wraps the parsing in an &quot;eval&quot; block. It returns the twig on success and 0 on failure (the twig object also contains the parsed twig) . $@ contains the error message on failure.</dd> 
<dt>parse_html ($string_or_fh)</dt> 
<dd>Parse an HTML string or file handle (by converting it to XML using HTML::TreeBuilder, which needs to be available). <p>This works nicely, but some information gets lost in the process: newlines are removed, and (at least on the version I use) comments get an extra CDATA section inside ( &lt;!-- foo --&gt; becomes &lt;!-- &lt;![CDATA[ foo ]]&gt; --&gt;.</p> </dd> 
<dt>parsefile_html ($file)</dt> 
<dd>Parse an HTML file (by converting it to XML using HTML::TreeBuilder, which needs to be available, or HTML::Tidy if the &quot;use_tidy&quot; option was used). The file is loaded completely in memory and converted to XML before being parsed. <p>This method should be used with caution though, as it doesn't know about the file encoding. It is usually better to use &quot;parse_html &quot;, which gives you a chance to open the file with the proper encoding layer.</p> </dd> 
<dt>parseurl_html ($url $optional_user_agent)</dt> 
<dd>Parses an URL as HTML the same way &quot;parse_html &quot; does.</dd> 
<dt>safe_parseurl_html ($url $optional_user_agent)</dt> 
<dd>Same as &quot;parseurl_html &quot;&gt; except that it wraps the parsing in an &quot;eval&quot; block. It returns the twig on success and 0 on failure (the twig object also contains the parsed twig). $@ contains the error message on failure.</dd> 
<dt>safe_parsefile_html ($file $optional_user_agent)</dt> 
<dd>Same as &quot;parsefile_html &quot;&gt; except that it wraps the parsing in an &quot;eval&quot; block. It returns the twig on success and 0 on failure (the twig object also contains the parsed twig). $@ contains the error message on failure.</dd> 
<dt>safe_parse_html ($string_or_fh)</dt> 
<dd>Same as &quot;parse_html &quot; except that it wraps the parsing in an &quot;eval&quot; block. It returns the twig on success and 0 on failure (the twig object also contains the parsed twig). $@ contains the error message on failure.</dd> 
<dt>xparse ($thing_to_parse)</dt> 
<dd>Parses the $thing_to_parse, whether it is a filehandle, a string, an HTML file, an HTML URL, a URL, or a file. <p>Note that this is mostly a convenience method for one-off scripts. For example, files that end in '.htm' or '.html' are parsed first as XML, and if this fails as HTML. This is certainly not the most efficient way to do this in general.</p> </dd> 
<dt>nparse ($optional_twig_options, $thing_to_parse)</dt> 
<dd>Creates a twig with the $optional_options, and parses the $thing_to_parse, whether it is a filehandle, a string, an HTML file, an HTML URL, a URL, or a file. <p>Examples:</p>  <pre>   XML::Twig-&gt;nparse( &quot;file.xml&quot;);
   XML::Twig-&gt;nparse( error_context =&gt; 1, &quot;file://file.xml&quot;);
    </pre> </dd> 
<dt>nparse_pp ($optional_twig_options, $thing_to_parse)</dt> 
<dd>Same as &quot;nparse &quot; but also sets the &quot;pretty_print&quot; option to &quot;indented&quot;.</dd> 
<dt>nparse_e ($optional_twig_options, $thing_to_parse)</dt> 
<dd>Same as &quot;nparse &quot; but also sets the &quot;error_context&quot; option to 1.</dd> 
<dt>nparse_ppe ($optional_twig_options, $thing_to_parse)</dt> 
<dd>Same as &quot;nparse &quot; but also sets the &quot;pretty_print&quot; option to &quot;indented&quot; and the &quot;error_context&quot; option to 1.</dd> 
<dt>parser</dt> 
<dd>This method returns the &quot;expat&quot; object (actually the XML::Parser::Expat object) used during parsing. It is useful for example to call XML::Parser::Expat methods on it. To get the line of a tag for example, use &quot;$t-&gt;parser-&gt;current_line&quot;.</dd> 
<dt>setTwigHandlers ($handlers)</dt> 
<dd>Sets the twig_handlers. $handlers is a reference to a hash similar to the one in the &quot;twig_handlers&quot; option of &quot;new&quot;. All previous handlers are unset. This method returns the reference to the previous handlers.</dd> 
<dt>setTwigHandler ($exp $handler)</dt> 
<dd>Sets a single twig_handler for elements matching $exp. $handler is a reference to a subroutine. If the handler was previously set, then the reference to the previous handler is returned.</dd> 
<dt>setStartTagHandlers ($handlers)</dt> 
<dd>Sets the start_tag handlers. $handlers is a reference to a hash similar to the one in the &quot;start_tag_handlers&quot; option of new. All previous handlers are unset. This method returns the reference to the previous handlers.</dd> 
<dt>setStartTagHandler ($exp $handler)</dt> 
<dd>Sets a single start_tag handlers for elements matching $exp. $handler is a reference to a subroutine. If the handler was previously set, then the reference to the previous handler is returned.</dd> 
<dt>setEndTagHandlers ($handlers)</dt> 
<dd>Sets the end_tag handlers. $handlers is a reference to a hash similar to the one in the &quot;end_tag_handlers&quot; option of new. All previous handlers are unset. This method returns the reference to the previous handlers.</dd> 
<dt>setEndTagHandler ($exp $handler)</dt> 
<dd>Sets a single end_tag handlers for elements matching $exp. $handler is a reference to a subroutine. If the handler was previously set, then this reference to the previous handler is returned.</dd> 
<dt>setTwigRoots ($handlers)</dt> 
<dd>Same as using the &quot;twig_roots &quot; option when creating the twig.</dd> 
<dt>setCharHandler ($exp $handler)</dt> 
<dd>Sets a &quot;char_handler&quot;.</dd> 
<dt>setIgnoreEltsHandler ($exp)</dt> 
<dd>Sets a &quot;ignore_elt&quot; handler (elements that match $exp will be ignored.</dd> 
<dt>setIgnoreEltsHandlers ($exp)</dt> 
<dd>Sets all &quot;ignore_elt&quot; handlers (previous handlers are replaced).</dd> 
<dt>dtd</dt> 
<dd>Returns the dtd (an XML::Twig::DTD object) of a twig.</dd> 
<dt>xmldecl</dt> 
<dd>Returns the XML declaration for the document, or a default one if it doesn't have one.</dd> 
<dt>doctype</dt> 
<dd>Returns the doctype for the document.</dd> 
<dt>doctype_name</dt> 
<dd>Returns the doctype of the document from the doctype declaration.</dd> 
<dt>system_id</dt> 
<dd>Returns the system value of the DTD of the document from the doctype declaration.</dd> 
<dt>public_id</dt> 
<dd>Returns the public doctype of the document from the doctype declaration.</dd> 
<dt>internal_subset</dt> 
<dd>Returns the internal subset of the DTD.</dd> 
<dt>dtd_text</dt> 
<dd>Returns the DTD text.</dd> 
<dt>dtd_print</dt> 
<dd>Prints the DTD.</dd> 
<dt>model ($tag)</dt> 
<dd>Returns the model (in the DTD) for the element $tag.</dd> 
<dt>root</dt> 
<dd>Returns the root element of a twig.</dd> 
<dt>set_root ($elt)</dt> 
<dd>Sets the root element of a twig.</dd> 
<dt>first_elt ($optional_condition)</dt> 
<dd>Returns the first element matching $optional_condition of a twig, if no condition is given then the root is returned.</dd> 
<dt>last_elt ($optional_condition)</dt> 
<dd>Returns the last element matching $optional_condition of a twig, if no condition is given then the last element of the twig is returned.</dd> 
<dt>elt_id ($id)</dt> 
<dd>Returns the element whose &quot;id&quot; attribute is $id.</dd> 
<dt>getEltById</dt> 
<dd>Same as &quot;elt_id &quot;.</dd> 
<dt>index ($index_name, $optional_index)</dt> 
<dd>If the $optional_index argument is present, returns the corresponding element in the index (created using the &quot;index&quot; option for &quot;XML::Twig-&quot;new&gt;). <p>If the argument is not present, returns an arrayref to the index.</p> </dd> 
<dt>normalize</dt> 
<dd>Merge together all consecutive &quot;#PCDATA&quot; elements in the document. For example, if you have turned some elements into &quot;#PCDATA&quot; using &quot;erase &quot;, this will give you a &quot;clean&quot; element in which there all text fragments are as long as possible).</dd> 
<dt>encoding</dt> 
<dd>Returns the encoding of the XML document, as defined by the &quot;encoding&quot; attribute in the XML declaration (ie it is &quot;undef&quot; if the attribute is not defined).</dd> 
<dt>set_encoding</dt> 
<dd>Sets the value of the &quot;encoding&quot; attribute in the XML declaration. Note that if the document did not have a declaration it is generated (with an XML version of 1.0).</dd> 
<dt>xml_version</dt> 
<dd>Returns the XML version, as defined by the &quot;version&quot; attribute in the XML declaration (ie it is &quot;undef&quot; if the attribute is not defined).</dd> 
<dt>set_xml_version</dt> 
<dd>Sets the value of the &quot;version&quot; attribute in the XML declaration. If the declaration did not exist it is created.</dd> 
<dt>standalone</dt> 
<dd>Returns the value of the &quot;standalone&quot; declaration for the document.</dd> 
<dt>set_standalone</dt> 
<dd>Sets the value of the &quot;standalone&quot; attribute in the XML declaration. Note that if the document did not have a declaration it is generated (with an XML version of 1.0).</dd> 
<dt>set_output_encoding</dt> 
<dd>Sets the &quot;encoding&quot; &quot;attribute&quot; in the XML declaration.</dd> 
<dt>set_doctype ($name, $system, $public, $internal)</dt> 
<dd>Sets the doctype of the element. If an argument is &quot;undef&quot; (or not present) then its former value is retained, if a false ('' or 0) value is passed then the former value is deleted.</dd> 
<dt>entity_list</dt> 
<dd>Returns the entity list of a twig.</dd> 
<dt>entity_names</dt> 
<dd>Returns the list of all defined entities.</dd> 
<dt>entity ($entity_name)</dt> 
<dd>Returns the entity.</dd> 
<dt>notation_list</dt> 
<dd>Returns the notation list of a twig.</dd> 
<dt>notation_names</dt> 
<dd>Returns the list of all defined notations.</dd> 
<dt>notation ($notation_name)</dt> 
<dd>Returns the notation.</dd> 
<dt>change_gi ($old_gi, $new_gi)</dt> 
<dd>Performs a (very fast) global change. All elements $old_gi are now $new_gi. This is a bit dangerous though and should be avoided if possible, as the new tag might be ignored in subsequent processing. <p>See &quot;BUGS &quot;.</p> </dd> 
<dt>flush ($optional_filehandle, %options)</dt> 
<dd>Flushes a twig up to (and including) the current element, then deletes all unnecessary elements from the tree that are in memory. &quot;flush&quot; keeps track of which elements need to be open/closed, so if you flush from handlers you don't have to worry about anything. Just keep flushing the twig every time you're done with a sub-tree and it will come out well-formed. After parsing completes, don't forget to &quot;flush&quot; one more time to print the end of the document. The doctype and entity declarations are also printed. <p>&quot;flush&quot; take an optional filehandle as an argument.</p> <p>If you use &quot;flush&quot; at any point during parsing, the document will be flushed one last time at the end of the parsing, to the proper filehandle.</p> <p>Options: use the &quot;update_DTD&quot; option if you have updated the (internal) DTD and/or the entity list and you want the updated DTD to be output.</p> <p>The &quot;pretty_print&quot; option sets the pretty printing of the document.</p>  <pre>   Example: $t-&gt;flush( Update_DTD =&gt; 1);
            $t-&gt;flush( $filehandle, pretty_print =&gt; 'indented');
            $t-&gt;flush( \*FILE);
    </pre> </dd> 
<dt>flush_up_to ($elt, $optional_filehandle, %options)</dt> 
<dd>Flushes up to the $elt element. This allows you to keep part of the tree in memory when you &quot;flush&quot;. <p>Options: see &quot;flush&quot;.</p> </dd> 
<dt>purge</dt> 
<dd>Does the same as a &quot;flush&quot; except it does not print the twig. It just deletes all elements that have been completely parsed so far.</dd> 
<dt>purge_up_to ($elt)</dt> 
<dd>Purges up to the $elt element. This allows you to keep part of the tree in memory when you &quot;purge&quot;.</dd> 
<dt>print ($optional_filehandle, %options)</dt> 
<dd>Prints the whole document associated with the twig. To be used only AFTER the parse. <p>Options: see &quot;flush&quot;.</p> </dd> 
<dt>print_to_file ($filename, %options)</dt> 
<dd>Prints the whole document associated with the twig to file $filename. To be used only AFTER the parse. <p>Options: see &quot;flush&quot;.</p> </dd> 
<dt>safe_print_to_file ($filename, %options)</dt> 
<dd>Prints the whole document associated with the twig to file $filename. This variant, which probably only works on *nix, prints to a temporary file then moves the temporary file to overwrite the original file. <p>This is a bit safer when two processes can potentially write the same file: only the last one will succeed, but the file won't be corrupted. I often use this for cron jobs, so testing the code doesn't interfere with the cron job running at the same time.</p> <p>Options: see &quot;flush&quot;.</p> </dd> 
<dt>sprint</dt> 
<dd>Returns the text of the whole document associated with the twig. To be used only AFTER the parse. <p>Options: see &quot;flush&quot;.</p> </dd> 
<dt>trim</dt> 
<dd>Trims the document: gets rid of initial and trailing spaces, and replaces multiple spaces by a single one.</dd> 
<dt>toSAX1 ($handler)</dt> 
<dd>Sends SAX events for the twig to the SAX1 handler $handler.</dd> 
<dt>toSAX2 ($handler)</dt> 
<dd>Sends SAX events for the twig to the SAX2 handler $handler.</dd> 
<dt>flush_toSAX1 ($handler)</dt> 
<dd>Same as &quot;flush&quot;, except that SAX events are sent to the SAX1 handler $handler instead of the twig being printed.</dd> 
<dt>flush_toSAX2 ($handler)</dt> 
<dd>Same as &quot;flush&quot;, except that SAX events are sent to the SAX2 handler $handler instead of the twig being printed.</dd> 
<dt>ignore</dt> 
<dd>This method should be called during parsing, usually in &quot;start_tag_handlers&quot;. It causes the element to be skipped during the parsing: the twig is not built for this element; it will not be accessible during parsing or after it. The element does not take up any memory and parsing will be faster. <p>Note that this method can also be called on an element. If the element is a parent of the current element then this element will be ignored (the twig will not be built anymore for it and what has already been built will be deleted).</p> </dd> 
<dt>set_pretty_print ($style)</dt> 
<dd>Set the pretty print method, amongst '&quot;none&quot;' (default), '&quot;nsgmls&quot;', '&quot;nice&quot;', '&quot;indented&quot;', &quot;indented_c&quot;, '&quot;wrapped&quot;', '&quot;record&quot;' and '&quot;record_c&quot;'. <p><b>WARNING:</b> The pretty print style is a <b>GLOBAL</b> variable, so once set it applies to <b>ALL</b> &quot;print&quot;'s (and &quot;sprint&quot;'s). Same goes if you use XML::Twig with &quot;mod_perl&quot;. This should not be a problem as the XML that's generated is valid anyway, and XML processors (as well as HTML processors, including browsers) should not care. Let me know if this is a big problem, but at the moment the performance/cleanliness trade-off clearly favors the global approach.</p> </dd> 
<dt>set_empty_tag_style ($style)</dt> 
<dd>Sets the empty tag display style ('&quot;normal&quot;', '&quot;html&quot;' or '&quot;expand&quot;'). As with &quot;set_pretty_print &quot;, this sets a global flag. <p>&quot;normal&quot; outputs an empty tag '&quot;&lt;tag/&gt;&quot;', &quot;html&quot; adds a space '&quot;&lt;tag /&gt;&quot;' for elements that can be empty in XHTML, and &quot;expand&quot; outputs '&quot;&lt;tag&gt;&lt;/tag&gt;&quot;'.</p> </dd> 
<dt>set_remove_cdata ($flag)</dt> 
<dd>Sets (or unsets) the flag that forces the twig to output &quot;#CDATA&quot; sections as regular (escaped) &quot;#PCDATA&quot;.</dd> 
<dt>print_prolog ($optional_filehandle, %options)</dt> 
<dd>Prints the prolog (XML declaration + DTD + entity declarations) of a document. <p>Options: see &quot;flush &quot;.</p> </dd> 
<dt>prolog ($optional_filehandle, %options)</dt> 
<dd>Returns the prolog (XML declaration + DTD + entity declarations) of a document. <p>Options: see &quot;flush &quot;.</p> </dd> 
<dt>finish</dt> 
<dd>Calls the Expat &quot;finish&quot; method. Unsets all handlers (including internal ones that set context), but expat continues parsing to the end of the document or until it finds an error. It should finish a lot faster than with the handlers set.</dd> 
<dt>finish_print</dt> 
<dd>Stops twig processing, flush the twig, and proceed to finish printing the document as fast as possible. Use this method when modifying a document and the modification is done.</dd> 
<dt>finish_now</dt> 
<dd>Stops twig processing, does not finish parsing the document (which could actually be not well-formed after the point where &quot;finish_now&quot; is called). Execution resumes after the &quot;Lparse&quot;&gt; or &quot;parsefile &quot; call. The content of the twig is what has been parsed so far (all open elements at the time &quot;finish_now&quot; is called are considered closed).</dd> 
<dt>set_expand_external_entities</dt> 
<dd>Same as using the &quot;expand_external_ents &quot; option when creating the twig.</dd> 
<dt>set_input_filter</dt> 
<dd>Same as using the &quot;input_filter &quot; option when creating the twig.</dd> 
<dt>set_keep_atts_order</dt> 
<dd>Same as using the &quot;keep_atts_order &quot; option when creating the twig.</dd> 
<dt>set_keep_encoding</dt> 
<dd>Same as using the &quot;keep_encoding &quot; option when creating the twig.</dd> 
<dt>escape_gt</dt> 
<dd>Same as using the &quot;escape_gt &quot; option when creating the twig.</dd> 
<dt>do_not_escape_gt</dt> 
<dd>Reverts XML::Twig behavior to its default of not escaping &gt; in its output.</dd> 
<dt>set_output_filter</dt> 
<dd>Same as using the &quot;output_filter &quot; option when creating the twig.</dd> 
<dt>set_output_text_filter</dt> 
<dd>Same as using the &quot;output_text_filter &quot; option when creating the twig.</dd> 
<dt>add_stylesheet ($type, @options)</dt> 
<dd>Adds an external stylesheet to an XML document. <p>Supported types and options are:</p> </dd>
</dl> <dl> 
<dt>xsl</dt> 
<dd>Option: the url of the stylesheet. <p>Example:</p>  <pre>  $t-&gt;add_stylesheet( xsl =&gt; &quot;xsl_style.xsl&quot;);
    </pre> <p>will generate the following PI at the beginning of the document:</p>  <pre>  &lt;?xml-stylesheet type=&quot;text/xsl&quot; href=&quot;xsl_style.xsl&quot;?&gt;
    </pre> </dd> 
<dt>css</dt> 
<dd>Option: the url of the stylesheet.</dd> 
<dt>active_twig</dt> 
<dd>a class method that returns the last processed twig, so you don't necessarily need the object to call methods on it.</dd>
</dl> 
<dl> 
<dt>Methods inherited from XML::Parser::Expat</dt> 
<dd>A twig inherits all the relevant methods from XML::Parser::Expat. These methods can only be used during the parsing phase (they will generate a fatal error otherwise). <p>Inherited methods are:</p> </dd>
</dl> <dl> 
<dt>depth</dt> 
<dd>Returns the size of the context list.</dd> 
<dt>in_element</dt> 
<dd>Returns true if NAME is equal to the name of the innermost cur‐ rently opened element. If namespace processing is being used and you want to check against a name that may be in a namespace, then use the generate_ns_name method to create the NAME argument.</dd> 
<dt>within_element</dt> 
<dd>Returns the number of times the given name appears in the context list. If namespace processing is being used and you want to check against a name that may be in a namespace, then use the generate_ns_name method to create the NAME argument.</dd> 
<dt>context</dt> 
<dd>Returns a list of element names that represent open elements, with the last one being the innermost. Inside start and end tag handlers, this will be the tag of the parent element.</dd> 
<dt>current_line</dt> 
<dd>Returns the line number of the current position of the parse.</dd> 
<dt>current_column</dt> 
<dd>Returns the column number of the current position of the parse.</dd> 
<dt>current_byte</dt> 
<dd>Returns the current position of the parse.</dd> 
<dt>position_in_context</dt> 
<dd>Returns a string that shows the current parse position. LINES should be an integer &gt;= 0 that represents the number of lines on either side of the current parse line to place into the returned string.</dd> 
<dt>base ([NEWBASE])</dt> 
<dd>Returns the current value of the base for resolving relative URIs. If NEWBASE is supplied, changes the base to that value.</dd> 
<dt>current_element</dt> 
<dd>Returns the name of the innermost currently opened element. Inside start or end handlers, returns the parent of the element associated with those tags.</dd> 
<dt>element_index</dt> 
<dd>Returns an integer that is the depth-first visit order of the current element. This will be zero outside of the root element. For example, this will return 1 when called from the start handler for the root element start tag.</dd> 
<dt>recognized_string</dt> 
<dd>Returns the string from the document that was recognized in order to call the current handler. For instance, when called from a start handler, it will give us the start-tag string. The string is encoded in UTF-8. This method doesn't return a meaningful string inside declaration handlers.</dd> 
<dt>original_string</dt> 
<dd>Returns the verbatim string from the document that was recognized in order to call the current handler. The string is in the original document encoding. This method doesn't return a meaningful string inside declaration handlers.</dd> 
<dt>xpcroak</dt> 
<dd>Concatenate onto the given message the current line number within the XML document plus the message implied by ErrorContext. Then croak with the formed message.</dd> 
<dt>xpcarp</dt> 
<dd>Concatenate onto the given message the current line number within the XML document plus the message implied by ErrorContext. Then carp with the formed message.</dd> 
<dt>xml_escape(TEXT [, CHAR [, CHAR ...]])</dt> 
<dd>Returns TEXT with markup characters turned into character entities. Any additional characters provided as arguments are also turned into character references where found in TEXT. <p>(This method is broken on some versions of expat/XML::Parser.)</p> </dd>
</dl> 
<dl> 
<dt>path ( $optional_tag)</dt> 
<dd>Returns the element context in a form similar to XPath's short form: '&quot;/root/tag1/../tag&quot;'.</dd> 
<dt>get_xpath ( $optional_array_ref, $xpath, $optional_offset)</dt> 
<dd>Performs a &quot;get_xpath&quot; on the document root (see &lt;Elt|&quot;Elt&quot;&gt;). <p>If the $optional_array_ref argument is used, the array must contain elements. The $xpath expression is applied to each element in turn and the result is union of all results. This way a first query can be refined in further steps.</p> </dd> 
<dt>find_nodes ( $optional_array_ref, $xpath, $optional_offset)</dt> 
<dd>Same as &quot;get_xpath&quot;.</dd> 
<dt>findnodes ( $optional_array_ref, $xpath, $optional_offset)</dt> 
<dd>Same as &quot;get_xpath&quot; (similar to the XML::LibXML method).</dd> 
<dt>findvalue ( $optional_array_ref, $xpath, $optional_offset)</dt> 
<dd>Returns the &quot;join&quot; of all texts of the results of applying &quot;get_xpath &quot; to the node (similar to the XML::LibXML method).</dd> 
<dt>findvalues ( $optional_array_ref, $xpath, $optional_offset)</dt> 
<dd>Returns an array of all texts of the results of applying &quot;get_xpath &quot; to the node.</dd> 
<dt>subs_text ($regexp, $replace)</dt> 
<dd>Performs text substitution on the whole document, similar to perl's &quot; s///&quot; operator.</dd> 
<dt>dispose</dt> 
<dd>Useful only if you don't have &quot;Scalar::Util&quot; or &quot;WeakRef&quot; installed. <p>Properly reclaims the memory used by an XML::Twig object. As the object has circular references, it never goes out of scope, so if you want to parse lots of XML documents then the memory leak becomes a problem. Use &quot;$twig-&gt;dispose&quot; to clear this problem.</p> </dd> 
<dt>att_accessors (list_of_attribute_names)</dt> 
<dd>A convenience method that creates l-valued accessors for attributes. So &quot;$twig-&gt;create_accessors( 'foo')&quot; will create a &quot;foo&quot; method that can be called on elements:  <pre>  $elt-&gt;foo;         # equivalent to $elt-&gt;att( 'foo');
  $elt-&gt;foo( 'bar'); # equivalent to $elt-&gt;set_att( foo =&gt; 'bar');
    </pre> <p>The methods are l-valued only under those perl's that support this feature.</p> </dd> 
<dt>create_accessors (list_of_attribute_names)</dt> 
<dd>Same as att_accessors.</dd> 
<dt>elt_accessors (list_of_attribute_names)</dt> 
<dd>A convenience method that creates accessors for elements. So &quot;$twig-&gt;create_accessors( 'foo')&quot; will create a &quot;foo&quot; method that can be called on elements:  <pre>  $elt-&gt;foo;         # equivalent to $elt-&gt;first_child( 'foo');
    </pre> </dd> 
<dt>field_accessors (list_of_attribute_names)</dt> 
<dd>A convenience method that creates accessors for element values (&quot;field&quot;). So &quot;$twig-&gt;create_accessors( 'foo')&quot; will create a &quot;foo&quot; method that can be called on elements:  <pre>  $elt-&gt;foo;         # equivalent to $elt-&gt;field( 'foo');
    </pre> </dd> 
<dt>set_do_not_escape_amp_in_atts</dt> 
<dd>An evil method that I only document because Test::Pod::Coverage complaints otherwise, but really, you don't want to know about it.</dd>
</dl> <h3>XML::Twig::Elt</h3>
<dl> 
<dt>new ($optional_tag, $optional_atts, @optional_content)</dt> 
<dd>Returns the newly created element. <p>The &quot;tag&quot; is optional (but then you can't have content!), the $optional_atts argument is a reference to a hash of attributes, the content can be just a string or a list of strings and element. A content of '&quot;#EMPTY&quot;' creates an empty element.</p>  <pre> Examples: my $elt= XML::Twig::Elt-&gt;new();
           my $elt= XML::Twig::Elt-&gt;new( para =&gt; { align =&gt; 'center' });
           my $elt= XML::Twig::Elt-&gt;new( para =&gt; { align =&gt; 'center' }, 'foo');
           my $elt= XML::Twig::Elt-&gt;new( br   =&gt; '#EMPTY');
           my $elt= XML::Twig::Elt-&gt;new( 'para');
           my $elt= XML::Twig::Elt-&gt;new( para =&gt; 'this is a para');
           my $elt= XML::Twig::Elt-&gt;new( para =&gt; $elt3, 'another para');
    </pre> <p>The strings are not parsed, and the element is not attached to any twig.</p> <p><b>WARNING</b>: if you rely on IDs then you will have to set the id yourself. At this point the element does not belong to a twig yet, so the ID attribute is not known and it won't be stored in the ID list.</p> <p>Note that &quot;#COMMENT&quot;, &quot;#PCDATA&quot;, and &quot;#CDATA&quot; are valid tag names that will create those element types.</p> <p>To create an element &quot;foo&quot; containing a &quot;#CDATA&quot; section:</p>  <pre>           my $foo= XML::Twig::Elt-&gt;new( '#CDATA' =&gt; &quot;content of the CDATA section&quot;)
                                  -&gt;wrap_in( 'foo');
    </pre> <p>An attribute of '#CDATA', when set, creates the content of the element as CDATA:</p>  <pre>  my $elt= XML::Twig::Elt-&gt;new( 'p' =&gt; { '#CDATA' =&gt; 1}, 'foo &lt; bar');
    </pre> <p>creates an element.</p>  <pre>  &lt;p&gt;&lt;![CDATA[foo &lt; bar]]&gt;&lt;/&gt;
    </pre> </dd> 
<dt>parse ($string, %args)</dt> 
<dd>Creates an element from an XML string. The string is actually parsed as a new twig, then the root of that twig is returned. The arguments in %args are passed to the twig. As always, if the parse fails the parser will die, so use an &quot;eval&quot; if you want to trap syntax errors. <p>As obviously the element does not exist beforehand, this method must be explicitly called on the class:</p>  <pre>  my $elt= parse XML::Twig::Elt( &quot;&lt;a&gt; string to parse, with &lt;sub/&gt;
                                  &lt;elements&gt;, actually tons of &lt;/elements&gt;
                  h&lt;/a&gt;&quot;);
    </pre> <p>Returns the calling element.</p> </dd> 
<dt>set_inner_xml ($string)</dt> 
<dd>Sets the content of the element to be the tree created from the string. <p>Returns the calling element.</p> </dd> 
<dt>set_inner_html ($string)</dt> 
<dd>Sets the content of the element, after parsing the string with an HTML parser (HTML::Parser). <p>Returns the calling element.</p> </dd> 
<dt>set_outer_xml ($string)</dt> 
<dd>Replaces the element with the tree created from the string. <p>Returns the calling element.</p> </dd> 
<dt>print ($optional_filehandle, $optional_pretty_print_style)</dt> 
<dd>Prints an entire element, including the tags, optionally to a $optional_filehandle, optionally with a $pretty_print_style. <p>The print outputs XML data so base entities are escaped.</p> <p>No return value.</p> </dd> 
<dt>print_to_file ($filename, %options)</dt> 
<dd>Prints the element to file $filename. <p>Options: see &quot;flush&quot;.</p> </dd> 
<dt>sprint ($elt, $optional_no_enclosing_tag)</dt> 
<dd>Returns the xml string for an entire element, including the tags. If the optional second argument is true then only the string inside the element is returned (the start and end tag for $elt are not). The text is XML-escaped: base entities (&amp; and &lt; in text, &amp; &lt; and &quot; in attribute values) are turned into entities.</dd> 
<dt>gi</dt> 
<dd>Returns the gi of the element (the gi is the &quot;generic identifier&quot;, the tag name, in SGML parlance). <p>&quot;tag&quot; and &quot;name&quot; are synonyms of &quot;gi&quot;.</p> </dd> 
<dt>tag</dt> 
<dd>Same as &quot;gi &quot;.</dd> 
<dt>name</dt> 
<dd>Same as &quot;gi &quot;.</dd> 
<dt>set_gi ($tag)</dt> 
<dd>Sets the gi (tag) of an element. <p>Returns the calling element.</p> </dd> 
<dt>set_tag ($tag)</dt> 
<dd>Same as &quot;set_gi &quot;.</dd> 
<dt>set_name ($name)</dt> 
<dd>Same as &quot;set_gi &quot;.</dd> 
<dt>root</dt> 
<dd>Returns the root of the twig in which the element is contained.</dd> 
<dt>twig</dt> 
<dd>Returns the twig containing the element.</dd> 
<dt>parent ($optional_condition)</dt> 
<dd>Returns the parent of the element, or the first ancestor matching the $optional_condition.</dd> 
<dt>first_child ($optional_condition)</dt> 
<dd>Returns the first child of the element, or the first child matching the $optional_condition.</dd> 
<dt>has_child ($optional_condition)</dt> 
<dd>Same as first_child.</dd> 
<dt>has_children ($optional_condition)</dt> 
<dd>Same as first_child.</dd> 
<dt>first_child_text ($optional_condition)</dt> 
<dd>Returns the text of the first child of the element, or the first child matching the $optional_condition. If there is no first_child, then returns ''. This avoids getting the child, checking for its existence, then getting the text for trivial cases. <p>Similar methods are available for the other navigation methods:</p> </dd>
</dl> <dl> 
<dt>last_child_text</dt> 
 
<dt>prev_sibling_text</dt> 
 
<dt>next_sibling_text</dt> 
 
<dt>prev_elt_text</dt> 
 
<dt>next_elt_text</dt> 
 
<dt>child_text</dt> 
 
<dt>parent_text</dt> 

</dl> <p>All these methods also exist in &quot;trimmed&quot; variants:</p>
<dl> 
<dt>first_child_trimmed_text</dt> 
 
<dt>last_child_trimmed_text</dt> 
 
<dt>prev_sibling_trimmed_text</dt> 
 
<dt>next_sibling_trimmed_text</dt> 
 
<dt>prev_elt_trimmed_text</dt> 
 
<dt>next_elt_trimmed_text</dt> 
 
<dt>child_trimmed_text</dt> 
 
<dt>parent_trimmed_text</dt> 

</dl> 
<dl> 
<dt>field ($condition)</dt> 
<dd>Same as &quot;first_child_text&quot;.</dd> 
<dt>fields ($condition_list)</dt> 
<dd>Returns the list of fields (text of first child matching each condition). Missing fields are returned as empty strings.</dd> 
<dt>trimmed_field ($optional_condition)</dt> 
<dd>Same as &quot;first_child_trimmed_text&quot;.</dd> 
<dt>set_field ($condition, $optional_atts, @list_of_elt_and_strings)</dt> 
<dd>Sets the content of the first child of the element that matches $condition; the rest of the arguments is the same as for &quot;set_content &quot;. <p>If no child matches $condition _and_ if $condition is a valid XML element name, then a new element by that name is created and inserted as the last child.</p> <p>Returns the matching or newly created field element.</p> </dd> 
<dt>first_child_matches ($optional_condition)</dt> 
<dd>Returns the element if the first child of the element (if it exists) passes the $optional_condition, &quot;undef&quot; otherwise.  <pre>  if( $elt-&gt;first_child_matches( 'title')) ...
    </pre> <p>is equivalent to:</p>  <pre>  if( $elt-&gt;{first_child} &amp;&amp; $elt-&gt;{first_child}-&gt;passes( 'title'))
    </pre> <p>Similar methods are available for the other navigation methods:</p> </dd>
</dl> <dl> 
<dt>last_child_matches</dt> 
 
<dt>prev_sibling_matches</dt> 
 
<dt>next_sibling_matches</dt> 
 
<dt>prev_elt_matches</dt> 
 
<dt>next_elt_matches</dt> 
 
<dt>child_matches</dt> 
 
<dt>parent_matches</dt> 

</dl> 
<dl> 
<dt>first_child_is ($optional_condition) Same as &quot;first_child_matches&quot;.</dt> 
 
<dt>is_first_child ($optional_condition)</dt> 
<dd>Returns true (the calling element) if the element is the first child of its parent (optionally that satisfies the $optional_condition) otherwise returns 0.</dd> 
<dt>is_last_child ($optional_condition)</dt> 
<dd>Returns true (the calling element) if the element is the last child of its parent (optionally that satisfies the $optional_condition) otherwise returns 0.</dd> 
<dt>prev_sibling ($optional_condition)</dt> 
<dd>Returns the previous sibling of the element, or the previous sibling matching $optional_condition, or undefined if none exists.</dd> 
<dt>next_sibling ($optional_condition)</dt> 
<dd>Returns the next sibling of the element, or the first one matching $optional_condition, or undefined if none exists.</dd> 
<dt>next_elt ($optional_elt, $optional_condition)</dt> 
<dd>Returns the next elt (optionally matching $optional_condition) of the element (defined as the next element which opens after the current element opens). This usually returns the first child of the element. Counter-intuitive as it might seem, this allows you to loop through the whole document by starting from the root. <p>The $optional_elt is the root of a subtree. When the &quot;next_elt&quot; is out of the subtree then the method returns &quot;undef&quot;. You can then walk a sub-tree with:</p>  <pre>  my $elt= $subtree_root;
  while( $elt= $elt-&gt;next_elt( $subtree_root))
    { # insert processing code here
    }
    </pre> </dd> 
<dt>prev_elt ($optional_condition)</dt> 
<dd>Returns the previous elt (optionally matching $optional_condition) of the element (defined as the first element which opens before the current element opens). This usually returns the last descendant of the previous sibling or simply the parent.</dd> 
<dt>next_n_elt ($offset, $optional_condition)</dt> 
<dd>Returns the $offset-th element that matches the $optional_condition.</dd> 
<dt>following_elt</dt> 
<dd>Returns the following element (as per the XPath following axis).</dd> 
<dt>preceding_elt</dt> 
<dd>Returns the preceding element (as per the XPath preceding axis).</dd> 
<dt>following_elts</dt> 
<dd>Returns the list of following elements (as per the XPath following axis).</dd> 
<dt>preceding_elts</dt> 
<dd>Returns the list of preceding elements (as per the XPath preceding axis).</dd> 
<dt>children ($optional_condition)</dt> 
<dd>Returns the list of children (optionally which matches $optional_condition) of the element. The list is in document order.</dd> 
<dt>children_count ($optional_condition)</dt> 
<dd>Returns the number of children of the element (optionally which matches $optional_condition).</dd> 
<dt>children_text ($optional_condition)</dt> 
<dd>In array context, returns an array containing the text of children of the element (optionally which matches $optional_condition), or an empty array if none match. <p>In scalar context, returns the concatenation of the text of children of the element, or an empty string if none match.</p> <p>This uses the &quot;text &quot; method, which considers text in descendants too.</p> </dd> 
<dt>children_trimmed_text ($optional_condition)</dt> 
<dd>Same as &quot;children_text &quot; except uses the &quot;trimmed_text &quot; method on matching children (and their descendants).</dd> 
<dt>children_copy ($optional_condition)</dt> 
<dd>Returns a list of elements that are copies of the children of the element, optionally only those which match $optional_condition.</dd> 
<dt>descendants ($optional_condition)</dt> 
<dd>Returns the list of all descendants (optionally which match $optional_condition) of the element. This is the equivalent of the &quot;getElementsByTagName&quot; of the DOM. (By the way, if you are really a DOM addict, you can use &quot;getElementsByTagName&quot; instead.) <p>NOTE: The element itself is not part of the list; to include it, use &quot;descendants_or_self &quot;.</p> </dd> 
<dt>getElementsByTagName ($optional_condition)</dt> 
<dd>Same as &quot;descendants &quot;.</dd> 
<dt>find_by_tag_name ($optional_condition)</dt> 
<dd>Same as &quot;descendants &quot;.</dd> 
<dt>descendants_or_self ($optional_condition)</dt> 
<dd>Same as &quot;descendants &quot; except that the element itself is included in the list if it matches the $optional_condition.</dd> 
<dt>first_descendant ($optional_condition)</dt> 
<dd>Returns the first descendant of the element that matches the condition.</dd> 
<dt>last_descendant ($optional_condition)</dt> 
<dd>Returns the last descendant of the element that matches the condition.</dd> 
<dt>ancestors ($optional_condition)</dt> 
<dd>Returns the list of ancestors (optionally matching $optional_condition) of the element. The list is ordered from the innermost ancestor to the outermost one. <p>NOTE: The element itself is not part of the list; to include it, use &quot;ancestors_or_self &quot;.</p> </dd> 
<dt>ancestors_or_self ($optional_condition)</dt> 
<dd>Same as &quot;ancestors &quot; except that the element itself is included in the list if it matches the $optional_condition.</dd> 
<dt>passes ($condition)</dt> 
<dd>Returns the calling element if it passes the $condition, else &quot;undef&quot;.</dd> 
<dt>att ($att)</dt> 
<dd>Returns the value of attribute $att or &quot;undef&quot;.</dd> 
<dt>latt ($att)</dt> 
<dd>Returns the value of attribute $att or &quot;undef&quot;. <p>This method is an lvalue, so you can do &quot;$elt-&gt;latt( 'foo') = 'bar'&quot; or &quot;$elt-&gt;latt( 'foo')++;&quot;.</p> <p>If you are working with ID values, use &quot;id&quot; or &quot;set_id&quot; instead so that the internal ID hash is updated.</p> </dd> 
<dt>set_att ($att, $att_value)</dt> 
<dd>Sets the attribute of the element to the given value. <p>You can set several attributes at once:</p>  <pre>  $elt-&gt;set_att( att1 =&gt; &quot;val1&quot;, att2 =&gt; &quot;val2&quot;);
    </pre> <p>Returns the calling element.</p> </dd> 
<dt>del_att (@att)</dt> 
<dd>Deletes one or more attributes for the element. <p>You can actually delete several attributes at once:</p>  <pre>  $elt-&gt;del_att( 'att1', 'att2', 'att3');
    </pre> <p>Returns the calling element.</p> </dd> 
<dt>att_exists ($att)</dt> 
<dd>Returns true (1) if the attribute $att exists for the element, false ('') otherwise.</dd> 
<dt>cut</dt> 
<dd>Cuts the element from the tree. The element still exists in memory, and it can be copied or pasted somewhere else; it is just not attached to the tree anymore. <p>Note that the &quot;old&quot; links to the parent, previous and next siblings can still be accessed using the former_* methods.</p> </dd> 
<dt>former_next_sibling</dt> 
<dd>Returns the former next sibling of a cut node (or &quot;undef&quot; if the node has not been cut). <p>This makes it easier to write loops where you cut elements:</p>  <pre>    my $child= $parent-&gt;first_child( 'achild');
    while( $child-&gt;{'att'}-&gt;{'cut'})
      { $child-&gt;cut; $child= ($child-&gt;{former} &amp;&amp; $child-&gt;{former}-&gt;{next_sibling}); }
    </pre> </dd> 
<dt>former_prev_sibling</dt> 
<dd>Returns the former previous sibling of a cut node (or &quot;undef&quot; if the node has not been cut).</dd> 
<dt>former_parent</dt> 
<dd>Returns the former parent of a cut node (or &quot;undef&quot; if the node has not been cut).</dd> 
<dt>cut_children ($optional_condition)</dt> 
<dd>Cuts all children of the element (or all which satisfy the $optional_condition). <p>Returns the list of cut children.</p> </dd> 
<dt>cut_descendants ($optional_condition)</dt> 
<dd>Cuts all descendants of the element (or all of those which satisfy the $optional_condition). <p>Returns the list of descendants.</p> </dd> 
<dt>copy ($elt)</dt> 
<dd>Returns a copy of the element. The copy is a &quot;deep&quot; copy: all sub-elements of the element are duplicated.</dd> 
<dt>paste ($optional_position, $ref)</dt> 
<dd>Pastes a (previously &quot;cut&quot; or newly generated) element; dies if the element already belongs to a tree. <p>Returns the calling element.</p> <p>Note that the calling element is pasted, not the reference element:</p>  <pre>  $child-&gt;paste( first_child =&gt; $existing_parent);
  $new_sibling-&gt;paste( after =&gt; $this_sibling_is_already_in_the_tree);
    </pre> <p>or:</p>  <pre>  my $new_elt= XML::Twig::Elt-&gt;new( tag =&gt; $content);
  $new_elt-&gt;paste( $position =&gt; $existing_elt);
    </pre> <p>Example:</p>  <pre>  my $t= XML::Twig-&gt;new-&gt;parse( 'doc.xml')
  my $toc= $t-&gt;root-&gt;new( 'toc');
  $toc-&gt;paste( $t-&gt;root); # $toc is pasted as first child of the root
  foreach my $title ($t-&gt;findnodes( '/doc/section/title'))
    { my $title_toc= $title-&gt;copy;
      # paste $title_toc as the last child of toc
      $title_toc-&gt;paste( last_child =&gt; $toc)
    }
    </pre> <p>Position options:</p> </dd>
</dl> <dl> 
<dt>first_child (default)</dt> 
<dd>The element is pasted as the first child of $ref. <p>The DOM style position &lt;afterbegin&gt; can be used as an alias to &quot;first_child&quot;.</p> </dd> 
<dt>last_child</dt> 
<dd>The element is pasted as the last child of $ref. <p>The DOM style position &lt;beforeend&gt; can be used as an alias to &quot;last_child&quot;.</p> </dd> 
<dt>before</dt> 
<dd>The element is pasted before $ref, as its previous sibling. <p>The DOM style position &lt;beforebegin&gt; can be used as an alias to &quot;before&quot;.</p> </dd> 
<dt>after</dt> 
<dd>The element is pasted after $ref, as its next sibling. <p>The DOM style position &lt;afterend&gt; can be used as an alias to &quot;after&quot;.</p> </dd> 
<dt>within</dt> 
<dd>In this case an extra argument, $offset, should be supplied. The element will be pasted in the reference element (or in its first text child) at the given offset. To achieve this the reference element will be split at the offset.</dd>
</dl> <p>Note that you can call directly the underlying method:</p>
<dl> 
<dt>paste_before</dt> 
 
<dt>paste_after</dt> 
 
<dt>paste_first_child</dt> 
 
<dt>paste_last_child</dt> 
 
<dt>paste_within</dt> 

</dl> 
<dl> 
<dt>move ($optional_position, $ref)</dt> 
<dd>Moves an element in the tree. This is just a &quot;cut&quot; then a &quot;paste&quot;. The syntax is the same as &quot;paste&quot;. <p>Returns the calling element.</p> </dd> 
<dt>replace ($ref)</dt> 
<dd>Replaces an element in the tree. Sometimes it is just not possible to&quot;cut&quot; an element then &quot;paste&quot; another in its place, so &quot;replace&quot; comes in handy. The calling element replaces $ref. <p>Returns the provided replacement element.</p> </dd> 
<dt>replace_with (@elts)</dt> 
<dd>Replaces the calling element with one or more elements. <p>Returns the first element in the provided list.</p> </dd> 
<dt>delete</dt> 
<dd>Cuts the element and frees the memory. <p>No return value.</p> </dd> 
<dt>prefix ($text, $optional_option)</dt> 
<dd>Adds a prefix to an element. If the element is a &quot;#PCDATA&quot; element, the text is added to its PCDATA; if the element's first child is a &quot;#PCDATA&quot;, then the text is added to its PCDATA; otherwise a new &quot;#PCDATA&quot; element is created and pasted as the first child of the element. <p>Returns the calling element.</p> <p>If the option is &quot;asis&quot; then the prefix is added as-is: it is created in a separate &quot;#PCDATA&quot; element with the &quot;asis&quot; property. You can then write:</p>  <pre>  $elt1-&gt;prefix( '&lt;b&gt;', 'asis');
    </pre> <p>to create a &quot;&lt;b&gt;&quot; in the output of &quot;print&quot;.</p> </dd> 
<dt>suffix ($text, $optional_option)</dt> 
<dd>Adds a suffix to an element. If the element is a &quot;#PCDATA&quot; element, the text is added to its PCDATA, if the element's last child is a &quot;#PCDATA&quot;, then the text is added to its PCDATA, otherwise a new PCDATA element is created and pasted as the last child of the element. <p>Returns the calling element.</p> <p>If the option is &quot;asis&quot; then the suffix is added as-is: it is created in a separate &quot;#PCDATA&quot; element with the &quot;asis&quot; property. You can then write:</p>  <pre>  $elt2-&gt;suffix( '&lt;/b&gt;', 'asis');
    </pre> </dd> 
<dt>trim</dt> 
<dd>Trims the element in-place: spaces at the beginning and at the end of the element are discarded; multiple spaces within the element (or its descendants) are replaced by a single space. <p>Returns the calling element.</p> <p>Note that in some cases you can still end up with multiple spaces, if they are split between several elements:</p>  <pre>  &lt;doc&gt;  text &lt;b&gt;  hah! &lt;/b&gt;  yep&lt;/doc&gt;
    </pre> <p>gets trimmed to:</p>  <pre>  &lt;doc&gt;text &lt;b&gt; hah! &lt;/b&gt; yep&lt;/doc&gt;
    </pre> <p>This is somewhere in between a bug and a feature.</p> </dd> 
<dt>normalize</dt> 
<dd>Merge together all consecutive &quot;#PCDATA&quot; elements in the element. For example, if you have turned some elements into &quot;#PCDATA&quot; using &quot;erase &quot;, this will give you a &quot;clean&quot; element in which there all text fragments are as long as possible). <p>Returns the calling element.</p> </dd> 
<dt>simplify (%options)</dt> 
<dd>Returns a data structure suspiciously similar to XML::Simple's. Options are identical to XMLin options, see XML::Simple doc for more details (or use DATA::dumper or YAML to dump the data structure). <p><b>Note</b>: there is no magic here; if you write &quot;$twig-&gt;parsefile( $file )-&gt;simplify();&quot; then it will load the entire document in memory. I am afraid you will have to put some work into it to get just the bits you want and discard the rest. Look at the synopsis or the XML::Twig 101 section at the top of the docs for more information.</p> </dd>
</dl> <dl> 
<dt>content_key</dt> 
 
<dt>forcearray</dt> 
 
<dt>keyattr</dt> 
 
<dt>noattr</dt> 
 
<dt>normalize_space</dt> 
<dd>aka normalise_space.</dd> 
<dt>variables (%var_hash)</dt> 
<dd>%var_hash is a hash { name =&gt; value }. <p>This option allows variables in the XML to be expanded when the file is read. (there is no facility for putting the variable names back if you regenerate XML using XMLout).</p> <p>A 'variable' is any text of the form ${name} (or $name) which occurs in an attribute value or in the text content of an element. If 'name' matches a key in the supplied hashref, ${name} will be replaced with the corresponding value from the hashref. If no matching key is found, the variable will not be replaced.</p> </dd> 
<dt>var_att ($attribute_name)</dt> 
<dd>This option gives the name of an attribute that will be used to create variables in the XML:  <pre>  &lt;dirs&gt;
    &lt;dir name=&quot;prefix&quot;&gt;/usr/local&lt;/dir&gt;
    &lt;dir name=&quot;exec_prefix&quot;&gt;$prefix/bin&lt;/dir&gt;
  &lt;/dirs&gt;
    </pre> <p>Use &quot;var =&gt; 'name'&quot; to get $prefix replaced by /usr/local in the generated data structure.</p> <p>By default, variables are captured by the following regexp: /$(\w+)/.</p> </dd> 
<dt>var_regexp (regexp)</dt> 
<dd>This option changes the regexp used to capture variables. The variable name should be in $1.</dd> 
<dt>group_tags { grouping tag =&gt; grouped tag, grouping tag 2 =&gt; grouped tag 2...}</dt> 
<dd>This option is used to simplify the structure: elements listed will not be used. Their children will be, they will be considered children of the element parent. <p>If the element is:</p>  <pre>  &lt;config host=&quot;laptop.xmltwig.org&quot;&gt;
    &lt;server&gt;localhost&lt;/server&gt;
    &lt;dirs&gt;
      &lt;dir name=&quot;base&quot;&gt;/home/mrodrigu/standards&lt;/dir&gt;
      &lt;dir name=&quot;tools&quot;&gt;$base/tools&lt;/dir&gt;
    &lt;/dirs&gt;
    &lt;templates&gt;
      &lt;template name=&quot;std_def&quot;&gt;std_def.templ&lt;/template&gt;
      &lt;template name=&quot;dummy&quot;&gt;dummy&lt;/template&gt;
    &lt;/templates&gt;
  &lt;/config&gt;
    </pre> <p>then calling simplify with &quot;group_tags =&gt; { dirs =&gt; 'dir', templates =&gt; 'template'}&quot; makes the data structure be exactly as if the start and end tags for &quot;dirs&quot; and &quot;templates&quot; were not there.</p> <p>A YAML dump of the structure:</p>  <pre>  base: '/home/mrodrigu/standards'
  host: laptop.xmltwig.org
  server: localhost
  template:
    - std_def.templ
    - dummy.templ
  tools: '$base/tools'
    </pre> </dd>
</dl> 
<dl> 
<dt>split_at ($offset)</dt> 
<dd>Splits a text (&quot;#PCDATA&quot; or &quot;#CDATA&quot;) element in 2 at $offset, the original element now holds the first part of the string and a new element holds the right part. The new element is returned. <p>If the element is not a text element then the first text child of the element is split.</p> </dd> 
<dt>split ( $optional_regexp, $tag1, $atts1, $tag2, $atts2...)</dt> 
<dd>Splits the text descendants of an element in place, the text is split using the $regexp, if the regexp includes () then the matched separators will be wrapped in elements. $1 is wrapped in $tag1, with attributes $atts1 if $atts1 is given (as a hashref), $2 is wrapped in $tag2... <p>if $elt is &quot;&lt;p&gt;tati tata &lt;b&gt;tutu tati titi&lt;/b&gt; tata tati tata&lt;/p&gt;&quot;:</p>  <pre>  $elt-&gt;split( qr/(ta)ti/, 'foo', {type =&gt; 'toto'} )
    </pre> <p>will change $elt to:</p>  <pre>  &lt;p&gt;&lt;foo type=&quot;toto&quot;&gt;ta&lt;/foo&gt; tata &lt;b&gt;tutu &lt;foo type=&quot;toto&quot;&gt;ta&lt;/foo&gt;
      titi&lt;/b&gt; tata &lt;foo type=&quot;toto&quot;&gt;ta&lt;/foo&gt; tata&lt;/p&gt;
    </pre> <p>The regexp can be passed either as a string or as &quot;qr//&quot;, it defaults to \s+ just as the &quot;split&quot; built-in (but this would be quite a useless behaviour without the $optional_tag parameter).</p> <p>$optional_tag defaults to PCDATA or CDATA, depending on the initial element type.</p> <p>Returns the list of descendants (including un-touched original elements and newly created ones).</p> </dd> 
<dt>mark ( $regexp, $optional_tag, $optional_attribute_ref)</dt> 
<dd>This method behaves exactly as split, except only the newly created elements are returned.</dd> 
<dt>wrap_children ( $regexp_string, $tag, $optional_attribute_hashref)</dt> 
<dd>Wrap the children of the element that match the regexp in an element $tag. If $optional_attribute_hashref is passed, then the new element will have these attributes. <p>Returns the calling element.</p> <p>The $regexp_string includes tags, within pointy brackets, as in &quot;&lt;title&gt;&lt;para&gt;+&quot; and the usual Perl modifiers (+*?...). Inside tag brackets, only &quot;.&quot; is treated as a special regex character for matching tag names. Outside tag brackets, the usual modifiers (&quot;+*?&quot;...) work normally for matching tags, including lookaheads.</p> <p><b>Note</b>: Currently, lookbehinds do not work because the &quot;&lt;&quot; in the lookbehind expression causes issues with tag recognition.</p> <p>&quot;^&quot; and &quot;$&quot; are interpreted as the beginning and end of the children in the current twig.</p> <p>Tags can be further qualified with attributes: &quot;&lt;para type=&quot;warning&quot; classif=&quot;cosmic_secret&quot;&gt;+&quot;. The values for attributes should be xml-escaped: &quot;&lt;candy type=&quot;M&amp;amp;Ms&quot;&gt;*&quot; (&quot;&lt;&quot;, &quot;&amp;&quot; <b>&quot;&gt;&quot;</b><b></b> and &quot;&quot;&quot; should be escaped).</p> <p>Note that elements might get extra &quot;id&quot; attributes in the process. See add_id. Use strip_att to remove unwanted id's.</p> <p>For example, if the element $elt has the following content:</p>  <pre>  &lt;body&gt;
    &lt;h1&gt;Fruit&lt;/h1&gt;
    &lt;p&gt;content&lt;/p&gt;
    &lt;h2&gt;Apples&lt;/h2&gt;
    &lt;p&gt;content&lt;/p&gt;
    &lt;h3&gt;Apple Varieties&lt;/h3&gt;
    &lt;p&gt;content&lt;/p&gt;
    &lt;h2&gt;Oranges&lt;/h2&gt;
    &lt;p&gt;content&lt;/p&gt;
    &lt;h1&gt;Vegetables&lt;/h1&gt;
    &lt;p&gt;content&lt;/p&gt;
    &lt;h2&gt;Leafy Vegetables&lt;/h2&gt;
    &lt;p&gt;content&lt;/p&gt;
  &lt;/body&gt;
    </pre> <p>Then after running the code:</p>  <pre>  $elt-&gt;wrap_children('&lt;h3&gt;.*?(?=(&lt;h.&gt;)|$)', 'topic');  # &lt;h.&gt; can match h1/h2/h3
  $elt-&gt;wrap_children('&lt;h2&gt;.*?(?=(&lt;h.&gt;)|$)', 'topic');  # &lt;h.&gt; can match h1/h2
  $elt-&gt;wrap_children('&lt;h1&gt;.*?(?=(&lt;h.&gt;)|$)', topic =&gt; {toplevel =&gt; 'true'});  # &lt;h.&gt; can match h1
  $elt-&gt;strip_att('id');
    </pre> <p>$elt will contain:</p>  <pre>  &lt;body&gt;
    &lt;topic toplevel=&quot;true&quot;&gt;
      &lt;h1&gt;Fruit&lt;/h1&gt;
      &lt;p&gt;content&lt;/p&gt;
      &lt;topic&gt;
        &lt;h2&gt;Apples&lt;/h2&gt;
        &lt;p&gt;content&lt;/p&gt;
        &lt;topic&gt;
          &lt;h3&gt;Apple Varieties&lt;/h3&gt;
          &lt;p&gt;content&lt;/p&gt;
        &lt;/topic&gt;
      &lt;/topic&gt;
      &lt;topic&gt;
        &lt;h2&gt;Oranges&lt;/h2&gt;
        &lt;p&gt;content&lt;/p&gt;
      &lt;/topic&gt;
    &lt;/topic&gt;
    &lt;topic toplevel=&quot;true&quot;&gt;
      &lt;h1&gt;Vegetables&lt;/h1&gt;
      &lt;p&gt;content&lt;/p&gt;
      &lt;topic&gt;
        &lt;h2&gt;Leafy Vegetables&lt;/h2&gt;
        &lt;p&gt;content&lt;/p&gt;
      &lt;/topic&gt;
    &lt;/topic&gt;
  &lt;/body&gt;
    </pre> </dd> 
<dt>subs_text ($regexp, $replace)</dt> 
<dd>subs_text does text substitution, similar to perl's &quot; s///&quot; operator. <p>$regexp must be a perl regexp, created with the &quot;qr&quot; operator.</p> <p>Returns the calling element.</p> <p>$replace can include &quot;$1, $2&quot;... from the $regexp. It can also be used to create element and entities, by using &quot;&amp;elt( tag =&gt; { att =&gt; val }, text)&quot; (similar syntax as &quot;new &quot;) and &amp;ent( name).</p> <p>Here is a rather complex example:</p>  <pre>  $elt-&gt;subs_text( qr{(?&lt;!do not )link to (http://([^\s,]*))},
                   'see &amp;elt( a =&gt;{ href =&gt; $1 }, $2)'
                 );
    </pre> <p>This replaces text like <i>link to http://www.xmltwig.org</i> by <i>see &lt;a href=&quot;www.xmltwig.org&quot;&gt;www.xmltwig.org&lt;/a&gt;</i>, but not <i>do not link to...</i>.</p> <p>Generating entities (here replacing spaces with &amp;nbsp;):</p>  <pre>  $elt-&gt;subs_text( qr{ }, '&amp;ent( &quot;&amp;nbsp;&quot;)');
    </pre> <p>or, using a variable:</p>  <pre>  my $ent=&quot;&amp;nbsp;&quot;;
  $elt-&gt;subs_text( qr{ }, &quot;&amp;ent( '$ent')&quot;);
    </pre> <p>Note that the substitution is always global, as in using the &quot;g&quot; modifier in a perl substitution, and that it is performed on all text descendants of the element.</p> <p><b>Bug</b>: in the $regexp, you can only use &quot;\1&quot;, &quot;\2&quot;... if the replacement expression does not include elements or attributes. eg:</p>  <pre>  $t-&gt;subs_text( qr/((t[aiou])\2)/, '$2');             # ok, replaces toto, tata, titi, tutu by to, ta, ti, tu
  $t-&gt;subs_text( qr/((t[aiou])\2)/, '&amp;elt(p =&gt; $1)' ); # NOK, does not find toto...
    </pre> </dd> 
<dt>add_id ($optional_coderef)</dt> 
<dd>Adds an id to the element. <p>If the element already has an id, no new id is generated.</p> <p>Returns the id value (existing or newly generated).</p> <p>The id is an attribute, &quot;id&quot; by default, see the &quot;id&quot; option for XML::Twig &quot;new&quot; to change it. Use an id starting with &quot;#&quot; to get an id that's not output by print, flush or sprint, yet that allows you to use the elt_id method to get the element easily.</p> <p>By default, the method create an id of the form &quot;twig_id_&lt;nnnn&gt;&quot;, where &quot;&lt;nnnn&gt;&quot; is a number, incremented each time the method is called successfully.</p> </dd> 
<dt>set_id_seed ($prefix)</dt> 
<dd>By default, the id generated by &quot;add_id &quot; is &quot;twig_id_&lt;nnnn&gt;&quot;, &quot;set_id_seed&quot; changes the prefix to $prefix and resets the number to 1.</dd> 
<dt>strip_att (@att_list)</dt> 
<dd>Removes the attributes in @att_list from the calling element and all its descendants. <p>Returns the calling element.</p> </dd> 
<dt>change_att_name ($old_name, $new_name)</dt> 
<dd>Changes the name of the attribute from $old_name to $new_name. If there is no attribute $old_name, nothing happens. <p>Returns the calling element.</p> </dd> 
<dt>lc_attnames</dt> 
<dd>Lowercases the name of all the attributes of the element. <p>Returns the calling element.</p> </dd> 
<dt>sort_children_on_value (%options)</dt> 
<dd>Sorts the children of the element in place according to their text. All children are sorted. <p>Returns the calling element, with its children sorted.</p> <p>%options are:</p>  <pre>  type  : numeric |  alpha     (default: alpha)
  order : normal  |  reverse   (default: normal)
    </pre> <p>Returns the element, with its children sorted.</p> </dd> 
<dt>sort_children_on_att ($att, %options)</dt> 
<dd>Sorts the children of the element in place according to attribute $att. %options are the same as for &quot;sort_children_on_value&quot;. <p>Returns the calling element, with its children sorted.</p> </dd> 
<dt>sort_children_on_field ($tag, %options)</dt> 
<dd>Sorts the children of the element in place, according to the field $tag (the text of the first child of the child with this tag). %options are the same as for &quot;sort_children_on_value&quot;. <p>Returns the calling element, with its children sorted.</p> </dd> 
<dt>sort_children( $get_key, %options)</dt> 
<dd>Sorts the children of the element in place. The $get_key argument is a reference to a function that returns the sort key when passed an element. <p>For example:</p>  <pre>  $elt-&gt;sort_children( sub { $_[0]-&gt;att( &quot;nb&quot;) + $_[0]-&gt;text },
                       type =&gt; 'numeric', order =&gt; 'reverse'
                     );
    </pre> <p>Returns the calling element.</p> </dd> 
<dt>field_to_att ($cond, $att)</dt> 
<dd>Turns the text of the first sub-element matched by $cond into the value of attribute $att of the element. If $att is omitted then $cond is used as the name of the attribute, which makes sense only if $cond is a valid element (and attribute) name. <p>The sub-element is then cut.</p> <p>Returns the calling element.</p> </dd> 
<dt>att_to_field ($att, $tag)</dt> 
<dd>Takes the value of attribute $att and creates a sub-element $tag as first child of the element. If $tag is omitted then $att is used as the name of the sub-element. <p>Returns the calling element.</p> </dd> 
<dt>get_xpath ($xpath, $optional_offset)</dt> 
<dd>Returns a list of elements satisfying the $xpath. $xpath is an XPATH-like expression. <p>A subset of the XPATH abbreviated syntax is covered:</p>  <pre>  tag
  tag[1]    (or any other positive number)
  tag[last()]
  tag[@att]    (the attribute exists for the element)
  tag[@att=&quot;val&quot;]
  tag[@att=~ /regexp/]
  tag[att1=&quot;val1&quot; and att2=&quot;val2&quot;]    (@ is optional)
  tag[att1=&quot;val1&quot; or att2=&quot;val2&quot;]
  tag[string()=&quot;toto&quot;]   (returns tag elements which text (as per the text method)
                         is toto)
  tag[string()=~/regexp/]   (returns tag elements which text (as per the text
                            method) matches regexp)
  expressions can start with / (search starts at the document root)
  expressions can start with . (search starts at the current element)
  // can be used to get all descendants instead of just direct children
  * matches any tag
    </pre> <p>So the following examples from the <i>XPath recommendation&lt;http://www.w3.org/TR/xpath.html#path-abbrev&gt;</i> work:</p>  <pre>  para selects the para element children of the context node
  * selects all element children of the context node
  para[1] selects the first para child of the context node
  para[last()] selects the last para child of the context node
  */para selects all para grandchildren of the context node
  /doc/chapter[5]/section[2] selects the second section of the fifth chapter
     of the doc
  chapter//para selects the para element descendants of the chapter element
     children of the context node
  //para selects all the para descendants of the document root and thus selects
     all para elements in the same document as the context node
  //olist/item selects all the item elements in the same document as the
     context node that have an olist parent
  .//para selects the para element descendants of the context node
  .. selects the parent of the context node
  para[@type=&quot;warning&quot;] selects all para children of the context node that have
     a type attribute with value warning
  employee[@secretary and @assistant] selects all the employee children of the
     context node that have both a secretary attribute and an assistant
     attribute
    </pre> <p>The elements are returned in document order.</p> <p>If $optional_offset is used, then only one element will be returned - the one with the appropriate offset in the list, starting at 0.</p> <p>Quoting and interpolating variables can be a pain when the Perl syntax and the XPATH syntax collide, so use alternate quoting mechanisms like q or qq (I like q{} and qq{} myself).</p> <p>Here are some more examples to get you started:</p>  <pre>  my $p1= &quot;p1&quot;;
  my $p2= &quot;p2&quot;;
  my @res= $t-&gt;get_xpath( qq{p[string( &quot;$p1&quot;) or string( &quot;$p2&quot;)]});
  my $a= &quot;a1&quot;;
  my @res= $t-&gt;get_xpath( qq{//*[@att=&quot;$a&quot;]});
  my $val= &quot;a1&quot;;
  my $exp= qq{//p[ \@att='$val']}; # you need to use \@ or you will get a warning
  my @res= $t-&gt;get_xpath( $exp);
    </pre> <p>Note that the only supported regexps delimiters are / and that you must backslash all / in regexps AND in regular strings.</p> <p>XML::Twig does not provide full native XPATH support, but you can use &quot;XML::Twig::XPath &quot; to get &quot;findnodes&quot; to use &quot;XML::XPath&quot; as the XPath engine with full coverage of the spec.</p> </dd> 
<dt>find_nodes</dt> 
<dd>Same as &quot;get_xpath&quot;.</dd> 
<dt>findnodes</dt> 
<dd>Same as &quot;get_xpath&quot;.</dd> 
<dt>text @optional_options</dt> 
<dd>Returns a string consisting of all the &quot;#PCDATA&quot; and &quot;#CDATA&quot; in an element, without any tags. The text is not XML-escaped: base entities such as &quot;&amp;&quot; and &quot;&lt;&quot; are not escaped. <p>The '&quot;no_recurse&quot;' option will only return the text of the element, not of any included sub-elements (same as &quot;text_only &quot;).</p> </dd> 
<dt>text_only</dt> 
<dd>Same as &quot;text &quot; except that the text returned doesn't include the text of sub-elements.</dd> 
<dt>trimmed_text</dt> 
<dd>Same as &quot;text&quot; except that the text is trimmed: leading and trailing spaces are discarded, consecutive spaces are collapsed.</dd> 
<dt>set_text ($string)</dt> 
<dd>Sets the text for the element. <p>If the calling element is a &quot;#PCDATA&quot;, its text is changed to the provided text.</p> <p>Otherwise, all children of the element are deleted and replaced by a single &quot;#PCDATA&quot; child which holds the provided text.</p> <p>Returns the calling element.</p> </dd> 
<dt>merge ($elt2)</dt> 
<dd>Moves the content of $elt2 within the element.</dd> 
<dt>insert ($tag1, [$optional_atts1], $tag2, [$optional_atts2],...)</dt> 
<dd>For each tag in the list, inserts an element $tag as the only child of the element. The element gets the optional attributes in&quot;$optional_atts&lt;n&gt;.&quot; All children of the element are set as children of the new element. The upper level element is returned.  <pre>  $p-&gt;insert( table =&gt; { border=&gt; 1}, 'tr', 'td')
    </pre> <p>Put $p in a table with a visible border, a single &quot;tr&quot; and a single &quot;td&quot; and return the &quot;table&quot; element:</p>  <pre>  &lt;p&gt;&lt;table border=&quot;1&quot;&gt;&lt;tr&gt;&lt;td&gt;original content of p&lt;/td&gt;&lt;/tr&gt;&lt;/table&gt;&lt;/p&gt;
    </pre> </dd> 
<dt>wrap_in (@tag)</dt> 
<dd>Wraps elements in @tag as the successive ancestors of the element. <p>Returns the outermost newly created element (last in the list).</p> <p>&quot;$elt-&gt;wrap_in( 'td', 'tr', 'table')&quot; wraps the element as a single cell in a table for example.</p> <p>Optionally each tag can be followed by a hashref of attributes, that are set on the wrapping element:</p>  <pre>  $elt-&gt;wrap_in( p =&gt; { class =&gt; &quot;advisory&quot; }, div =&gt; { class =&gt; &quot;intro&quot;, id =&gt; &quot;div_intro&quot; });
    </pre> </dd> 
<dt>insert_new_elt ($opt_position, @args)</dt> 
<dd>Combines a &quot;new &quot; and a &quot;paste &quot;: creates a new element and pastes it, using $opt_position or 'first_child', relative to $elt. <p>@args can be either a string (which must be well-formed XML), or the same arguments as for the &quot;new&quot; method: $tag, $opt_atts_hashref and @opt_content.</p> <p>Examples:</p>  <pre>    $elt-&gt;insert_new_elt( first_child =&gt; p =&gt; { class =&gt; 'new_p' }, 'the new element' );
    </pre> <p>or:</p>  <pre>    $elt-&gt;insert_new_elt( first_child =&gt; '&lt;p class=&quot;new_p&quot;&gt;the new element&lt;/p&gt;' );
    </pre> <p>Returns the newly created element.</p> </dd> 
<dt>erase</dt> 
<dd>Erases the element: the element is deleted and all of its children are pasted in its place.</dd> 
<dt>set_content ( $optional_atts, @list_of_elt_and_strings) ( $optional_atts, '#EMPTY')</dt> 
<dd>Sets the content for the element from a list of strings and elements. Cuts all existing element children, then pastes the provided list elements as the new children. This method creates &quot;#PCDATA&quot; elements for any strings in the list. <p>The $optional_atts argument is the ref of a hash of attributes. If this argument is used then the previous attributes are deleted, otherwise they are left untouched.</p> <p><b>WARNING</b>: If you rely on IDs, then you will have to set the ID yourself. At this point the element does not belong to a twig yet, so the ID attribute is not known so it won't be stored in the ID list.</p> <p>A content of '&quot;#EMPTY&quot;' creates an empty element.</p> </dd> 
<dt>namespace ($optional_prefix)</dt> 
<dd>Returns the URI of the namespace that $optional_prefix or the element name belongs to. If the name doesn't belong to any namespace, &quot;undef&quot; is returned.</dd> 
<dt>local_name</dt> 
<dd>Returns the local name (without the prefix) for the element.</dd> 
<dt>ns_prefix</dt> 
<dd>Returns the namespace prefix for the element.</dd> 
<dt>current_ns_prefixes</dt> 
<dd>Returns a list of namespace prefixes valid for the element. The order of the prefixes in the list has no meaning. If the default namespace is currently bound, then '' appears in the list.</dd> 
<dt>inherit_att ($att, @optional_tag_list)</dt> 
<dd>Returns the value of an attribute inherited from parent tags. The value returned is found by looking for the attribute in the element then in turn in each of its ancestors. If the @optional_tag_list is supplied, then only those ancestors whose tag is in the list will be checked.</dd> 
<dt>all_children_are ($optional_condition)</dt> 
<dd>Returns true (the calling element) if all children of the element pass the $optional_condition, false (0) otherwise.</dd> 
<dt>level ($optional_condition)</dt> 
<dd>Returns the depth of the element in the twig (root is 0). If $optional_condition is given then only ancestors that match the condition are counted. <p><b>WARNING</b>: In a tree created using the &quot;twig_roots&quot; option this will not return the level in the document tree, level 0 will be the document root, level 1 will be the &quot;twig_roots&quot; elements. During the parsing (in a &quot;twig_handler&quot;) you can use the &quot;depth&quot; method on the twig object to get the real parsing depth.</p> </dd> 
<dt>in ($potential_parent)</dt> 
<dd>Returns true (the potential parent element) if the element is in the potential_parent ($potential_parent is an element), otherwise false (0).</dd> 
<dt>in_context ($cond, $optional_level)</dt> 
<dd>Returns true (the matching including element) if the element is included in an element which passes $cond optionally within $optional_level levels, otherwise false (0).</dd> 
<dt>pcdata</dt> 
<dd>Returns the text of a &quot;#PCDATA&quot; element or &quot;undef&quot; if the element is not &quot;#PCDATA&quot;.</dd> 
<dt>pcdata_xml_string</dt> 
<dd>Returns the text of a &quot;#PCDATA&quot; element or &quot;undef&quot; if the element is not &quot;#PCDATA&quot;. The text is &quot;XML-escaped&quot; ('&amp;' and '&lt;' are replaced by '&amp;amp;' and '&amp;lt;').</dd> 
<dt>set_pcdata ($text)</dt> 
<dd>Sets the text of a &quot;#PCDATA&quot; element. This method does not check that the element is indeed a &quot;#PCDATA&quot; so usually you should use &quot;set_text &quot; instead.</dd> 
<dt>append_pcdata ($text)</dt> 
<dd>Adds the text at the end of a &quot;#PCDATA&quot; element.</dd> 
<dt>is_cdata</dt> 
<dd>Returns true (1) if the element is a &quot;#CDATA&quot; element, returns false ('') otherwise.</dd> 
<dt>is_text</dt> 
<dd>Returns true (1) if the element is a &quot;#CDATA&quot; or &quot;#PCDATA&quot; element, returns false ('') otherwise.</dd> 
<dt>cdata</dt> 
<dd>Returns the text of a &quot;#CDATA&quot; element or &quot;undef&quot; if the element is not &quot;#CDATA&quot;.</dd> 
<dt>cdata_string</dt> 
<dd>Returns the XML string of a &quot;#CDATA&quot; element, including the opening and closing markers.</dd> 
<dt>set_cdata ($text)</dt> 
<dd>Sets the text of a &quot;#CDATA&quot; element.</dd> 
<dt>append_cdata ($text)</dt> 
<dd>Adds the text at the end of a &quot;#CDATA&quot; element.</dd> 
<dt>remove_cdata</dt> 
<dd>Turns all &quot;#CDATA&quot; sections in the element into regular &quot;#PCDATA&quot; elements. This is useful when converting XML to HTML, as browsers do not support CDATA sections.</dd> 
<dt>extra_data</dt> 
<dd>Returns the extra_data (comments and PI's) attached to an element.</dd> 
<dt>set_extra_data ($extra_data)</dt> 
<dd>Sets the extra_data (comments and PI's) attached to an element.</dd> 
<dt>append_extra_data ($extra_data)</dt> 
<dd>Appends extra_data to the existing extra_data before the element (if no previous extra_data exists then it is created).</dd> 
<dt>set_asis</dt> 
<dd>Sets a property of the element that causes it to be output without being XML escaped by the print functions: if it contains &quot;a &lt; b&quot; it will be output as such and not as &quot;a &amp;lt; b&quot;. This can be useful to create text elements that will be output as markup. <p>Note that all &quot;#PCDATA&quot; descendants of the element are also marked as having the property (they are the ones that are actually impacted by the change).</p> <p>If the element is a &quot;#CDATA&quot; element it will also be output asis, without the &quot;#CDATA&quot; markers. The same goes for any &quot;#CDATA&quot; descendant of the element.</p> <p>Returns the calling element.</p> </dd> 
<dt>set_not_asis</dt> 
<dd>Unsets the &quot;asis&quot; property for the element and its text descendants.</dd> 
<dt>is_asis</dt> 
<dd>Returns the &quot;asis&quot; property status of the element (1 or &quot;undef&quot;).</dd> 
<dt>closed</dt> 
<dd>Returns true if the element has been closed. Might be useful if you are somewhere in the tree, during the parse, and have no idea whether a parent element is completely loaded or not.</dd> 
<dt>get_type</dt> 
<dd>Returns the type of the element: '&quot;#ELT&quot;' for &quot;real&quot; elements, or '&quot;#PCDATA&quot;', '&quot;#CDATA&quot;', '&quot;#COMMENT&quot;', '&quot;#ENT&quot;', '&quot;#PI&quot;'.</dd> 
<dt>is_elt</dt> 
<dd>Returns the calling element if the element is a &quot;real&quot; element, or 0 if it is &quot;#PCDATA&quot;, &quot;#CDATA&quot;...</dd> 
<dt>contains_only_text</dt> 
<dd>Returns true (the calling element) if the element does not contain any other &quot;real&quot; element, otherwise false (0).</dd> 
<dt>contains_only ($exp)</dt> 
<dd>Returns true (the list of matching children) if all children of the element match the expression $exp, otherwise returns false (0).  <pre>  if( $para-&gt;contains_only( 'tt')) { ... }
    </pre> </dd> 
<dt>contains_a_single ($exp)</dt> 
<dd>Returns the (the matching child) if the element contains a single child that matches the expression $exp, otherwise returns false (0).</dd> 
<dt>is_field</dt> 
<dd>Same as &quot;contains_only_text&quot;.</dd> 
<dt>is_pcdata</dt> 
<dd>Returns true (1) if the element is a &quot;#PCDATA&quot; element, otherwise returns false ('').</dd> 
<dt>is_ent</dt> 
<dd>Returns true (1) if the element is an entity (an unexpanded entity) element, otherwise returns false ('').</dd> 
<dt>is_empty</dt> 
<dd>Returns true (1) if the element is empty, otherwise returns false ('').</dd> 
<dt>set_empty</dt> 
<dd>Flags the element as empty. No further check is made, so if the element is actually not empty the output will be messed. The only effect of this method is that the output will be &quot;&lt;tag att=&quot;value&quot;&quot;/&gt;&quot;. <p>Returns the calling element.</p> </dd> 
<dt>set_not_empty</dt> 
<dd>Flags the element as not empty. If it is actually empty then the element will be output as &quot;&lt;tag att=&quot;value&quot;&quot;&gt;&lt;/tag&gt;&quot;. <p>Returns the calling element.</p> </dd> 
<dt>is_pi</dt> 
<dd>Returns true (1) if the element is a processing instruction (&quot;#PI&quot;) element, otherwise returns false ('').</dd> 
<dt>target</dt> 
<dd>Returns the target of a processing instruction.</dd> 
<dt>set_target ($target)</dt> 
<dd>Sets the target of a processing instruction. <p>Returns the calling element.</p> </dd> 
<dt>data</dt> 
<dd>Returns the data part of a processing instruction.</dd> 
<dt>set_data ($data)</dt> 
<dd>Sets the data of a processing instruction. <p>Returns the calling element.</p> </dd> 
<dt>set_pi ($target, $data)</dt> 
<dd>Sets the target and data of a processing instruction. <p>Returns the calling element.</p> </dd> 
<dt>pi_string</dt> 
<dd>Returns the string form of a processing instruction (&quot;&lt;?target data?&gt;&quot;).</dd> 
<dt>is_comment</dt> 
<dd>Returns true (1) if the element is a comment (&quot;#COMMENT&quot;) element, otherwise returns false ('').</dd> 
<dt>set_comment ($comment_text)</dt> 
<dd>Set the text for a comment. <p>Returns the calling element.</p> </dd> 
<dt>comment</dt> 
<dd>Returns the content of a comment (just the text, not the &quot;&lt;!--&quot; and &quot;--&gt;&quot;), or &quot;undef&quot;.</dd> 
<dt>comment_string</dt> 
<dd>Returns the XML string for a comment (&quot;&lt;!-- comment --&gt;&quot;). <p>Note that an XML comment cannot start or end with a '-', or include '--' (http://www.w3.org/TR/2008/REC-xml-20081126/#sec-comments), if that is the case (because you have created the comment yourself presumably, as it could not be in the input XML), then a space will be inserted before an initial '-', after a trailing one or between two '-' in the comment (which could presumably mangle javascript &quot;hidden&quot; in an XHTML comment).</p> <p>The element must be a valid comment element.</p> </dd> 
<dt>set_ent ($entity)</dt> 
<dd>Sets an (non-expanded) entity (&quot;#ENT&quot;). $entity) is the entity text (&quot;&amp;ent;&quot;). <p>Returns the calling element.</p> </dd> 
<dt>ent</dt> 
<dd>Returns the entity for an entity (&quot;#ENT&quot;) element (&quot;&amp;ent;&quot;), otherwise returns &quot;undef&quot;.</dd> 
<dt>ent_name</dt> 
<dd>Returns the entity name for an entity (&quot;#ENT&quot;) element (&quot;ent&quot;). <p>The element must be a valid entity element.</p> </dd> 
<dt>ent_string</dt> 
<dd>Returns the entity, either expanded if the expanded version is available, or non-expanded (&quot;&amp;ent;&quot;) otherwise. <p>The element must be a valid entity element.</p> </dd> 
<dt>child ($offset, $optional_condition)</dt> 
<dd>Returns the $offset-th child of the element, optionally the $offset-th child that matches $optional_condition. The children are treated as a list, so &quot;$elt-&gt;child( 0)&quot; is the first child, while &quot;$elt-&gt;child( -1)&quot; is the last child.</dd> 
<dt>child_text ($offset, $optional_condition)</dt> 
<dd>Returns the text of a child or &quot;undef&quot; if the sibling does not exist. Arguments are the same as child.</dd> 
<dt>last_child ($optional_condition)</dt> 
<dd>Returns the last child of the element, or the last child matching $optional_condition (ie the last of the element children matching the condition), or &quot;undef&quot; if none exist/match.</dd> 
<dt>last_child_text ($optional_condition)</dt> 
<dd>Same as &quot;first_child_text&quot; but for the last child.</dd> 
<dt>sibling ($offset, $optional_condition)</dt> 
<dd>Returns the next or previous $offset-th sibling of the element, or the $offset-th one matching $optional_condition. If $offset is negative then a previous sibling is returned, if $offset is positive then a next sibling is returned. &quot;$offset=0&quot; returns the element if there is no condition or if the element matches the condition&gt;, &quot;undef&quot; otherwise.</dd> 
<dt>sibling_text ($offset, $optional_condition)</dt> 
<dd>Returns the text of a sibling or &quot;undef&quot; if the sibling does not exist. Arguments are the same as &quot;sibling&quot;.</dd> 
<dt>prev_siblings ($optional_condition)</dt> 
<dd>Returns the list of previous siblings (optionally matching $optional_condition) for the element. The elements are ordered in document order.</dd> 
<dt>next_siblings ($optional_condition)</dt> 
<dd>Returns the list of siblings (optionally matching $optional_condition) following the element. The elements are ordered in document order.</dd> 
<dt>siblings ($optional_condition)</dt> 
<dd>Returns the list of siblings (optionally matching $optional_condition) of the element (excluding the element itself). The elements are ordered in document order.</dd> 
<dt>pos ($optional_condition)</dt> 
<dd>Returns the position of the element in the children list. The first child has a position of 1 (as in XPath). <p>If the $optional_condition is given, then only siblings that match the condition are counted. If the element itself does not match the condition, then 0 is returned.</p> </dd> 
<dt>atts</dt> 
<dd>Returns a hash ref containing the element attributes.</dd> 
<dt>set_atts ({ att1=&gt;$att1_val, att2=&gt; $att2_val... })</dt> 
<dd>Set the element attributes with the hash ref supplied as the argument. The previous attributes are lost (ie the attributes set by &quot;set_atts&quot; replace all of the attributes of the element). <p>You can also pass a list instead of a hashref: &quot;$elt-&gt;set_atts( att1 =&gt; 'val1',...)&quot;.</p> </dd> 
<dt>del_atts</dt> 
<dd>Deletes all attributes of the element. <p>Returns the calling element.</p> </dd> 
<dt>att_nb</dt> 
<dd>Returns the number of attributes for the element.</dd> 
<dt>has_atts</dt> 
<dd>Returns true if the element has attributes. (In fact, this is an alias for &quot;att_nb &quot;.)</dd> 
<dt>has_no_atts</dt> 
<dd>Returns true if the element has no attributes, false (0) otherwise.</dd> 
<dt>att_names</dt> 
<dd>Returns a list of the attribute names for the element.</dd> 
<dt>att_xml_string ($att, $options)</dt> 
<dd>Returns the attribute value, where '&amp;', '&lt;' and quote (&quot; or the value of the quote option at twig creation) are XML-escaped. <p>The options are passed as a hashref. Setting &quot;escape_gt&quot; to a true value will also escape '&gt;'.</p> </dd> 
<dt>set_id ($id)</dt> 
<dd>Sets the &quot;id&quot; attribute of the element to the value. See &quot;elt_id &quot; to change the id attribute name. <p>Returns the calling element.</p> </dd> 
<dt>id</dt> 
<dd>Gets the id attribute value (or &quot;undef&quot; if none).</dd> 
<dt>del_id ($id)</dt> 
<dd>Deletes the &quot;id&quot; attribute of the element and remove it from the id list for the document. <p>Returns the calling element.</p> </dd> 
<dt>class</dt> 
<dd>Returns the &quot;class&quot; attribute for the element (methods on the &quot;class&quot; attribute are quite convenient when dealing with XHTML, or plain XML that will eventually be displayed using CSS).</dd> 
<dt>lclass</dt> 
<dd>Same as &quot;class &quot;, except that this method is an lvalue, so you can do &quot;$elt-&gt;lclass= &quot;foo&quot;&quot;.</dd> 
<dt>set_class ($class)</dt> 
<dd>Sets the &quot;class&quot; attribute for the element to $class. <p>Returns the calling element.</p> </dd> 
<dt>add_class ($class)</dt> 
<dd>Adds $class to the element &quot;class&quot; attribute: the new class is added only if not already present. <p>Note that classes are then sorted alphabetically, so the &quot;class&quot; attribute can be changed even if the class is already there.</p> <p>Returns the calling element.</p> </dd> 
<dt>remove_class ($class)</dt> 
<dd>Remove $class from the element &quot;class&quot; attribute. <p>Note that classes are then sorted alphabetically, so the &quot;class&quot; attribute can be changed even if the class is already there.</p> <p>Returns the calling element.</p> </dd> 
<dt>add_to_class ($class)</dt> 
<dd>Same as add_class.</dd> 
<dt>att_to_class ($att)</dt> 
<dd>Sets the &quot;class&quot; attribute to the value of attribute $att. <p>Returns the calling element.</p> </dd> 
<dt>add_att_to_class ($att)</dt> 
<dd>Adds the value of attribute $att to the &quot;class&quot; attribute of the element. <p>Returns the calling element.</p> </dd> 
<dt>move_att_to_class ($att)</dt> 
<dd>Adds the value of attribute $att to the &quot;class&quot; attribute of the element, then deletes the attribute. <p>Returns the calling element.</p> </dd> 
<dt>tag_to_class</dt> 
<dd>Sets the &quot;class&quot; attribute of the element to the element tag. <p>Returns the calling element.</p> </dd> 
<dt>add_tag_to_class</dt> 
<dd>Adds the element tag to its &quot;class&quot; attribute. <p>Returns the calling element.</p> </dd> 
<dt>set_tag_class ($new_tag)</dt> 
<dd>Adds the element tag to its &quot;class&quot; attribute and sets the tag to $new_tag. <p>Returns the calling element.</p> </dd> 
<dt>in_class ($class)</dt> 
<dd>Returns true (the calling element) if the element is in the class $class (if $class is one of the tokens in the element &quot;class&quot; attribute), otherwise returns false (0).</dd> 
<dt>tag_to_span</dt> 
<dd>Changes the element tag to &quot;span&quot; and sets its class to the old tag. <p>Returns the calling element.</p> </dd> 
<dt>tag_to_div</dt> 
<dd>Changes the element tag to &quot;div&quot; and sets its class to the old tag.</dd> 
<dt>DESTROY</dt> 
<dd>Frees the element from memory.</dd> 
<dt>start_tag</dt> 
<dd>Returns the string for the start tag for the element, including the &quot;/&gt;&quot; at the end of an empty element tag.</dd> 
<dt>end_tag</dt> 
<dd>Returns the string for the end tag of an element. For an empty element, returns an empty string ('').</dd> 
<dt>xml_string @optional_options</dt> 
<dd>Equivalent to &quot;$elt-&gt;sprint( 1)&quot;, returns the string for the entire element, excluding the element's tags (but nested element tags are present). <p>The '&quot;no_recurse&quot;' option will only return the text of the element, not of any included sub-elements (same as &quot;xml_text_only &quot;).</p> </dd> 
<dt>inner_xml</dt> 
<dd>Same as xml_string.</dd> 
<dt>outer_xml</dt> 
<dd>Same as sprint.</dd> 
<dt>xml_text</dt> 
<dd>Returns the text of the element, encoded (and processed by the current &quot;output_filter &quot; or &quot;output_encoding &quot; options, without any tag.</dd> 
<dt>xml_text_only</dt> 
<dd>Same as &quot;xml_text &quot; except that the text returned doesn't include the text of sub-elements.</dd> 
<dt>set_pretty_print ($style)</dt> 
<dd>Sets the pretty print method, amongst '&quot;none&quot;' (default), '&quot;nsgmls&quot;', '&quot;nice&quot;', '&quot;indented&quot;', '&quot;record&quot;' and '&quot;record_c&quot;'. <p>pretty_print styles:</p> </dd>
</dl> <dl> 
<dt>none</dt> 
<dd>the default, no &quot;\n&quot; is used.</dd> 
<dt>nsgmls</dt> 
<dd>nsgmls style, with &quot;\n&quot; added within tags.</dd> 
<dt>nice</dt> 
<dd>adds &quot;\n&quot; wherever possible (NOT SAFE, can lead to invalid XML).</dd> 
<dt>indented</dt> 
<dd>Same as &quot;nice&quot; plus indents elements (NOT SAFE, can lead to invalid XML).</dd> 
<dt>record</dt> 
<dd>table-oriented pretty print, one field per line.</dd> 
<dt>record_c</dt> 
<dd>table-oriented pretty print, more compact than &quot;record&quot;, one record per line.</dd>
</dl> <p>Returns the previous setting.</p> <dl> 
<dt>set_empty_tag_style ($style)</dt> 
<dd>Sets the method to output empty tags. Values are '&quot;normal&quot;' (default), '&quot;html&quot;', and '&quot;expand&quot;'. <p>&quot;normal&quot; outputs an empty tag '&quot;&lt;tag/&gt;&quot;', &quot;html&quot; adds a space '&quot;&lt;tag /&gt;&quot;' for elements that can be empty in XHTML and &quot;expand&quot; outputs '&quot;&lt;tag&gt;&lt;/tag&gt;&quot;'.</p> <p>Returns the previous setting.</p> </dd> 
<dt>set_remove_cdata ($flag)</dt> 
<dd>Sets (or unsets) the flag that forces the twig to output &quot;#CDATA&quot; sections as regular (escaped) &quot;#PCDATA&quot;. <p>Returns the previous setting.</p> </dd> 
<dt>set_indent ($string)</dt> 
<dd>Sets the indentation for the indented pretty print style (default is two spaces). <p>Returns the previous setting.</p> </dd> 
<dt>set_quote ($quote)</dt> 
<dd>Sets the quotes used for attributes. Valid values are '&quot;double&quot;' (default) or '&quot;single&quot;'. <p>Returns the previous setting.</p> </dd> 
<dt>cmp ($elt)</dt> 
<dd> <pre>  Compare the order of the two elements in a twig.
  C&lt;$a&gt; is the &lt;A&gt;..&lt;/A&gt; element, C&lt;$b&gt; is the &lt;B&gt;...&lt;/B&gt; element
  document                        $a-&gt;cmp( $b)
  &lt;A&gt; ... &lt;/A&gt; ... &lt;B&gt;  ... &lt;/B&gt;     -1
  &lt;A&gt; ... &lt;B&gt;  ... &lt;/B&gt; ... &lt;/A&gt;     -1
  &lt;B&gt; ... &lt;/B&gt; ... &lt;A&gt;  ... &lt;/A&gt;      1
  &lt;B&gt; ... &lt;A&gt;  ... &lt;/A&gt; ... &lt;/B&gt;      1
   $a == $b                           0
   $a and $b not in the same tree   undef
    </pre> </dd> 
<dt>before ($elt)</dt> 
<dd>Returns 1 if $elt starts before the element, 0 otherwise. If the two elements are not in the same twig then return &quot;undef&quot;.  <pre>    if( $a-&gt;cmp( $b) == -1) { return 1; } else { return 0; }
    </pre> </dd> 
<dt>after ($elt)</dt> 
<dd>Returns 1 if $elt starts after the element, 0 otherwise. If the two elements are not in the same twig then return &quot;undef&quot;.  <pre>    if( $a-&gt;cmp( $b) == -1) { return 1; } else { return 0; }
    </pre> </dd> 
<dt>other comparison methods</dt> 

</dl> <dl> 
<dt>lt</dt> 
 
<dt>le</dt> 
 
<dt>gt</dt> 
 
<dt>ge</dt> 

</dl> 
<dl> 
<dt>path</dt> 
<dd>Returns the element context in a form similar to XPath's short form: '&quot;/root/tag1/../tag&quot;'.</dd> 
<dt>xpath</dt> 
<dd>Returns a unique XPath expression that can be used to find the element again. <p>It looks like &quot;/doc/sect[3]/title&quot;: unique elements do not have an index, the others do.</p> </dd> 
<dt>flush</dt> 
<dd>Flushes the twig up to the current element (strictly equivalent to &quot;$elt-&gt;root-&gt;flush&quot;).</dd> 
<dt>private methods</dt> 
<dd>Low-level methods on the twig:</dd>
</dl> <dl> 
<dt>set_parent ($parent)</dt> 
 
<dt>set_first_child ($first_child)</dt> 
 
<dt>set_last_child ($last_child)</dt> 
 
<dt>set_prev_sibling ($prev_sibling)</dt> 
 
<dt>set_next_sibling ($next_sibling)</dt> 
 
<dt>set_twig_current</dt> 
 
<dt>del_twig_current</dt> 
 
<dt>twig_current</dt> 
 
<dt>contains_text</dt> 

</dl> <p>Those methods should not be used, unless of course you find some creative and interesting, not to mention useful, ways to do it.</p> <h3>cond</h3>
<p>Most of the navigation functions accept a condition as an optional argument The first element (or all elements for &quot;children &quot; or &quot;ancestors &quot;) that passes the condition is returned.</p>
<p>The condition is a single step of an XPath expression using the XPath subset defined by &quot;get_xpath &quot;. Additional conditions are:</p>
<p>The condition can be:</p>
<dl> 
<dt>#ELT</dt> 
<dd>Returns a &quot;real&quot; element (not a &quot;#PCDATA&quot;, &quot;#CDATA&quot;, &quot;#COMMENT&quot;, or &quot;#PI&quot; element).</dd> 
<dt>#TEXT</dt> 
<dd>Returns a &quot;#PCDATA&quot; or &quot;#CDATA&quot; element.</dd> 
<dt>regular expression</dt> 
<dd>Returns an element whose tag matches the regexp. The regexp must be created with &quot;qr//&quot;.</dd> 
<dt>code reference</dt> 
<dd>Applies the code, passing the current element as argument. If the code returns true, then the element is returned. If it returns false, then the code is applied to the next candidate.</dd>
</dl> <h3>XML::Twig::XPath</h3>
<p>XML::Twig implements a subset of XPath through the &quot;get_xpath &quot; method.</p>
<p>If you want to use the full power of XPath, then you can use &quot;XML::Twig::XPath&quot; instead. In this case, &quot;XML::Twig&quot; uses &quot;XML::XPathEngine&quot; or &quot;XML::XPath&quot; to execute XPath queries. You still need &quot;XML::XPathEngine&quot; or &quot;XML::XPath&quot; installed to be able to use &quot;XML::Twig::XPath&quot;.</p>
<p>See XML::XPathEngine or XML::XPath for more information.</p>
<p>The methods you can use are:</p>
<dl> 
<dt>findnodes ($path)</dt> 
<dd>Returns a list of nodes found by $path.</dd> 
<dt>findnodes_as_string ($path)</dt> 
<dd>Returns the nodes found reproduced as XML. The result is not guaranteed to be valid XML though.</dd> 
<dt>findvalue ($path)</dt> 
<dd>Returns the concatenation of the text content of the result nodes.</dd>
</dl>
<p>In order for &quot;XML::XPathEngine&quot; to be used as the XPath engine, the following methods are included in &quot;XML::Twig&quot;:</p>
<p>in XML::Twig:</p>
<dl> 
<dt>getRootNode</dt> 
 
<dt>getParentNode</dt> 
 
<dt>getChildNodes</dt> 

</dl>
<p>in XML::Twig::Elt:</p>
<dl> 
<dt>string_value</dt> 
 
<dt>toString</dt> 
 
<dt>getName</dt> 
 
<dt>getRootNode</dt> 
 
<dt>getNextSibling</dt> 
 
<dt>getPreviousSibling</dt> 
 
<dt>isElementNode</dt> 
 
<dt>isTextNode</dt> 
 
<dt>isPI</dt> 
 
<dt>isPINode</dt> 
 
<dt>isProcessingInstructionNode</dt> 
 
<dt>isComment</dt> 
 
<dt>isCommentNode</dt> 
 
<dt>getTarget</dt> 
 
<dt>getChildNodes</dt> 
 
<dt>getElementById</dt> 

</dl> <h3>XML::Twig::XPath::Elt</h3>
<p>The methods you can use are the same as on &quot;XML::Twig::XPath&quot; elements:</p>
<dl> 
<dt>findnodes ($path)</dt> 
<dd>Returns a list of nodes found by $path.</dd> 
<dt>findnodes_as_string ($path)</dt> 
<dd>Returns the nodes found reproduced as XML. The result is not guaranteed to be valid XML though.</dd> 
<dt>findvalue ($path)</dt> 
<dd>Returns the concatenation of the text content of the result nodes.</dd>
</dl> <h3>XML::Twig::Entity_list</h3>
<dl> 
<dt>new</dt> 
<dd>Creates an entity list.</dd> 
<dt>add ($ent)</dt> 
<dd>Adds an entity to an entity list.</dd> 
<dt>add_new_ent ($name, $val, $sysid, $pubid, $ndata, $param)</dt> 
<dd>Creates a new entity and adds it to the entity list.</dd> 
<dt>delete ($ent or $tag).</dt> 
<dd>Deletes an entity (defined by its name or by the Entity object) from the list.</dd> 
<dt>print ($optional_filehandle)</dt> 
<dd>Prints the entity list.</dd> 
<dt>list</dt> 
<dd>Returns the list as an array.</dd>
</dl> <h3>XML::Twig::Entity</h3>
<dl> 
<dt>new ($name, $val, $sysid, $pubid, $ndata, $param)</dt> 
<dd>Same arguments as the Entity handler for XML::Parser.</dd> 
<dt>print ($optional_filehandle)</dt> 
<dd>Prints an entity declaration.</dd> 
<dt>name</dt> 
<dd>Returns the name of the entity.</dd> 
<dt>val</dt> 
<dd>Returns the value of the entity.</dd> 
<dt>sysid</dt> 
<dd>Returns the system id for the entity (for NDATA entities).</dd> 
<dt>pubid</dt> 
<dd>Returns the public id for the entity (for NDATA entities).</dd> 
<dt>ndata</dt> 
<dd>Returns true if the entity is an NDATA entity.</dd> 
<dt>param</dt> 
<dd>Returns true if the entity is a parameter entity.</dd> 
<dt>text</dt> 
<dd>Returns the entity declaration text.</dd>
</dl> <h3>XML::Twig::Notation_list</h3>
<dl> 
<dt>new</dt> 
<dd>Create a notation list.</dd> 
<dt>add ($notation)</dt> 
<dd>Adds a notation to a notation list.</dd> 
<dt>add_new_notation ($name, $base, $sysid, $pubid)</dt> 
<dd>Creates a new notation and add it to the notation list.</dd> 
<dt>delete ($notation or $tag).</dt> 
<dd>Deletes a notation (defined by its name or by the Notation object) from the list.</dd> 
<dt>sprint</dt> 
<dd>Returns the notation list as a string.</dd> 
<dt>print ($optional_filehandle)</dt> 
<dd>Print the notation list.</dd> 
<dt>list</dt> 
<dd>Returns the list as an array.</dd>
</dl> <h3>XML::Twig::Notation</h3>
<dl> 
<dt>new ($name, $base, $sysid, $pubid)</dt> 
<dd>Same arguments as the Notation handler for XML::Parser.</dd> 
<dt>print ($optional_filehandle)</dt> 
<dd>Prints a notation declaration.</dd> 
<dt>name</dt> 
<dd>Returns the name of the notation.</dd> 
<dt>base</dt> 
<dd>Returns the base to be used for resolving a relative URI.</dd> 
<dt>sysid</dt> 
<dd>Returns the system id for the notation.</dd> 
<dt>pubid</dt> 
<dd>Returns the public id for the notation.</dd> 
<dt>text</dt> 
<dd>Returns the notation declaration text.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Additional examples (and a complete tutorial) can be found on the <i>XML::Twig Page&lt;http://www.xmltwig.org/xmltwig/&gt;</i>.</p>
<p>To figure out what flush does, call the following script with an XML file and an element name as arguments:</p>

<pre>  use XML::Twig;
  my ($file, $elt)= @ARGV;
  my $t= XML::Twig-&gt;new( twig_handlers =&gt;
      { $elt =&gt; sub {$_[0]-&gt;flush; print &quot;\n[flushed here]\n&quot;;} });
  $t-&gt;parsefile( $file, ErrorContext =&gt; 2);
  $t-&gt;flush;
  print &quot;\n&quot;;
</pre> <h2>NOTES</h2> <h3>Subclassing XML::Twig</h3>
<p>Useful methods:</p>
<dl> 
<dt>elt_class</dt> 
<dd>In order to subclass &quot;XML::Twig&quot; you will probably need to subclass also &quot;XML::Twig::Elt &quot;. Use the &quot;elt_class&quot; option when you create the &quot;XML::Twig&quot; object to get the elements created in a different class (which should be a subclass of &quot;XML::Twig::Elt&quot;.</dd> 
<dt>add_options</dt> 
<dd>If you inherit &quot;XML::Twig&quot; new method but want to add more options to it you can use this method to prevent XML::Twig from issuing warnings for those additional options.</dd>
</dl> <h3>DTD Handling</h3>
<p>There are 3 possibilities here. They are:</p>
<dl> 
<dt>No DTD</dt> 
<dd>No doctype, no DTD information, no entity information, the world is simple...</dd> 
<dt>Internal DTD</dt> 
<dd>The XML document includes an internal DTD, and maybe entity declarations. <p>If you use the load_DTD option when creating the twig the DTD information and the entity declarations can be accessed.</p> <p>The DTD and the entity declarations will be &quot;flush&quot;'ed (or &quot;print&quot;'ed) either as is (if they have not been modified) or as reconstructed (poorly, comments are lost, order is not kept, due to it's content this DTD should not be viewed by anyone) if they have been modified. You can also modify them directly by changing the &quot;$twig-&gt;{twig_doctype}-&gt;{internal}&quot; field (straight from XML::Parser, see the &quot;Doctype&quot; handler doc).</p> </dd> 
<dt>External DTD</dt> 
<dd>The XML document includes a reference to an external DTD, and maybe entity declarations. <p>If you use the &quot;load_DTD&quot; when creating the twig the DTD information and the entity declarations can be accessed. The entity declarations will be &quot;flush&quot;'ed (or &quot;print&quot;'ed) either as is (if they have not been modified) or as reconstructed (badly, comments are lost, order is not kept).</p> <p>You can change the doctype through the &quot;$twig-&gt;set_doctype&quot; method and print the dtd through the &quot;$twig-&gt;dtd_text&quot; or &quot;$twig-&gt;dtd_print&quot; <br/> methods.</p> <p>If you need to modify the entity list this is probably the easiest way to do it.</p> </dd>
</dl> <h3>Flush</h3>
<p>Remember that element handlers are called when the element is CLOSED, so if you have handlers for nested elements the inner handlers will be called first. It makes it for example trickier than it would seem to number nested sections (or clauses, or divs), as the titles in the inner sections are handled before the outer sections.</p> <h2>BUGS</h2>
<dl> 
<dt>segfault during parsing</dt> 
<dd>This happens when parsing huge documents, or lots of small ones, with a version of Perl before 5.16. <p>This is due to a bug in the way weak references are handled in Perl itself.</p> <p>The fix is either to upgrade to Perl 5.16 or later (&quot;perlbrew&quot; is a great tool to manage several installations of perl on the same machine).</p> <p>Another, NOT RECOMMENDED, way of fixing the problem, is to switch off weak references by writing &quot;XML::Twig::_set_weakrefs( 0);&quot; at the top of the code. This is totally unsupported, and may lead to other problems though.</p> </dd> 
<dt>entity handling</dt> 
<dd>Due to XML::Parser behaviour, non-base entities in attribute values disappear if they are not declared in the document: &quot;att=&quot;val&amp;ent;&quot;&quot; will be turned into &quot;att =&gt; val&quot;, unless you use the &quot;keep_encoding&quot; argument to &quot;XML::Twig-&gt;new&quot;.</dd> 
<dt>DTD handling</dt> 
<dd>The DTD handling methods are quite bugged. No one uses them and it seems very difficult to get them to work in all cases, including with several slightly incompatible versions of XML::Parser and of libexpat. <p>Basically you can read the DTD, output it back properly, and update entities, but not much more.</p> <p>So use XML::Twig with standalone documents, or with documents referring to an external DTD, but don't expect it to properly parse and even output back the DTD.</p> </dd> 
<dt>ID list</dt> 
<dd>The ID list is NOT updated when elements are cut or deleted.</dd> 
<dt>change_gi</dt> 
<dd>This method will not function properly if you do:  <pre>     $twig-&gt;change_gi( $old1, $new);
     $twig-&gt;change_gi( $old2, $new);
     $twig-&gt;change_gi( $new, $even_newer);
    </pre> </dd> 
<dt>sanity check on XML::Parser method calls</dt> 
<dd>XML::Twig should really prevent calls to some XML::Parser methods, especially the &quot;setHandlers&quot; method.</dd> 
<dt>pretty printing</dt> 
<dd>Pretty printing (at least using the '&quot;indented&quot;' style) is hard to get right! Only elements that belong to the document will be properly indented. Printing elements that do not belong to the twig makes it impossible for XML::Twig to figure out their depth, and thus their indentation level. <p>Also there is an unavoidable bug when using &quot;flush&quot; and pretty printing for elements with mixed content that start with an embedded element:</p>  <pre>  &lt;elt&gt;&lt;b&gt;b&lt;/b&gt;toto&lt;b&gt;bold&lt;/b&gt;&lt;/elt&gt;
  will be output as
  &lt;elt&gt;
    &lt;b&gt;b&lt;/b&gt;toto&lt;b&gt;bold&lt;/b&gt;&lt;/elt&gt;
    </pre> <p>if you flush the twig when you find the &quot;&lt;b&gt;&quot; element.</p> </dd>
</dl> <h2>Globals</h2>
<p>These are the things that can mess up calling code, especially if threaded. They might also cause problem under mod_perl.</p>
<dl> 
<dt>Exported constants</dt> 
<dd>Whether you want them or not you get them! These are subroutines to use as constant when creating or testing elements:  <pre>  PCDATA  return '#PCDATA'
  CDATA   return '#CDATA'
  PI      return '#PI', I had the choice between PROC and PI :--(
    </pre> </dd> 
<dt>Module scoped values: constants</dt> 
<dd>these should cause no trouble:  <pre>  %base_ent= ( '&gt;' =&gt; '&amp;gt;',
               '&lt;' =&gt; '&amp;lt;',
               '&amp;' =&gt; '&amp;amp;',
               &quot;'&quot; =&gt; '&amp;apos;',
               '&quot;' =&gt; '&amp;quot;',
             );
  CDATA_START   = &quot;&lt;![CDATA[&quot;;
  CDATA_END     = &quot;]]&gt;&quot;;
  PI_START      = &quot;&lt;?&quot;;
  PI_END        = &quot;?&gt;&quot;;
  COMMENT_START = &quot;&lt;!--&quot;;
  COMMENT_END   = &quot;--&gt;&quot;;
    </pre> <p>pretty print styles:</p>  <pre>  ( $NSGMLS, $NICE, $INDENTED, $INDENTED_C, $WRAPPED, $RECORD1, $RECORD2)= (1..7);
    </pre> <p>empty tag output style:</p>  <pre>  ( $HTML, $EXPAND)= (1..2);
    </pre> </dd> 
<dt>Module scoped values: might be changed</dt> 
<dd>Most of these deal with pretty printing, so the worst that can happen is probably that XML output does not look right, but is still valid and processed identically by XML processors. <p>$empty_tag_style can mess up HTML bowsers though and changing $ID would most likely create problems.</p>  <pre>  $pretty=0;           # pretty print style
  $quote='&quot;';          # quote for attributes
  $INDENT= '  ';       # indent for indented pretty print
  $empty_tag_style= 0; # how to display empty tags
  $ID                  # attribute used as an id ('id' by default)
    </pre> </dd> 
<dt>Module scoped values: definitely changed</dt> 
<dd>These 2 variables are used to replace tags by an index, thus saving some space when creating a twig. If they really cause you too much trouble, let me know, it is probably possible to create either a switch or at least a version of XML::Twig that does not perform this optimization.  <pre>  %gi2index;     # tag =&gt; index
  @index2gi;     # list of tags
    </pre> </dd>
</dl>
<p>If you need to manipulate all those values, you can use the following methods on the XML::Twig object:</p>
<dl> 
<dt>global_state</dt> 
<dd>Returns a hashref with all the global variables used by XML::Twig. <p>The hash has the following fields: &quot;pretty&quot;, &quot;quote&quot;, &quot;indent&quot;, &quot;empty_tag_style&quot;, &quot;keep_encoding&quot;, &quot;expand_external_entities&quot;, &quot;output_filter&quot;, &quot;output_text_filter&quot;, &quot;keep_atts_order&quot;.</p> </dd> 
<dt>set_global_state ($state)</dt> 
<dd>Sets the global state, $state is a hashref.</dd> 
<dt>save_global_state</dt> 
<dd>Saves the current global state.</dd> 
<dt>restore_global_state</dt> 
<dd>Restores the previously saved (using &quot;Lsave_global_state&quot;&gt; state.</dd>
</dl> <h2>TODO</h2>
<dl> 
<dt>SAX handlers</dt> 
<dd>Allowing XML::Twig to work on top of any SAX parser.</dd> 
<dt>multiple twigs are not well supported</dt> 
<dd>A number of twig features are just global at the moment. These include the ID list and the &quot;tag pool&quot; (if you use &quot;change_gi&quot; then you change the tag for ALL twigs). <p>A future version will try to support this while trying not to be to hard on performance (at least when a single twig is used!).</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Michel Rodriguez &lt;mirod@cpan.org&gt;.</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>Bug reports should be sent using: <i>RT &lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=XML-Twig&gt;</i>.</p>
<p>Comments can be sent to mirod@cpan.org.</p>
<p>The XML::Twig page is at &lt;http://www.xmltwig.org/xmltwig/&gt; It includes the development version of the module, a slightly better version of the documentation, examples, a tutorial and a: <i>Processing XML efficiently with Perl and XML::Twig:</i> <i>&lt;http://www.xmltwig.org/xmltwig/tutorial/index.ht.ml&gt;</i>.</p> <h2>SEE ALSO</h2>
<p>Complete docs, including a tutorial, examples, an easier to use HTML version of the docs, a quick reference card and a FAQ are available at &lt;http://www.xmltwig.org/xmltwig/&gt;.</p>
<p>git repository at &lt;http://github.com/mirod/xmltwig&gt;.</p>
<p>XML::Parser, XML::Parser::Expat, XML::XPath, Encode, Text::Iconv, Scalar::Utils.</p> <h3>Alternative Modules</h3>
<p>XML::Twig is not the only XML::Processing module available on CPAN (far from it!).</p>
<p>The main alternative I would recommend is XML::LibXML.</p>
<p>Here is a quick comparison of the 2 modules:</p>
<p>XML::LibXML, actually &quot;libxml2&quot; on which it is based, sticks to the standards, and implements a good number of them in a rather strict way: XML, XPath, DOM, RelaxNG, I must be forgetting a couple (XInclude?). It is fast and rather frugal memory-wise.</p>
<p>XML::Twig is older: when I started writing it XML::Parser/expat was the only game in town. It implements XML and that's about it (plus a subset of XPath, and you can use XML::Twig::XPath if you have XML::XPathEngine installed for full support). It is slower and requires more memory for a full tree than XML::LibXML. On the plus side (yes, there is a plus side!) it lets you process a big document in chunks, and thus let you tackle documents that couldn't be loaded in memory by XML::LibXML, and it offers a lot (and I mean a LOT!) of higher-level methods, for everything, from adding structure to &quot;low-level&quot; XML, to shortcuts for XHTML conversions and more. It also DWIMs quite a bit, getting comments and non-significant whitespaces out of the way but preserving them in the output for example. As it does not stick to the DOM, is also usually leads to shorter code than in XML::LibXML.</p>
<p>Beyond the pure features of the 2 modules, XML::LibXML seems to be preferred by &quot;XML-purists&quot;, while XML::Twig seems to be more used by Perl Hackers who have to deal with XML. As you have noted, XML::Twig also comes with quite a lot of docs, but I am sure if you ask for help about XML::LibXML here or on Perlmonks you will get answers.</p>
<p>Note that it is actually quite hard for me to compare the 2 modules: on one hand I know XML::Twig inside-out and I can get it to do pretty much anything I need to (or I improve it ;--), while I have a very basic knowledge of XML::LibXML. So feature-wise, I'd rather use XML::Twig ;--). On the other hand, I am painfully aware of some of the deficiencies, potential bugs and plain ugly code that lurk in XML::Twig, even though you are unlikely to be affected by them (unless for example you need to change the DTD of a document programmatically), while I haven't looked much into XML::LibXML so it still looks shinny and clean to me.</p>
<p>That said, if you need to process a document that is too big to fit memory and XML::Twig is too slow for you, my reluctant advice would be to use &quot;bare&quot; XML::Parser. It won't be as easy to use as XML::Twig: basically with XML::Twig you trade some speed (depending on what you do from a factor 3 to... none) for ease-of-use, but it will be easier IMHO than using SAX (albeit not standard), and at this point a LOT faster (see the last test in &lt;http://www.xmltwig.org/article/simple_benchmark/&gt;).</p>
