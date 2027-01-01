---
title: "PPIx::Regexp::Node(3)"
name: "ppix-regexp-node"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-regexp-node/"
description: "PPIx::Regexp::Node – Represent a container"
---

<p>PPIx::Regexp::Node – Represent a container</p> <h2>SYNOPSIS</h2>
<pre><code> use PPIx::Regexp::Dumper;
 PPIx::Regexp::Dumper-&gt;new( 'qr{(foo)}' )-&gt;print();</code></pre><h2>INHERITANCE</h2>
<p>&quot;PPIx::Regexp::Node&quot; is a PPIx::Regexp::Element.</p>
<p>&quot;PPIx::Regexp::Node&quot; is the parent of PPIx::Regexp, PPIx::Regexp::Node::Range and PPIx::Regexp::Structure.</p> <h2>DESCRIPTION</h2>
<p>This class represents a structural element that contains other classes. It is an abstract class, not instantiated by the lexer.</p> <h2>METHODS</h2>
<p>This class provides the following public methods. Methods not documented here are private, and unsupported in the sense that the author reserves the right to change or remove them without notice.</p> <h3>child</h3>
<pre> my $kid = $node-&gt;child( 0 );
</pre>
<p>This method returns the child at the given index. The indices start from zero, and negative indices are from the end of the list, so that &quot;$node-&gt;child( -1 )&quot; returns the last child of the node.</p> <h3>children</h3>
<p>This method returns the children of the Node. If called in scalar context it returns the number of children.</p> <h3>contains</h3>
<pre> print $node-&gt;contains( $elem ) ? &quot;yes\n&quot; : &quot;no\n&quot;;
</pre>
<p>This method returns true if the given element is contained in the node, or false otherwise.</p> <h3>elements</h3>
<p>This method returns the elements in the Node. For a &quot;PPIx::Regexp::Node&quot; proper, it is the same as children().</p> <h3>find</h3>
<pre> my $rslt = $node-&gt;find( 'PPIx::Regexp::Token::Literal' );
 my $rslt = $node-&gt;find( 'Token::Literal' );
 my $rslt = $node-&gt;find( sub {
     return $_[1]-&gt;isa( 'PPIx::Regexp::Token::Literal' )
         &amp;&amp; $_[1]-&gt;ordinal &lt; ord(' ');
     } );
</pre>
<p>This method finds things.</p>
<p>If given a string as argument, it is assumed to be a class name (possibly without the leading 'PPIx::Regexp::'), and all elements of the given class are found.</p>
<p>If given a code reference, that code reference is called once for each element, and passed $self and the element. The code should return true to accept the element, false to reject it, and ( for subclasses of &quot;PPIx::Regexp::Node&quot;) &quot;undef&quot; to prevent recursion into the node. If the code throws an exception, you get nothing back from this method.</p>
<p>Either way, the return is a reference to the list of things found, a false (but defined) value if nothing was found, or &quot;undef&quot; if an error occurred.</p> <h3>find_parents</h3>
<pre> my $rslt = $node-&gt;find_parents( sub {
     return $_[1]-&gt;isa( 'PPIx::Regexp::Token::Operator' )
         &amp;&amp; $_[1]-&gt;content() eq '|';
     } );
</pre>
<p>This convenience method takes the same arguments as &quot;find&quot;, but instead of the found objects themselves returns their parents. No parent will appear more than once in the output.</p>
<p>This method returns a reference to the array of parents if any were found. If no parents were found the return is false but defined. If an error occurred the return is &quot;undef&quot;.</p> <h3>find_first</h3>
<p>This method has the same arguments as &quot;find&quot;, but returns either a reference to the first element found, a false (but defined) value if no elements were found, or &quot;undef&quot; if an error occurred.</p> <h3>first_element</h3>
<p>This method returns the first element in the node.</p> <h3>first_token</h3>
<p>This method returns the first token in the node. If there is none, it returns nothing.</p> <h3>last_element</h3>
<p>This method returns the last element in the node.</p> <h3>last_token</h3>
<p>This method returns the last token in the node. If there is none, it returns nothing.</p> <h3>is_matcher</h3>
<p>This method returns a true value if any of the node's children does. Otherwise it returns &quot;undef&quot; if any of the node's children does. Otherwise it returns a false (but defined) value.</p> <h3>perl_version_introduced</h3>
<p>This method returns the maximum value of &quot;perl_version_introduced&quot; returned by any of its elements. In other words, it returns the minimum version of Perl under which this node is valid. If there are no elements, 5.000 is returned, since that is the minimum value of Perl supported by this package.</p> <h3>perl_version_removed</h3>
<p>This method returns the minimum defined value of &quot;perl_version_removed&quot; returned by any of the node's elements. In other words, it returns the lowest version of Perl in which this node is &quot;not&quot; valid. If there are no elements, or if no element has a defined &quot;perl_version_removed&quot;, &quot;undef&quot; is returned.</p> <h3>schild</h3>
<p>This method returns the significant child at the given index; that is, &quot;$node-&gt;schild(0)&quot; returns the first significant child, &quot;$node-&gt;schild(1)&quot; returns the second significant child, and so on. Negative indices count from the end.</p> <h3>schildren</h3>
<p>This method returns the significant children of the Node. If called in scalar context it returns the number of significant children.</p> <h2>SUPPORT</h2>
<p>Support is by the author. Please file bug reports at &lt;https://github.com/trwyant/perl-PPIx-Regexp/issues&gt; or in electronic mail to the author.</p> <h2>AUTHOR</h2>
<p>Thomas R. Wyant, III <i>harryfmudd at comcast dot net</i></p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2023, 2025-2026 by Thomas R. Wyant, III</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl 5.10.0. For more details, see the full text of the licenses in the directory LICENSES.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
