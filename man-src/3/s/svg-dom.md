---
title: "SVG::DOM(3)"
name: "svg-dom"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svg-dom/"
description: "SVG::DOM – A library of DOM (Document Object Model) methods for SVG objects."
---

<p>SVG::DOM – A library of DOM (Document Object Model) methods for SVG objects.</p> <h2>SUMMARY</h2>
<p>SVG::DOM provides a selection of methods for accessing and manipulating SVG elements through DOM-like methods such as getElements, getChildren, getNextSibling and so on.</p> <h2>SYNOPSIS</h2>
<pre><code>    my $svg=SVG-&gt;new(id=&gt;"svg_dom_synopsis", width=&gt;"100", height=&gt;"100");
    my %attributes=$svg-&gt;getAttributes;
    my $group=$svg-&gt;group(id=&gt;"group_1");
    my $name=$group-&gt;getElementName;
    my $id=$group-&gt;getElementID;
    $group-&gt;circle(id=&gt;"circle_1", cx=&gt;20, cy=&gt;20, r=&gt;5, fill=&gt;"red");
    my $rect=$group-&gt;rect(id=&gt;"rect_1", x=&gt;10, y=&gt;10, width=&gt;20, height=&gt;30);
    my $width=$rect-&gt;getAttribute("width");
    my $has_children=$group-&gt;hasChildren();
    my @children=$group-&gt;getChildren();
    my $kid=$group-&gt;getFirstChild();
    do {
        print $kid-&gt;xmlify();
    } while ($kid=$kid-&gt;getNextSibling);
    my @ancestors=$rect-&gt;getParents();
    my $is_ancestor=$group-&gt;isAncestor($rect);
    my $is_descendant=$rect-&gt;isDescendant($svg);
    my @rectangles=$svg-&gt;getElements("rect");
    my $allelements_arrayref=$svg-&gt;getElements();
    $group-&gt;insertBefore($newChild,$rect);
    $group-&gt;insertAfter($newChild,$rect);
    $rect = $group-&gt;replaceChild($newChild,$rect);
    $group-&gt;removeChild($newChild);
    my $newRect = $rect-&gt;cloneNode($deep);
    ...and so on...</code></pre><h2>METHODS</h2> <h3>@elements = $obj-&gt;getElements($element_name)</h3>
<p>Return a list of all elements with the specified name (i.e. type) in the document. If no element name is provided, returns a list of all elements in the document. In scalar context returns an array reference.</p> <h3>@children = $obj-&gt;<b>getChildren()</b></h3>
<p>Return a list of all children defined on the current node, or undef if there are no children. In scalar context returns an array reference.</p>
<p>Alias: <b>getChildElements()</b>, <b>getChildNodes()</b></p> <h3>@children = $obj-&gt;<b>hasChildren()</b></h3>
<p>Return 1 if the current node has children, or 0 if there are no children.</p>
<p>Alias: hasChildElements, <b>hasChildNodes()</b></p> <h3>$ref = $obj-&gt;<b>getFirstChild()</b></h3>
<p>Return the first child element of the current node, or undef if there are no children.</p> <h3>$ref = $obj-&gt;<b>getLastChild()</b></h3>
<p>Return the last child element of the current node, or undef if there are no children.</p> <h3>$ref = $obj-&gt;<b>getSiblings()</b></h3>
<p>Return a list of all children defined on the parent node, containing the current node.</p> <h3>$ref = $obj-&gt;<b>getNextSibling()</b></h3>
<p>Return the next child element of the parent node, or undef if this is the last child.</p> <h3>$ref = $obj-&gt;<b>getPreviousSibling()</b></h3>
<p>Return the previous child element of the parent node, or undef if this is the first child.</p> <h3>$index = $obj-&gt;<b>getChildIndex()</b></h3>
<p>Return the place of this element in the parent node's list of children, starting from 0.</p> <h3>$element = $obj-&gt;getChildAtIndex($index)</h3>
<p>Returns the child element at the specified index in the parent node's list of children.</p> <h3>$ref = $obj-&gt;<b>getParentElement()</b></h3>
<p>Return the parent of the current node.</p>
<p>Alias: <b>getParent()</b></p> <h3>@refs = $obj-&gt;<b>getParentElements()</b></h3>
<p>Return a list of the parents of the current node, starting from the immediate parent. The last member of the list should be the document element.</p>
<p>Alias: <b>getParents()</b></p> <h3>$name = $obj-&gt;<b>getElementName()</b></h3>
<p>Return a string containing the name (i.e. the type, not the ID) of an element.</p>
<p>Alias: <b>getType()</b>, <b>getTagName()</b>, <b>getNodeName()</b></p> <h3>$ref = $svg-&gt;getElementByID($id)</h3>
<p>Alias: <b>getElementbyID()</b></p>
<p>Return a reference to the element which has ID $id, or undef if no element with this ID exists.</p> <h3>$id = $obj-&gt;<b>getElementID()</b></h3>
<p>Return a string containing the ID of the current node, or undef if it has no ID.</p> <h3>$ref = $obj-&gt;<b>getAttributes()</b></h3>
<p>Return a hash reference of attribute names and values for the current node.</p> <h3>$value = $obj-&gt;getAttribute($name);</h3>
<p>Return the string value attribute value for an attribute of name $name.</p> <h3>$ref = $obj-&gt;setAttributes({name1=&gt;$value1,name2=&gt;undef,name3=&gt;$value3})</h3>
<p>Set a set of attributes. If $value is undef, deletes the attribute.</p> <h3>$value = $obj-&gt;setAttribute($name,$value);</h3>
<p>Set attribute $name to $value. If $value is undef, deletes the attribute.</p> <h3>$cdata = $obj-&gt;<b>getCDATA()</b></h3>
<p>Return the canonical data (i.e. textual content) of the current node.</p>
<p>Alias: <b>getCdata()</b>, <b>getData()</b></p> <h3>$boolean = $obj-&gt;isAncestor($element)</h3>
<p>Returns 1 if the current node is an ancestor of the specified element, otherwise 0.</p> <h3>$boolean = $obj-&gt;isDescendant($element)</h3>
<p>Returns 1 if the current node is a descendant of the specified element, otherwise 0.</p> <h3>$boolean = $obj-&gt;insertBefore( $element, $child );</h3>
<p>Returns 1 if $element was successfully inserted before $child in $obj</p> <h3>$boolean = $obj-&gt;insertAfter( $element, $child );</h3>
<p>Returns 1 if $element was successfully inserted after $child in $obj</p> <h3>$boolean = $obj-&gt;insertSiblingBefore( $element );</h3>
<p>Returns 1 if $element was successfully inserted before $obj</p> <h3>$boolean = $obj-&gt;insertSiblingAfter( $element );</h3>
<p>Returns 1 if $element was successfully inserted after $obj</p> <h3>$element = $obj-&gt;replaceChild( $element, $child );</h3>
<p>Returns $child if $element successfully replaced $child in $obj</p> <h3>$element = $obj-&gt;removeChild( $child );</h3>
<p>Returns $child if it was removed successfully from $obj</p> <h3>$element = $obj-&gt;cloneNode( $deep );</h3>
<p>Returns a new $element clone of $obj, without parents or children. If deep is set to 1, all children are included recursively.</p> <h2>AUTHOR</h2>
<p>Ronan Oger, ronan@roitsystems.com Martin Owens, doctormo@postmaster.co.uk</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), SVG, SVG::XML, SVG::Element, SVG::Parser</p>
<p>&lt;http://www.w3c.org/Graphics/SVG/&gt; SVG at the W3C</p>
