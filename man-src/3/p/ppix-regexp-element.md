---
title: "PPIx::Regexp::Element(3)"
name: "ppix-regexp-element"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-regexp-element/"
description: "PPIx::Regexp::Element – Base of the PPIx::Regexp hierarchy."
---

<p>PPIx::Regexp::Element – Base of the PPIx::Regexp hierarchy.</p> <h2>SYNOPSIS</h2>
<pre><code>No user-serviceable parts inside.</code></pre><h2>INHERITANCE</h2>
<p>&quot;PPIx::Regexp::Element&quot; is not descended from any other class.</p>
<p>&quot;PPIx::Regexp::Element&quot; is the parent of PPIx::Regexp::Node and PPIx::Regexp::Token.</p> <h2>DESCRIPTION</h2>
<p>This class is the base of the PPIx::Regexp object hierarchy. It provides the same kind of navigational functionality that is provided by PPI::Element.</p> <h2>METHODS</h2>
<p>This class provides the following public methods. Methods not documented here are private, and unsupported in the sense that the author reserves the right to change or remove them without notice.</p> <h3>accepts_perl</h3>
<pre> $token-&gt;accepts_perl( '5.020' )
     and say 'This works under Perl 5.20';
</pre>
<p>This method returns a true value if the token is acceptable under the specified version of Perl, and a false value otherwise. Unless the token (or its contents) have been equivocated on, the result is simply what you would expect based on testing the results of <b>perl_version_introduced()</b> and <b>perl_version_removed()</b> versus the given Perl version number.</p>
<p>This method was added in version 0.051_01.</p> <h3>ancestor_of</h3>
<p>This method returns true if the object is an ancestor of the argument, and false otherwise. By the definition of this method, $self is its own ancestor.</p> <h3>can_be_quantified</h3>
<pre> $token-&gt;can_be_quantified()
     and print &quot;This element can be quantified.\n&quot;;
</pre>
<p>This method returns true if the element can be quantified.</p> <h3>class</h3>
<p>This method returns the class name of the element. It is the same as &quot;ref $self&quot;.</p> <h3>column_number</h3>
<p>This method returns the column number of the first character in the element, or &quot;undef&quot; if that can not be determined.</p> <h3>comment</h3>
<p>This method returns true if the element is a comment and false otherwise.</p> <h3>content</h3>
<p>This method returns the content of the element.</p> <h3>descendant_of</h3>
<p>This method returns true if the object is a descendant of the argument, and false otherwise. By the definition of this method, $self is its own descendant.</p> <h3>explain</h3>
<p>This method returns a brief explanation of what the element does. The return will be either a string or &quot;undef&quot; in scalar context, but may be multiple values or an empty array in list context.</p>
<p>This method should be considered experimental. What it returns may change without notice as my understanding of what all the pieces/parts of a Perl regular expression evolves. The worst case is that it will prove entirely infeasible to implement satisfactorily, in which case it will be put through a deprecation cycle and retracted.</p> <h3>error</h3>
<pre> say $token-&gt;error();
</pre>
<p>If an element is one of the classes that represents a parse error, this method <b>may</b> return a brief message saying why. Otherwise it will return &quot;undef&quot;.</p> <h3>is_matcher</h3>
<p>This method reports on whether the element potentially matches something. Possible returns are a true value if it does, a false (but defined) value if it does not, or &quot;undef&quot; if this can not be determined.</p>
<p>The idea is to classify elements based on whether they potentially match something in the target string.</p>
<p>This method is overridden to return &quot;undef&quot; in PPIx::Regexp::Token::Code, PPIx::Regexp::Token::Interpolation, and PPIx::Regexp::Token::Unknown.</p>
<p>This method is overridden to return a true value in PPIx::Regexp::Token::Assertion, PPIx::Regexp::Token::CharClass, PPIx::Regexp::Token::Literal, and PPIx::Regexp::Token::Reference.</p>
<p>For PPIx::Regexp::Node, this method is overridden to return a value computed from the node's children.</p>
<p>For anything else this method returns a false (but defined) value.</p> <h3>in_regex_set</h3>
<p>This method returns a true value if the invocant is contained in an extended bracketed character class (also known as a regex set), and a false value otherwise. This method returns true if the invocant is a PPIx::Regexp::Structure::RegexSet.</p> <h3>is_quantifier</h3>
<pre> $token-&gt;is_quantifier()
     and print &quot;This element is a quantifier.\n&quot;;
