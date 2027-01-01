---
title: "PPI::Node(3)"
name: "ppi-node"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-node/"
description: "PPI::Node – Abstract PPI Node class, an Element that can contain other Elements"
---

<p>PPI::Node – Abstract PPI Node class, an Element that can contain other Elements</p> <h2>INHERITANCE</h2>
<pre>  PPI::Node
  isa PPI::Element
</pre> <h2>SYNOPSIS</h2>
<pre><code>  # Create a typical node (a Document in this case)
  my $Node = PPI::Document-&gt;new;
  
  # Add an element to the node( in this case, a token )
  my $Token = PPI::Token::Word-&gt;new('my');
  $Node-&gt;add_element( $Token );
  
  # Get the elements for the Node
  my @elements = $Node-&gt;children;
  
  # Find all the barewords within a Node
  my $barewords = $Node-&gt;find( 'PPI::Token::Word' );
  
  # Find by more complex criteria
  my $my_tokens = $Node-&gt;find( sub { $_[1]-&gt;content eq 'my' } );
  
  # Remove all the whitespace
  $Node-&gt;prune( 'PPI::Token::Whitespace' );
  
  # Remove by more complex criteria
  $Node-&gt;prune( sub { $_[1]-&gt;content eq 'my' } );</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;PPI::Node&quot; class provides an abstract base class for the Element classes that are able to contain other elements PPI::Document, PPI::Statement, and PPI::Structure.</p>
<p>As well as those listed below, all of the methods that apply to PPI::Element objects also apply to &quot;PPI::Node&quot; objects.</p> <h2>METHODS</h2> <h3>scope</h3>
<p>The &quot;scope&quot; method returns true if the node represents a lexical scope boundary, or false if it does not.</p> <h3>add_element $Element</h3>
<p>The &quot;add_element&quot; method adds a PPI::Element object to the end of a &quot;PPI::Node&quot;. Because Elements maintain links to their parent, an Element can only be added to a single Node.</p>
<p>Returns true if the PPI::Element was added. Returns &quot;undef&quot; if the Element was already within another Node, or the method is not passed a PPI::Element object.</p> <h3>elements</h3>
<p>The &quot;elements&quot; method accesses all child elements <b>structurally</b> within the &quot;PPI::Node&quot; object. Note that in the base of the PPI::Structure classes, this &quot;DOES&quot; include the brace tokens at either end of the structure.</p>
<p>Returns a list of zero or more PPI::Element objects.</p>
<p>Alternatively, if called in the scalar context, the &quot;elements&quot; method returns a count of the number of elements.</p> <h3>first_element</h3>
<p>The &quot;first_element&quot; method accesses the first element structurally within the &quot;PPI::Node&quot; object. As for the &quot;elements&quot; method, this does include the brace tokens for PPI::Structure objects.</p>
<p>Returns a PPI::Element object, or &quot;undef&quot; if for some reason the &quot;PPI::Node&quot; object does not contain any elements.</p> <h3>last_element</h3>
<p>The &quot;last_element&quot; method accesses the last element structurally within the &quot;PPI::Node&quot; object. As for the &quot;elements&quot; method, this does include the brace tokens for PPI::Structure objects.</p>
<p>Returns a PPI::Element object, or &quot;undef&quot; if for some reason the &quot;PPI::Node&quot; object does not contain any elements.</p> <h3>children</h3>
<p>The &quot;children&quot; method accesses all child elements lexically within the &quot;PPI::Node&quot; object. Note that in the case of the PPI::Structure classes, this does <b>NOT</b> include the brace tokens at either end of the structure.</p>
<p>Returns a list of zero of more PPI::Element objects.</p>
<p>Alternatively, if called in the scalar context, the &quot;children&quot; method returns a count of the number of lexical children.</p> <h3>schildren</h3>
<p>The &quot;schildren&quot; method is really just a convenience, the significant-only variation of the normal &quot;children&quot; method.</p>
<p>In list context, returns a list of significant children. In scalar context, returns the number of significant children.</p> <h3>child $index</h3>
<p>The &quot;child&quot; method accesses a child PPI::Element object by its position within the Node.</p>
<p>Returns a PPI::Element object, or &quot;undef&quot; if there is no child element at that node.</p> <h3>schild $index</h3>
<p>The lexical structure of the Perl language ignores 'insignificant' items, such as whitespace and comments, while PPI treats these items as valid tokens so that it can reassemble the file at any time. Because of this, in many situations there is a need to find an Element within a Node by index, only counting lexically significant Elements.</p>
<p>The &quot;schild&quot; method returns a child Element by index, ignoring insignificant Elements. The index of a child Element is specified in the same way as for a normal array, with the first Element at index 0, and negative indexes used to identify a &quot;from the end&quot; position.</p> <h3>contains $Element</h3>
<p>The &quot;contains&quot; method is used to determine if another PPI::Element object is logically &quot;within&quot; a &quot;PPI::Node&quot;. For the special case of the brace tokens at either side of a PPI::Structure object, they are generally considered &quot;within&quot; a PPI::Structure object, even if they are not actually in the elements for the PPI::Structure.</p>
<p>Returns true if the PPI::Element is within us, false if not, or &quot;undef&quot; on error.</p> <h3>find $class | \&amp;wanted</h3>
<p>The &quot;find&quot; method is used to search within a code tree for PPI::Element objects that meet a particular condition.</p>
<p>To specify the condition, the method can be provided with either a simple class name (full or shortened), or a &quot;CODE&quot;/function reference.</p>

