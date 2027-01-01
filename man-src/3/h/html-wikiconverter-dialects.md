---
title: "HTML::WikiConverter::Dialects(3)"
name: "html-wikiconverter-dialects"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-wikiconverter-dialects/"
description: "HTML::WikiConverter::Dialects – How to add a dialect"
---

<p>HTML::WikiConverter::Dialects – How to add a dialect</p> <h2>SYNOPSIS</h2>
<pre><code>  # In your dialect module:
  package HTML::WikiConverter::MySlimWiki;
  use base 'HTML::WikiConverter';
  sub rules { {
    b =&gt; { start =&gt; '**', end =&gt; '**' },
    i =&gt; { start =&gt; '//', end =&gt; '//' },
    strong =&gt; { alias =&gt; 'b' },
    em =&gt; { alias =&gt; 'i' },
    hr =&gt; { replace =&gt; "\n----\n" }
  } }
  # In a nearby piece of code:
  package main;
  use Test::More tests =&gt; 5;
  my $wc = new HTML::WikiConverter(
    dialect =&gt; 'MySlimWiki'
  );
  is( $wc-&gt;html2wiki( '&lt;b&gt;text&lt;/b&gt;' ), '**text**', b );
  is( $wc-&gt;html2wiki( '&lt;i&gt;text&lt;/i&gt;' ), '//text//', i );
  is( $wc-&gt;html2wiki( '&lt;strong&gt;text&lt;/strong&gt;' ), '**text**', 'strong' );
  is( $wc-&gt;html2wiki( '&lt;em&gt;text&lt;/em&gt;' ), '//text//', 'em' );
  is( $wc-&gt;html2wiki( '&lt;hr/&gt;' ), '----', 'hr' );</code></pre><h2>DESCRIPTION</h2>
<p>HTML::WikiConverter (or H::WC, for short) is an HTML to wiki converter. It can convert HTML source into a variety of wiki markups, called wiki &quot;dialects&quot;. This manual describes how you to create your own dialect to be plugged into HTML::WikiConverter.</p> <h2>DIALECTS</h2>
<p>Each dialect has a separate dialect module containing rules for converting HTML into wiki markup specific for that dialect. Currently, all dialect modules are in the &quot;HTML::WikiConverter::&quot; package space and subclass HTML::WikiConverter. For example, the MediaWiki dialect module is HTML::WikiConverter::MediaWiki, while PhpWiki's is HTML::WikiConverter::PhpWiki. However, dialect modules need not be in the &quot;HTML::WikiConverter::&quot; package space; you may just as easily use &quot;package MyWikiDialect;&quot; and H::WC will Do The Right Thing.</p>
<p>From now on, I'll be using the terms &quot;dialect&quot; and &quot;dialect module&quot; interchangeably.</p> <h3>Subclassing</h3>
<p>To interface with H::WC, dialects need to subclass it. This is done like so at the start of the dialect module:</p>

<pre>  package HTML::WikiConverter::MySlimWiki;
  use base 'HTML::WikiConverter';
</pre> <h3>Conversion rules</h3>
<p>Dialects guide H::WC's conversion process with a set of rules that define how HTML elements are turned into their wiki counterparts. Each rule corresponds to an HTML tag and there may be any number of rules. Rules are specified in your dialect's &quot;rules()&quot; method, which returns a reference to a hash of rules. Each entry in the hash maps a tag name to a set of subrules, as in:</p>

<pre>    $tag =&gt; \%subrules
</pre>
<p>where $tag is the name of the HTML tag (e.g., &quot;b&quot;, &quot;em&quot;, etc.) and %subrules contains subrules that specify how that tag will be converted when it is encountered in the HTML input.</p>
<p><i>Subrules</i></p>
<p>The following subrules are recognized:</p>

<pre>  start
  end
  preserve
  attributes
  empty
  replace
  alias
  block
  line_format
  line_prefix
  trim
</pre>
<p><i>A simple example</i></p>
<p>The following rules could be used for a dialect that uses &quot;*asterisks*&quot; for bold and &quot;_underscores_&quot; for italic text:</p>

<pre>  sub rules {
    b =&gt; { start =&gt; '*', end =&gt; '*' },
    i =&gt; { start =&gt; '_', end =&gt; '_' },
  }
</pre>
<p><i>Aliases</i></p>
<p>To add &quot;&lt;strong&gt;&quot; and &quot;&lt;em&gt;&quot; as aliases of &quot;&lt;b&gt;&quot; and &quot;&lt;i&gt;&quot;, use the &quot;alias&quot; subrule:</p>

