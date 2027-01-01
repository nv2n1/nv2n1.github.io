---
title: "PPI::Element(3)"
name: "ppi-element"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-element/"
description: "PPI::Element – The abstract Element class, a base for all source objects"
---

<p>PPI::Element – The abstract Element class, a base for all source objects</p> <h2>INHERITANCE</h2>
<pre>  PPI::Element is the root of the PDOM tree
</pre> <h2>DESCRIPTION</h2>
<p>The abstract &quot;PPI::Element&quot; serves as a base class for all source-related objects, from a single whitespace token to an entire document. It provides a basic set of methods to provide a common interface and basic implementations.</p> <h2>METHODS</h2> <h3>significant</h3>
<p>Because we treat whitespace and other non-code items as Tokens (in order to be able to &quot;round trip&quot; the PPI::Document back to a file) the &quot;significant&quot; method allows us to distinguish between tokens that form a part of the code, and tokens that aren't significant, such as whitespace, POD, or the portion of a file after (and including) the &quot;__END__&quot; token.</p>
<p>Returns true if the Element is significant, or false it not.</p> <h3>class</h3>
<p>The &quot;class&quot; method is provided as a convenience, and really does nothing more than returning ref($self). However, some people have found that they appreciate the laziness of &quot;$Foo-&gt;class eq 'whatever'&quot;, so I have caved to popular demand and included it.</p>
<p>Returns the class of the Element as a string</p> <h3>tokens</h3>
<p>The &quot;tokens&quot; method returns a list of PPI::Token objects for the Element, essentially getting back that part of the document as if it had not been lexed.</p>
<p>This also means there are no Statements and no Structures in the list, just the Token classes.</p> <h3>content</h3>
<p>For <b>any</b> &quot;PPI::Element&quot;, the &quot;content&quot; method will reconstitute the base code for it as a single string. This method is also the method used for overloading stringification. When an Element is used in a double-quoted string for example, this is the method that is called.</p>
<p><b>WARNING:</b></p>
<p>You should be aware that because of the way that here-docs are handled, any here-doc content is not included in &quot;content&quot;, and as such you should <b>not</b> eval or execute the result if it contains any PPI::Token::HereDoc.</p>
<p>The PPI::Document method &quot;serialize&quot; should be used to stringify a PDOM document into something that can be executed as expected.</p>
<p>Returns the basic code as a string (excluding here-doc content).</p> <h3>parent</h3>
<p>Elements themselves are not intended to contain other Elements, that is left to the PPI::Node abstract class, a subclass of &quot;PPI::Element&quot;. However, all Elements can be contained <b>within</b> a parent Node.</p>
<p>If an Element is within a parent Node, the &quot;parent&quot; method returns the Node.</p> <h3>descendant_of $element</h3>
<p>Answers whether a &quot;PPI::Element&quot; is contained within another one.</p>
<p>&quot;PPI::Element&quot;s are considered to be descendants of themselves.</p> <h3>ancestor_of $element</h3>
<p>Answers whether a &quot;PPI::Element&quot; is contains another one.</p>
<p>&quot;PPI::Element&quot;s are considered to be ancestors of themselves.</p> <h3>statement</h3>
<p>For a &quot;PPI::Element&quot; that is contained (at some depth) within a PPI::Statement, the &quot;statement&quot; method will return the first parent Statement object lexically 'above' the Element.</p>
<p>Returns a PPI::Statement object, which may be the same Element if the Element is itself a PPI::Statement object.</p>
<p>Returns false if the Element is not within a Statement and is not itself a Statement.</p> <h3>top</h3>
<p>For a &quot;PPI::Element&quot; that is contained within a PDOM tree, the &quot;top&quot; method will return the top-level Node in the tree. Most of the time this should be a PPI::Document object, however this will not always be so. For example, if a subroutine has been removed from its Document, to be moved to another Document.</p>
<p>Returns the top-most PDOM object, which may be the same Element, if it is not within any parent PDOM object.</p> <h3>document</h3>
<p>For an Element that is contained within a PPI::Document object, the &quot;document&quot; method will return the top-level Document for the Element.</p>
<p>Returns the PPI::Document for this Element, or false if the Element is not contained within a Document.</p> <h3>next_sibling</h3>
<p>All PPI::Node objects (specifically, our parent Node) contain a number of &quot;PPI::Element&quot; objects. The &quot;next_sibling&quot; method returns the &quot;PPI::Element&quot; immediately after the current one, or false if there is no next sibling.</p> <h3>snext_sibling</h3>
<p>As per the other 's' methods, the &quot;snext_sibling&quot; method returns the next <b>significant</b> sibling of the &quot;PPI::Element&quot; object.</p>
<p>Returns a &quot;PPI::Element&quot; object, or false if there is no 'next' significant sibling.</p> <h3>previous_sibling</h3>
<p>All PPI::Node objects (specifically, our parent Node) contain a number of &quot;PPI::Element&quot; objects. The &quot;previous_sibling&quot; method returns the Element immediately before the current one, or false if there is no 'previous' &quot;PPI::Element&quot; object.</p> <h3>sprevious_sibling</h3>
<p>As per the other 's' methods, the &quot;sprevious_sibling&quot; method returns the previous <b>significant</b> sibling of the &quot;PPI::Element&quot; object.</p>
<p>Returns a &quot;PPI::Element&quot; object, or false if there is no 'previous' significant sibling.</p> <h3>first_token</h3>
<p>As a support method for higher-order algorithms that deal specifically with tokens and actual Perl content, the &quot;first_token&quot; method finds the first PPI::Token object within or equal to this one.</p>
<p>That is, if called on a PPI::Node subclass, it will descend until it finds a PPI::Token. If called on a PPI::Token object, it will return the same object.</p>
<p>Returns a PPI::Token object, or dies on error (which should be extremely rare and only occur if an illegal empty PPI::Statement exists below the current Element somewhere.)</p> <h3>last_token</h3>
<p>As a support method for higher-order algorithms that deal specifically with tokens and actual Perl content, the &quot;last_token&quot; method finds the last PPI::Token object within or equal to this one.</p>
<p>That is, if called on a PPI::Node subclass, it will descend until it finds a PPI::Token. If called on a PPI::Token object, it will return the itself.</p>
<p>Returns a PPI::Token object, or dies on error (which should be extremely rare and only occur if an illegal empty PPI::Statement exists below the current Element somewhere.)</p> <h3>next_token</h3>
<p>As a support method for higher-order algorithms that deal specifically with tokens and actual Perl content, the &quot;next_token&quot; method finds the PPI::Token object that is immediately after the current Element, even if it is not within the same parent PPI::Node as the one for which the method is being called.</p>
<p>Note that this is <b>not</b> defined as a PPI::Token-specific method, because it can be useful to find the next token that is after, say, a PPI::Statement, although obviously it would be useless to want the next token after a PPI::Document.</p>
<p>Returns a PPI::Token object, or false if there are no more tokens after the Element.</p> <h3>previous_token</h3>
<p>As a support method for higher-order algorithms that deal specifically with tokens and actual Perl content, the &quot;previous_token&quot; method finds the PPI::Token object that is immediately before the current Element, even if it is not within the same parent PPI::Node as this one.</p>
<p>Note that this is not defined as a PPI::Token-only method, because it can be useful to find the token is before, say, a PPI::Statement, although obviously it would be useless to want the next token before a PPI::Document.</p>
<p>Returns a PPI::Token object, or false if there are no more tokens before the &quot;Element&quot;.</p> <h3>presumed_features</h3>
<p>Returns a hash that indicates which features appear to be active for the given element.</p> <h3>clone</h3>
<p>As per the Clone module, the &quot;clone&quot; method makes a perfect copy of an Element object. In the generic case, the implementation is done using the Clone module's mechanism itself. In higher-order cases, such as for Nodes, there is more work involved to keep the parent-child links intact.</p> <h3>insert_before @Elements</h3>
<p>The &quot;insert_before&quot; method allows you to insert lexical perl content, in the form of &quot;PPI::Element&quot; objects, before the calling &quot;Element&quot;. You need to be very careful when modifying perl code, as it's easy to break things.</p>
<p>In its initial incarnation, this method allows you to insert a single Element, and will perform some basic checking to prevent you inserting something that would be structurally wrong (in PDOM terms).</p>
<p>In future, this method may be enhanced to allow the insertion of multiple Elements, inline-parsed code strings or PPI::Document::Fragment objects.</p>
<p>Returns true if the Element was inserted, false if it can not be inserted, or &quot;undef&quot; if you do not provide a &quot;PPI::Element&quot; object as a parameter.</p> <h3>insert_after @Elements</h3>
<p>The &quot;insert_after&quot; method allows you to insert lexical perl content, in the form of &quot;PPI::Element&quot; objects, after the calling &quot;Element&quot;. You need to be very careful when modifying perl code, as it's easy to break things.</p>
<p>In its initial incarnation, this method allows you to insert a single Element, and will perform some basic checking to prevent you inserting something that would be structurally wrong (in PDOM terms).</p>
<p>In future, this method may be enhanced to allow the insertion of multiple Elements, inline-parsed code strings or PPI::Document::Fragment objects.</p>
<p>Returns true if the Element was inserted, false if it can not be inserted, or &quot;undef&quot; if you do not provide a &quot;PPI::Element&quot; object as a parameter.</p> <h3>remove</h3>
<p>For a given &quot;PPI::Element&quot;, the &quot;remove&quot; method will remove it from its parent <b>intact</b>, along with all of its children.</p>
<p>Returns the &quot;Element&quot; itself as a convenience, or &quot;undef&quot; if an error occurs while trying to remove the &quot;Element&quot;.</p> <h3>delete</h3>
<p>For a given &quot;PPI::Element&quot;, the &quot;delete&quot; method will remove it from its parent, immediately deleting the &quot;Element&quot; and all of its children (if it has any).</p>
<p>Returns true if the &quot;Element&quot; was successfully deleted, or &quot;undef&quot; if an error occurs while trying to remove the &quot;Element&quot;.</p> <h3>replace $Element</h3>
<p>Although some higher level class support more exotic forms of replace, at the basic level the &quot;replace&quot; method takes a single &quot;Element&quot; as an argument and replaces the current &quot;Element&quot; with it.</p>
<p>To prevent accidental damage to code, in this initial implementation the replacement element <b>must</b> be of the same class (or a subclass) as the one being replaced.</p>
<p>If successful, returns the replace element. Otherwise, returns &quot;undef&quot;.</p> <h3>location</h3>
<p>If the Element exists within a PPI::Document that has indexed the Element locations using &quot;PPI::Document::index_locations&quot;, the &quot;location&quot; method will return the location of the first character of the Element within the Document.</p>
<p>Returns the location as a reference to a five-element array in the form &quot;[ $line, $rowchar, $col, $logical_line, $logical_file_name ]&quot;. The values are in a human format, with the first character of the file located at &quot;[ 1, 1, 1, ?, 'something' ]&quot;.</p>
<p>The second and third numbers are similar, except that the second is the literal horizontal character, and the third is the visual column, taking into account tabbing (see &quot;tab_width [ $width ]&quot; in PPI::Document).</p>
<p>The fourth number is the line number, taking into account any &quot;#line&quot; directives. The fifth element is the name of the file that the element was found in, if available, taking into account any &quot;#line&quot; directives.</p>
<p>Returns &quot;undef&quot; on error, or if the PPI::Document object has not been indexed.</p> <h3>line_number</h3>
<p>If the Element exists within a PPI::Document that has indexed the Element locations using &quot;PPI::Document::index_locations&quot;, the &quot;line_number&quot; method will return the line number of the first character of the Element within the Document.</p>
<p>Returns &quot;undef&quot; on error, or if the PPI::Document object has not been indexed.</p> <h3>column_number</h3>
<p>If the Element exists within a PPI::Document that has indexed the Element locations using &quot;PPI::Document::index_locations&quot;, the &quot;column_number&quot; method will return the column number of the first character of the Element within the Document.</p>
<p>Returns &quot;undef&quot; on error, or if the PPI::Document object has not been indexed.</p> <h3>visual_column_number</h3>
<p>If the Element exists within a PPI::Document that has indexed the Element locations using &quot;PPI::Document::index_locations&quot;, the &quot;visual_column_number&quot; method will return the visual column number of the first character of the Element within the Document, according to the value of &quot;tab_width [ $width ]&quot; in PPI::Document.</p>
<p>Returns &quot;undef&quot; on error, or if the PPI::Document object has not been indexed.</p> <h3>logical_line_number</h3>
<p>If the Element exists within a PPI::Document that has indexed the Element locations using &quot;PPI::Document::index_locations&quot;, the &quot;logical_line_number&quot; method will return the line number of the first character of the Element within the Document, taking into account any &quot;#line&quot; directives.</p>
<p>Returns &quot;undef&quot; on error, or if the PPI::Document object has not been indexed.</p> <h3>logical_filename</h3>
<p>If the Element exists within a PPI::Document that has indexed the Element locations using &quot;PPI::Document::index_locations&quot;, the &quot;logical_filename&quot; method will return the logical file name containing the first character of the Element within the Document, taking into account any &quot;#line&quot; directives.</p>
<p>Returns &quot;undef&quot; on error, or if the PPI::Document object has not been indexed.</p> <h2>TO DO</h2>
<p>It would be nice if &quot;location&quot; could be used in an ad-hoc manner. That is, if called on an Element within a Document that has not been indexed, it will do a one-off calculation to find the location. It might be very painful if someone started using it a lot, without remembering to index the document, but it would be handy for things that are only likely to use it once, such as error handlers.</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