</pre>
<p>This method returns true if the element is a quantifier. You can not tell this from the element's class, because a right curly bracket may represent a quantifier for the purposes of figuring out whether a greediness token is possible.</p> <h3>line_number</h3>
<p>This method returns the line number of the first character in the element, or &quot;undef&quot; if that can not be determined.</p> <h3>location</h3>
<p>This method returns a reference to an array describing the position of the element in the regular expression, or &quot;undef&quot; if locations were not indexed.</p>
<p>The array is compatible with the corresponding PPI::Element method.</p> <h3>logical_filename</h3>
<p>This method returns the logical file name (taking &quot;#line&quot; directives into account) of the file containing first character in the element, or &quot;undef&quot; if that can not be determined.</p> <h3>logical_line_number</h3>
<p>This method returns the logical line number (taking &quot;#line&quot; directives into account) of the first character in the element, or &quot;undef&quot; if that can not be determined.</p> <h3>main_structure</h3>
<p>This method returns the PPIx::Regexp::Structure::Main that contains the element. In practice this will be a PPIx::Regexp::Structure::Regexp or a PPIx::Regexp::Structure::Replacement,</p>
<p>If the element is not contained in any such structure, &quot;undef&quot; is returned. This will happen if the element is a PPIx::Regexp or one of its immediate children.</p> <h3>modifier_asserted</h3>
<pre> $token-&gt;modifier_asserted( 'i' )
     and print &quot;Matched without regard to case.\n&quot;;
</pre>
<p>This method returns true if the given modifier is in effect for the element, and false otherwise.</p>
<p>What it does is to walk backwards from the element until it finds a modifier object that specifies the modifier, whether asserted or negated. and returns the specified value. If nobody specifies the modifier, it returns &quot;undef&quot;.</p>
<p>This method will not work reliably if called on tokenizer output.</p> <h3>next_element</h3>
<p>This method returns the next element, or nothing if there is none.</p>
<p>Unlike <b>next_sibling()</b>, this will cross from the content of a structure into the elements that define the structure, or vice versa.</p> <h3>next_sibling</h3>
<p>This method returns the element's next sibling, or nothing if there is none.</p> <h3>next_token</h3>
<p>This method returns the next token, or nothing if there is none.</p>
<p>Unlike <b>next_element()</b>, this will walk the parse tree.</p> <h3>parent</h3>
<p>This method returns the parent of the element, or undef if there is none.</p> <h3>perl_version_introduced</h3>
<p>This method returns the version of Perl in which the element was introduced. This will be at least 5.000. Before 5.006 I am relying on the <i>perldelta</i>, <i>perlre</i>, and <i>perlop</i> documentation, since I have been unable to build earlier Perls. Since I have found no documentation before 5.003, I assume that anything found in 5.003 is also in 5.000.</p>
<p>Since this all depends on my ability to read and understand masses of documentation, the results of this method should be viewed with caution, if not downright skepticism.</p>
<p>There are also cases which are ambiguous in various ways. For those see the PPIx::Regexp documentation, particularly Changes in Syntax.</p>
<p>Very occasionally, a construct will be removed and then added back. If this happens, this method will return the <b>lowest</b> version in which the construct appeared. For the known instances of this, see the PPIx::Regexp documentation, particularly Equivocation.</p> <h3>perl_version_removed</h3>
<p>This method returns the version of Perl in which the element was removed. If the element is still valid the return is &quot;undef&quot;.</p>
<p>All the <i>caveats</i> to <b>perl_version_introduced()</b> apply here also, though perhaps less severely since although many features have been introduced since 5.0, few have been removed.</p>
<p>Very occasionally, a construct will be removed and then added back. If this happens, this method will return the &quot;undef&quot; if the construct is present in the highest-numbered version of Perl (whether production or development), or the version after the highest-numbered version in which it appeared otherwise. For the known instances of this, see the PPIx::Regexp documentation, particularly Equivocation.</p> <h3>previous_element</h3>
<p>This method returns the previous element, or nothing if there is none.</p>
<p>Unlike <b>previous_sibling()</b>, this will cross from the content of a structure into the elements that define the structure, or vice versa.</p> <h3>previous_sibling</h3>
<p>This method returns the element's previous sibling, or nothing if there is none.</p>
<p>This method is analogous to the same-named PPI::Element method, in that it will not cross from the content of a structure into the elements that define the structure.</p> <h3>previous_token</h3>
<p>This method returns the previous token, or nothing if there is none.</p>
<p>Unlike <b>previous_element()</b>, this will walk the parse tree.</p> <h3>raw_width</h3>
<pre> my ( $raw_min, $raw_max ) = $self-&gt;raw_width();
</pre>
<p>This public method returns the minimum and maximum width matched by the element before taking into account such details as what the element actually is and how it is quantified. Either or both elements can be &quot;undef&quot; if the width can not be determined, and the maximum can be &quot;Inf&quot;.</p>
<p>This method was added in version 0.085_01.</p> <h3>remove_insignificant</h3>
<p>This method returns a new object manufactured from the invocant, but containing only elements for which &quot;$elem-&gt;significant()&quot; returns a true value.</p>
<p>If you call this method on a PPIx::Regexp::Node you will get back a deep clone, but without the insignificant elements.</p>
<p>If you call this method on any other PPIx::Regexp class you will get back either the invocant or nothing. This may change to a clone of the invocant or nothing if unforeseen problems arise with returning the invocant, or if objects become mutable (unlikely, but not impossible.)</p> <h3>requirements_for_perl</h3>
<pre> say $token-&gt;requirements_for_perl();
</pre>
<p>This method returns a string representing the Perl requirements for a given module. This should only be used for informational purposes, as the format of the string may be subject to change.</p>
<p>At the moment, the returns may be:</p>

<pre> version &lt;= $]
 version &lt;= $] &lt; version
 two or more of the above joined by '||'
 ! $]