<pre>  strong =&gt; { alias =&gt; 'b' },
  em =&gt; { alias =&gt; 'i' },
</pre>
<p>(The &quot;alias&quot; subrule cannot be used with any other subrule.)</p>
<p><i>Blocks</i></p>
<p>Many dialects separate paragraphs and other block-level elements with a blank line. To indicate this, use the &quot;block&quot; subrule:</p>

<pre>  p =&gt; { block =&gt; 1 },
</pre>
<p>(To better support nested block elements, if a block elements are nested inside each other, blank lines are only added to the outermost element.)</p>
<p><i>Line formatting</i></p>
<p>Many dialects require that the text of an element be contained on a single line of text, or that it cannot contain any newlines, etc. These options can be specified using the &quot;line_format&quot; subrule, which can be assigned the value &quot;single&quot;, &quot;multi&quot;, or &quot;blocks&quot;.</p>
<p>If the element must be contained on a single line, then the &quot;line_format&quot; subrule should be &quot;single&quot;. If the element can span multiple lines, but there can be no blank lines contained within, then use &quot;multi&quot;. If blank lines (which delimit blocks) are allowed, then use &quot;blocks&quot;. For example, paragraphs are specified like so in the MediaWiki dialect:</p>

<pre>  p =&gt; { block =&gt; 1, line_format =&gt; 'multi', trim =&gt; 'both' },
</pre>
<p><i>Trimming whitespace</i></p>
<p>The &quot;trim&quot; subrule specifies whether leading or trailing whitespace (or both) should be stripped from the element. To strip leading whitespace only, use &quot;leading&quot;; for trailing whitespace, use &quot;trailing&quot;; for both, use the aptly named &quot;both&quot;; for neither (the default), use &quot;none&quot;.</p>
<p><i>Line prefixes</i></p>
<p>Some elements require that each line be prefixed with a particular string. This is specified with the &quot;line_prefix&quot; subrule. For example, preformatted text in MediaWiki is prefixed with a space:</p>

<pre>  pre =&gt; { block =&gt; 1, line_prefix =&gt; ' ' },
</pre>
<p><i>Replacement</i></p>
<p>In some cases, conversion from HTML to wiki markup is as simple as string replacement. To replace a tag and its contents with a particular string, use the &quot;replace&quot; subrule. For example, in PhpWiki, three percent signs, &quot;%%%&quot;, represents a line break, &quot;&lt;br&gt;&quot;, hence:</p>