<pre>  # Find all single quotes in a Document (which is a Node)
  $Document-&gt;find('PPI::Quote::Single');
  
  # The same thing with a shortened class name
  $Document-&gt;find('Quote::Single');
  
  # Anything more elaborate, we go with the sub
  $Document-&gt;find( sub {
        # At the top level of the file...
        $_[1]-&gt;parent == $_[0]
        and (
                # ...find all comments and POD
                $_[1]-&gt;isa('PPI::Token::Pod')
                or
                $_[1]-&gt;isa('PPI::Token::Comment')
        )
  } );
</pre>
<p>The function will be passed two arguments, the top-level &quot;PPI::Node&quot; you are searching in and the current PPI::Element that the condition is testing.</p>
<p>The anonymous function should return one of three values. Returning true indicates a condition match, defined-false (0 or '') indicates no-match, and &quot;undef&quot; indicates no-match and no-descend.</p>
<p>In the last case, the tree walker will skip over anything below the &quot;undef&quot;-returning element and move on to the next element at the same level.</p>
<p>To halt the entire search and return &quot;undef&quot; immediately, a condition function should throw an exception (i.e. &quot;die&quot;).</p>
<p>Note that this same wanted logic is used for all methods documented to have a &quot;\&amp;wanted&quot; parameter, as this one does.</p>
<p>The &quot;find&quot; method returns a reference to an array of PPI::Element objects that match the condition, false (but defined) if no Elements match the condition, or &quot;undef&quot; if you provide a bad condition, or an error occurs during the search process.</p>
<p>In the case of a bad condition, a warning will be emitted as well.</p> <h3>find_first $class | \&amp;wanted</h3>
<p>If the normal &quot;find&quot; method is like a grep, then &quot;find_first&quot; is equivalent to the List::Util &quot;first&quot; function.</p>
<p>Given an element class or a wanted function, it will search depth-first through a tree until it finds something that matches the condition, returning the first Element that it encounters.</p>
<p>See the &quot;find&quot; method for details on the format of the search condition.</p>
<p>Returns the first PPI::Element object that matches the condition, false if nothing matches the condition, or &quot;undef&quot; if given an invalid condition, or an error occurs.</p> <h3>find_any $class | \&amp;wanted</h3>
<p>The &quot;find_any&quot; method is a short-circuiting true/false method that behaves like the normal &quot;find&quot; method, but returns true as soon as it finds any Elements that match the search condition.</p>
<p>See the &quot;find&quot; method for details on the format of the search condition.</p>
<p>Returns true if any Elements that match the condition can be found, false if not, or &quot;undef&quot; if given an invalid condition, or an error occurs.</p> <h3>remove_child $Element</h3>
<p>If passed a PPI::Element object that is a direct child of the Node, the &quot;remove_element&quot; method will remove the &quot;Element&quot; intact, along with any of its children. As such, this method acts essentially as a 'cut' function.</p>
<p>If successful, returns the removed element. Otherwise, returns &quot;undef&quot;.</p> <h3>replace_child $Element, $Replacement</h3>
<p>If successful, returns the replace element. Otherwise, returns &quot;undef&quot;.</p> <h3>prune $class | \&amp;wanted</h3>
<p>The &quot;prune&quot; method is used to strip PPI::Element objects out of a code tree. The argument is the same as for the &quot;find&quot; method, either a class name, or an anonymous subroutine which returns true/false. Any Element that matches the class|wanted will be deleted from the code tree, along with any of its children.</p>
<p>The &quot;prune&quot; method returns the number of &quot;Element&quot; objects that matched and were removed, <b>non-recursively</b>. This might also be zero, so avoid a simple true/false test on the return false of the &quot;prune&quot; method. It returns &quot;undef&quot; on error, which you probably <b>should</b> test for.</p> <h2>TO DO</h2>
<p>- Move as much as possible to PPI::XS</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