</pre>
<p>The last means that, although all the components of the regular expression can be compiled by <b>some</b> version of Perl, there is no version that will compile all of them.</p>
<p>I reiterate: the returned string may be subject to change, maybe without warning.</p>
<p>This method was added in version 0.051_01.</p> <h3>scontent</h3>
<p>This method returns the significant content of the element. That is, if called on the parse of '/ f u b a r /x', it returns '/fubar/x'. If the invocant contains no insignificant elements, it is the same as <b>content()</b>. If called on an insignificant element, it returns nothing -- that is, &quot;undef&quot; in scalar context, and an empty list in list context.</p>
<p>This method was inspired by jb's question on Perl Monks about stripping comments and white space from a regular expression: &lt;https://perlmonks.org/?node_id=1207556&gt;</p>
<p>This method was added in version 0.053_01</p> <h3>significant</h3>
<p>This method returns true if the element is significant and false otherwise.</p> <h3>snext_element</h3>
<p>This method returns the next significant element, or nothing if there is none.</p>
<p>Unlike <b>snext_sibling()</b>, this will cross from the content of a structure into the elements that define the structure, or vice versa.</p> <h3>snext_sibling</h3>
<p>This method returns the element's next significant sibling, or nothing if there is none.</p>
<p>This method is analogous to the same-named PPI::Element method, in that it will not cross from the content of a structure into the elements that define the structure.</p> <h3>sprevious_element</h3>
<p>This method returns the previous significant element, or nothing if there is none.</p>
<p>Unlike <b>sprevious_sibling()</b>, this will cross from the content of a structure into the elements that define the structure, or vice versa.</p> <h3>sprevious_sibling</h3>
<p>This method returns the element's previous significant sibling, or nothing if there is none.</p>
<p>This method is analogous to the same-named PPI::Element method, in that it will not cross from the content of a structure into the elements that define the structure.</p> <h3>statement</h3>
<p>This method returns the PPI::Statement that contains this element, or nothing if the statement can not be determined.</p>
<p>In general this method will return something only under the following conditions:</p>
<ul> <li>The element is contained in a PPIx::Regexp object;</li> <li>That object was initialized from a PPI::Element;</li> <li>The PPI::Element is contained in a statement.</li>
</ul> <h3>tokens</h3>
<p>This method returns all tokens contained in the element.</p> <h3>top</h3>
<p>This method returns the top of the hierarchy.</p> <h3>unescaped_content</h3>
<p>This method returns the content of the element, unescaped.</p> <h3>visual_column_number</h3>
<p>This method returns the visual column number (taking tabs into account) of the first character in the element, or &quot;undef&quot; if that can not be determined.</p> <h3>whitespace</h3>
<p>This method returns true if the element is whitespace and false otherwise.</p> <h3>width</h3>
<pre> my ( $min, $max ) = $self-&gt;width();
</pre>
<p>This method returns the minimum and maximum number of characters this element can match.</p>
<p>Either element can be &quot;undef&quot; if it cannot be determined. For example, for &quot;/$foo/&quot; both elements will be &quot;undef&quot;. Recursions will return &quot;undef&quot; because they can not be analyzed statically -- or at least I am not smart enough to do so. Back references <b>may</b> return &quot;undef&quot; if the referred-to group can not be uniquely determined.</p>
<p>It is possible for $max to be &quot;Inf&quot;. For example, for &quot;/x*/&quot; $max will be &quot;Inf&quot;.</p>
<p>Elements that do not actually match anything will return zeros.</p>
<p><b>Note:</b> This method was added because I wanted better detection of variable-length look-behinds. Both it and <b>raw_width()</b> (above) should be considered somewhat experimental.</p>
<p>This method was added in version 0.085_01.</p> <h3>nav</h3>
<p>This method returns navigation information from the top of the hierarchy to this node. The return is a list of names of methods and references to their argument lists. The idea is that given $elem which is somewhere under $top,</p>

<pre> my @nav = $elem-&gt;nav();
 my $obj = $top;
 while ( @nav ) {
     my $method = shift @nav;
     my $args = shift @nav;
     $obj = $obj-&gt;$method( @{ $args } ) or die;
 }
 # At this point, $obj should contain the same object
 # as $elem.
</pre> <h2>SUPPORT</h2>
<p>Support is by the author. Please file bug reports at &lt;https://github.com/trwyant/perl-PPIx-Regexp/issues&gt; or in electronic mail to the author.</p> <h2>AUTHOR</h2>
<p>Thomas R. Wyant, III <i>harryfmudd at comcast dot net</i></p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2023, 2025-2026 by Thomas R. Wyant, III</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl 5.10.0. For more details, see the full text of the licenses in the directory LICENSES.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