<pre>  br =&gt; { replace =&gt; '%%%' },
</pre>
<p>(The &quot;replace&quot; subrule cannot be used with any other subrule.)</p>
<p><i>Preserving HTML tags</i></p>
<p>Some dialects allow a subset of HTML in their markup. While H::WC ignores unhandled HTML tags by default (i.e., if H::WC encounters a tag that does not exist in a dialect's rule specification, then the contents of the tag is simply passed through to the wiki markup), you may specify that some be preserved using the &quot;preserve&quot; subrule. For example, to allow &quot;&lt;font&gt;&quot; tag in wiki markup:</p>

<pre>  font =&gt; { preserve =&gt; 1 },
</pre>
<p>Preserved tags may also specify a list of attributes that may also passthrough from HTML to wiki markup. This is done with the &quot;attributes&quot; subrule:</p>

<pre>  font =&gt; { preserve =&gt; 1, attributes =&gt; [ qw/ style class / ] },
</pre>
<p>(The &quot;attributes&quot; subrule can only be used if the &quot;preserve&quot; subrule is also present.)</p>
<p>Some HTML elements have no content (e.g., line breaks, images) and the wiki dialect might require them to be preserved in a more XHTML-friendly way. To indicate that a preserved tag should have no content, use the &quot;empty&quot; subrule. This will cause the element to be replaced with &quot;&lt;tag /&gt;&quot; and no end tag. For example, MediaWiki handles line breaks like so:</p>

<pre>  br =&gt; {
    preserve =&gt; 1,
    attributes =&gt; [ qw/ id class title style clear / ],
    empty =&gt; 1
  },
</pre>
<p>This will convert, for example, &quot;&lt;br clear='both'&gt;&quot; into &quot;&lt;br clear='both' /&gt;&quot;. Without specifying the &quot;empty&quot; subrule, this would be converted into the (probably undesirable) &quot;&lt;br clear='both'&gt;&lt;/br&gt;&quot;.</p>
<p>(The &quot;empty&quot; subrule can only be used if the &quot;preserve&quot; subrule is also present.)</p>
<p><i>Rules that depend on attribute values</i></p>
<p>In some circumstances, you might want your dialect's conversion rules to depend on the value of one or more attributes. This can be achieved by producing rules in a conditional manner within &quot;rules()&quot;. For example:</p>

<pre>  sub rules {
    my $self = shift;
    
    my %rules = (
      em =&gt; { start =&gt; &quot;''&quot;, end =&gt; &quot;''&quot; },
      strong =&gt; { start =&gt; &quot;'''&quot;, end =&gt; &quot;'''&quot; },
    );
    $rules{i} = { preserve =&gt; 1 } if $self-&gt;preserve_italic;
    $rules{b} = { preserve =&gt; 1 } if $self-&gt;preserve_bold;
    return \%rules;
  }
</pre> <h3>Dynamic subrules</h3>
<p>Instead of simple strings, you may use coderefs as values for the &quot;start&quot;, &quot;end&quot;, &quot;replace&quot;, and &quot;line_prefix&quot; subrules. If you do, the code will be called when the subrule is applied, and will be passed three arguments: the current H::WC object, the current HTML::Element node being operated on, and a reference to the hash containing the dialect's subrules associated with elements of that type.</p>
<p>For example, MoinMoin handles lists like so:</p>

<pre>  ul =&gt; { line_format =&gt; 'multi', block =&gt; 1, line_prefix =&gt; '  ' },
  li =&gt; { start =&gt; \&amp;_li_start, trim =&gt; 'leading' },
  ol =&gt; { alias =&gt; 'ul' },
</pre>
<p>It then defines &quot;_li_start()&quot;:</p>

<pre>  sub _li_start {
    my( $self, $node, $subrules ) = @_;
    my $bullet = '';
    $bullet = '*'  if $node-&gt;parent-&gt;tag eq 'ul';
    $bullet = '1.' if $node-&gt;parent-&gt;tag eq 'ol';
    return &quot;\n$bullet &quot;;
  }
</pre>
<p>This prefixes every unordered list item with &quot;*&quot; and every ordered list item with &quot;1.&quot;, which MoinMoin requires. It also puts each list item on its own line and places a space between the prefix and the content of the list item.</p> <h3>Subrule validation</h3>
<p>Certain subrule combinations are not allowed. Hopefully it's intuitive why this is, but in case it's not, prohibited combinations have been mentioned above parenthetically. For example, the &quot;replace&quot; and &quot;alias&quot; subrules cannot be combined with any other subrules, and &quot;attributes&quot; can only be specified alongside &quot;preserve&quot;. Invalid subrule combinations will trigger a fatal error when the H::WC object is instantiated.</p> <h3>Dialect attributes</h3>
<p>H::WC's constructor accepts a number of attributes that help determine how conversion takes place. Dialects can alter these attributes or add their own by defining an &quot;attributes()&quot; method, which returns a reference to a hash of attributes. Each entry in the hash maps the attribute's name to an attribute specification, as in:</p>

<pre>  $attr =&gt; \%spec
</pre>
<p>where $attr is the name of the attribute and %spec is a Params::Validate specification for the attribute.</p>
<p>For example, to add a boolean attribute called &quot;camel_case&quot; which is disabled by default:</p>

<pre>  sub attributes {
    camel_case =&gt; { default =&gt; 0 },
  }
</pre>
<p>Attributes defined liks this are given accessor and mutator methods via Perl's &quot;AUTOLOAD&quot; mechanism, so you can later say:</p>

<pre>  my $ok = $wc-&gt;camel_case;
  $wc-&gt;camel_case(0);
</pre>
<p>You may override the default H::WC attributes using this mechanism. For example, while H::WC considers the &quot;base_uri&quot; attribute optional, it is required for the PbWiki dialect. PbWiki can override this default-optional behavior by saying:</p>

<pre>  sub attributes {
    base_uri =&gt; { optional =&gt; 0 }
  }
</pre> <h3>Preprocessing</h3>
<p>The first step H::WC takes in converting HTML source to wiki markup is to parse the HTML into a syntax tree using HTML::TreeBuilder. It is often useful for dialects to preprocess the tree prior to converting it into wiki markup. Dialects that need to preprocess the tree can define a &quot;preprocess_node&quot; method that will be called on each node of the tree (traversal is done in pre-order). The method receives two arguments, the H::WC object, and the current HTML::Element node being traversed. It may modify the node or decide to ignore it; its return value is discarded.</p>
<p><i>Built-in preprocessors</i></p>
<p>Because they are commonly needed, H::WC automatically carries out two preprocessing steps, regardless of the dialect: 1) relative URIs in images and links are converted to absolute URIs (based upon the &quot;base_uri&quot; parameter), and 2) ignorable text (e.g. between a &quot;&lt;/td&gt;&quot; and &quot;&lt;td&gt;&quot;) is discarded.</p>
<p>H::WC also provides additional preprocessing steps that may be explicitly enabled by dialect modules.</p>
<dl> 
<dt>strip_aname</dt> 
<dd>Removes any anchor elements that do not contain an &quot;href&quot; attribute.</dd> 
<dt>caption2para</dt> 
<dd>Removes table captions and reinserts them as paragraphs before the table.</dd>
</dl>
<p>Dialects may apply these optional preprocessing steps by calling them as methods on the dialect object inside &quot;preprocess_node&quot;. For example:</p>

<pre>  sub preprocess_node {
    my( $self, $node ) = @_;
    $self-&gt;strip_aname($node);
    $self-&gt;caption2para($node);
  }
</pre> <h3>Postprocessing</h3>
<p>Once the work of converting HTML is complete, it is sometimes useful to postprocess the resulting wiki markup. Postprocessing can be used to clean up whitespace, fix subtle bugs introduced in the markup during conversion, etc.</p>
<p>Dialects that want to postprocess the wiki markup should define a &quot;postprocess_output&quot; method that will be called just before the &quot;html2wiki&quot; method returns to the client. The method will be passed two arguments, the H::WC object and a reference to the wiki markup. The method may modify the wiki markup that the reference points to; its return value is discarded.</p>
<p>For example, to replace a series of line breaks with a pair of newlines, a dialect might implement this:</p>

<pre>  sub postprocess_output {
    my( $self, $outref ) = @_;
    $$outref =~ s/&lt;br&gt;\s*&lt;br&gt;/\n\n/gs;
  }
</pre>
<p>(This example assumes that HTML line breaks were replaced with &quot;&lt;br&gt;&quot; in the wiki markup.)</p> <h3>Dialect utility methods</h3>
<p>H::WC defines a set of utility methods that dialect modules may find useful.</p>
<p><i>get_elem_contents</i></p>

<pre>  my $wiki = $wc-&gt;get_elem_contents( $node );
</pre>
<p>Converts the contents of $node into wiki markup and returns the resulting wiki markup.</p>
<p><i>get_wiki_page</i></p>

<pre>  my $title = $wc-&gt;get_wiki_page( $url );
</pre>
<p>Attempts to extract the title of a wiki page from the given URL, returning the title on success, &quot;undef&quot; on failure. If &quot;wiki_uri&quot; is empty, this method always return &quot;undef&quot;. See &quot;ATTRIBUTES&quot; in HTML::WikiConverter for details on how the &quot;wiki_uri&quot; attribute is interpreted.</p>
<p><i>is_camel_case</i></p>

<pre>  my $ok = $wc-&gt;is_camel_case( $str );
</pre>
<p>Returns true if $str is in CamelCase, false otherwise. CamelCase-ness is determined using the same rules that Kwiki's formatting module uses.</p>
<p><i>get_attr_str</i></p>

<pre>  my $attr_str = $wc-&gt;get_attr_str( $node, @attrs );
</pre>
<p>Returns a string containing the specified attributes in the given node. The returned string is suitable for insertion into an HTML tag. For example, if $node contains the HTML</p>

<pre>  &lt;style id=&quot;ht&quot; class=&quot;head&quot; onclick=&quot;editPage()&quot;&gt;Header&lt;/span&gt;
</pre>
<p>and @attrs contains &quot;id&quot; and &quot;class&quot;, then &quot;get_attr_str()&quot; will return 'id=&quot;ht&quot; class=&quot;head&quot;'.</p>
<p><i>_attr</i></p>

<pre>  my $value = $wc-&gt;_attr( $name );
</pre>
<p>Returns the value of the named attribute. This is rarely needed since you can access attribute values by treating the attribute name as a method (i.e., &quot;$wc-&gt;$name&quot;). This low-level method of accessing attributes is provided for when you need to override an attribute's accessor/mutator method, as in:</p>

<pre>  sub attributes { {
    my_attr =&gt; { default =&gt; 1 },
  } }
  sub my_attr {
    my( $wc, $name, $new_value ) = @_;
    # do something special
    return $wc-&gt;_attr( $name =&gt; $new_value );
  }
</pre> <h2>AUTHOR</h2>
<p>David J. Iberri &lt;diberri@cpan.org&gt;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2006 David J. Iberri, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
