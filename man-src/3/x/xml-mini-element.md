---
title: "XML::Mini::Element(3)"
name: "xml-mini-element"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-mini-element/"
description: "XML::Mini::Element – Perl implementation of the XML::Mini Element API."
---

<p>XML::Mini::Element – Perl implementation of the XML::Mini Element API.</p> <h2>SYNOPSIS</h2>
<pre><code>        use XML::Mini::Document;
        
        my $xmlDoc = XML::Mini::Document-&gt;new();
        
        # Fetch the ROOT element for the document
        # (an instance of XML::Mini::Element)
        my $xmlElement = $xmlDoc-&gt;getRoot();
        
        # Create an &lt;?xml?&gt; tag
        my $xmlHeader = $xmlElement-&gt;header('xml');
        
        # add the version to get &lt;?xml version="1.0"?&gt;
        $xmlHeader-&gt;attribute('version', '1.0');
        
        # Create a sub element
        my $newChild = $xmlElement-&gt;createChild('mychild');
        
        $newChild-&gt;text('hello mommy');
        
        
        # Create an orphan element
        
        my $orphan = $xmlDoc-&gt;createElement('annie');
        
        $orphan-&gt;attribute('hair', '#ff0000');
        $orphan-&gt;text('tomorrow, tomorrow');
        
        # Adopt the orphan
        $newChild-&gt;appendChild($orphan);
        
        
        # ...
        # add a child element to the front of the list 
        $xmlElement-&gt;prependChild($otherElement);
        
        print $xmlDoc-&gt;toString();</code></pre><p>The code above would output:</p><p>&lt;?xml version="1.0" ?&gt; &lt;mychild&gt; hello mommy &lt;annie hair="#ff0000"&gt; tomorrow, tomorrow &lt;/annie&gt; &lt;/mychild&gt;</p><h2>DESCRIPTION</h2>
<p>Although the main handle to the xml document is the XML::Mini::Document object, much of the functionality and manipulation involves interaction with Element objects.</p>
<p>A Element has:</p>

<pre> - a name
 - a list of 0 or more attributes (which have a name and a value)
 - a list of 0 or more children (Element or XML::MiniNode objects)
 - a parent (optional, only if MINIXML_AUTOSETPARENT &gt; 0)
</pre> <h3>new NAME</h3>
<p>Creates a new instance of XML::Mini::Element, with name NAME</p> <h3>name [NEWNAME]</h3>
<p>If a NEWNAME string is passed, the Element's name is set to NEWNAME.</p>
<p>Returns the element's name.</p> <h3>attribute NAME [SETTO [SETTOALT]]</h3>
<p>The <b>attribute()</b> method is used to get and set the Element's attributes (ie the name/value pairs contained within the tag, &lt;tagname attrib1=&quot;value1&quot; attrib2=&quot;value2&quot;&gt;)</p>
<p>If SETTO is passed, the attribute's value is set to SETTO.</p>
<p>If the optional SETTOALT is passed and SETTO is false, the attribute's value is set to SETTOALT. This is useful in cases when you wish to set the attribute to a default value if no SETTO is present, eg $myelement-&gt;attribute('href', $theHref, 'http://psychogenic.com') will default to 'http://psychogenic.com'.</p>
<p>Returns the value associated with attribute NAME.</p> <h3>text [SETTO [SETTOALT]]</h3>
<p>The <b>text()</b> method is used to get or append text data to this element (it is appended to the child list as a new XML::MiniNode object).</p>
<p>If SETTO is passed, a new node is created, filled with SETTO and appended to the list of this element's children.</p>
<p>If the optional SETTOALT is passed and SETTO is false, the new node's value is set to SETTOALT. See the <b>attribute()</b> method for an example use.</p>
<p>Returns a string composed of all child XML::MiniNodes' contents.</p>
<p>Note: all the children XML::MiniNodes' contents - including numeric nodes are included in the return string.</p> <h3>numeric [SETTO [SETTOALT]]</h3>
<p>The <b>numeric()</b> method is used to get or append numeric data to this element (it is appended to the child list as a XML::MiniNode object).</p>
<p>If SETTO is passed, a new node is created, filled with SETTO and appended to the list of this element's children.</p>
<p>If the optional SETTOALT is passed and SETTO is false, the new node's value is set to SETTOALT. See the <b>attribute()</b> method for an example use.</p>
<p>Returns a space separated string composed all child XML::MiniNodes' numeric contents.</p>
<p>Note: ONLY numerical contents are included from the list of child XML::MiniNodes.</p> <h3>header NAME</h3>
<p>The <b>header()</b> method allows you to add a new XML::Mini::Element::Header to this element's list of children.</p>
<p>Headers return a &lt;? NAME ?&gt; string for the element's <b>toString()</b> method. Attributes may be set using <b>attribute()</b>, to create headers like &lt;?xml-stylesheet href=&quot;doc.xsl&quot; type=&quot;text/xsl&quot;?&gt;</p>
<p>Valid XML documents must have at least an 'xml' header, like: &lt;?xml version=&quot;1.0&quot; ?&gt;</p>
<p>Here's how you could begin creating an XML document:</p>

<pre>        my $miniXMLDoc =  XML::Mini::Document-&gt;new();
        my $xmlRootNode = $miniXMLDoc-&gt;getRoot();
        my $xmlHeader = $xmlRootNode-&gt;header('xml');
        $xmlHeader-&gt;attribute('version', '1.0');
</pre>
<p>This method was added in version 1.25.</p> <h3>comment CONTENTS</h3>
<p>The <b>comment()</b> method allows you to add a new XML::Mini::Element::Comment to this element's list of children.</p>
<p>Comments will return a &lt;!-- CONTENTS --&gt; string when the element's <b>toString()</b> method is called.</p>
<p>Returns a reference to the newly appended XML::Mini::Element::Comment</p> <h3>docType DEFINITION</h3>
<p>Append a new &lt;!DOCTYPE DEFINITION [ ...]&gt; element as a child of this element.</p>
<p>Returns the appended DOCTYPE element. You will normally use the returned element to add ENTITY elements, like</p>

<pre> my $newDocType = $xmlRoot-&gt;docType('spec SYSTEM &quot;spec.dtd&quot;');
 $newDocType-&gt;entity('doc.audience', 'public review and discussion');
</pre> <h3>entity NAME VALUE</h3>
<p>Append a new &lt;!ENTITY NAME &quot;VALUE&quot;&gt; element as a child of this element.</p>
<p>Returns the appended ENTITY element.</p> <h3>cdata CONTENTS</h3>
<p>Append a new &lt;![CDATA[ CONTENTS ]]&gt; element as a child of this element. Returns the appended CDATA element.</p> <h3>getValue</h3>
<p>Returns a string containing the value of all the element's child XML::MiniNodes (and all the XML::MiniNodes contained within it's child Elements, recursively).</p> <h3>getElement NAME [POSITION]</h3>
<p>Searches the element and it's children for an element with name NAME.</p>
<p>Returns a reference to the first Element with name NAME, if found, NULL otherwise.</p>
<p>NOTE: The search is performed like this, returning the first 	 element that matches:</p>

<pre> - Check this element's immediate children (in order) for a match.
 - Ask each immediate child (in order) to Element::getElement()
  (each child will then proceed similarly, checking all it's immediate
  children in order and then asking them to getElement())
</pre>
<p>If a numeric POSITION parameter is passed, <b>getElement()</b> will return the POSITIONth element of name NAME (starting at 1). Thus, on document</p>

<pre>  &lt;?xml version=&quot;1.0&quot;?&gt;
  &lt;people&gt;
   &lt;person&gt;
    bob
   &lt;/person&gt;
   &lt;person&gt;
    jane
   &lt;/person&gt;
   &lt;person&gt;
    ralph
   &lt;/person&gt;
  &lt;/people&gt;
</pre>
<p>$people-&gt;getElement('person') will return the element containing the text node 'bob', while $people-&gt;getElement('person', 3) will return the element containing the text 'ralph'.</p> <h3>getElementByPath PATH [POSITIONSARRAY]</h3>
<p>Attempts to return a reference to the (first) element at PATH where PATH is the path in the structure (relative to this element) to the requested element.</p>
<p>For example, in the document represented by:</p>

<pre>         &lt;partRateRequest&gt;
          &lt;vendor&gt;
           &lt;accessid user=&quot;myusername&quot; password=&quot;mypassword&quot; /&gt;
          &lt;/vendor&gt;
          &lt;partList&gt;
           &lt;partNum&gt;
            DA42
           &lt;/partNum&gt;
           &lt;partNum&gt;
            D99983FFF
           &lt;/partNum&gt;
           &lt;partNum&gt;
            ss-839uent
           &lt;/partNum&gt;
          &lt;/partList&gt;
         &lt;/partRateRequest&gt;
        $partRate = $xmlDocument-&gt;getElement('partRateRequest');
        $accessid = $partRate-&gt;getElementByPath('vendor/accessid');
</pre>
<p>Will return what you expect (the accessid element with attributes user = &quot;myusername&quot; and password = &quot;mypassword&quot;).</p>
<p>BUT be careful: 	$accessid = $partRate-&gt;getElementByPath('partList/partNum');</p>
<p>will return the partNum element with the value &quot;DA42&quot;. To access other partNum elements you must either use the POSITIONSARRAY or the <b>getAllChildren()</b> method on the partRateRequest element.</p>
<p>POSITIONSARRAY functions like the POSITION parameter to <b>getElement()</b>, but instead of specifying the position of a single element, you must indicate the position of all elements in the path. Therefore, to get the third part number element, you would use</p>

<pre>        my $thirdPart = $xmlDocument-&gt;getElementByPath('partRateRequest/partList/partNum', 1, 1, 3);
</pre>
<p>The additional 1,1,3 parameters indicate that you wish to retrieve the 1st partRateRequest element in the document, the 1st partList child of partRateRequest and the 3rd partNum child of the partList element (in this instance, the partNum element that contains 'ss-839uent').</p>
<p>Returns the Element reference if found, NULL otherwise.</p> <h3>getAllChildren [NAME]</h3>
<p>Returns a reference to an array of all this element's Element children</p>
<p>Note: although the Element may contain XML::MiniNodes as children, these are not part of the returned list.</p> <h3>createChild ELEMENTNAME [VALUE]</h3>
<p>Creates a new Element instance and appends it to the list of this element's children. The new child element's name is set to ELEMENTNAME.</p>
<p>If the optional VALUE (string or numeric) parameter is passed, the new element's text/numeric content will be set using VALUE.</p>
<p>Returns a reference to the new child element</p> <h3>appendChild CHILDELEMENT</h3>
<p>appendChild is used to append an existing Element object to this element's list.</p>
<p>Returns a reference to the appended child element.</p>
<p>NOTE: Be careful not to create loops in the hierarchy, eg</p>

<pre> $parent-&gt;appendChild($child);
 $child-&gt;appendChild($subChild);
 $subChild-&gt;appendChild($parent);
</pre>
<p>If you want to be sure to avoid loops, set the MINIXML_AVOIDLOOPS define to 1 or use the <b>avoidLoops()</b> method (will apply to all children added with <b>createChild()</b>)</p> <h3>prependChild CHILDELEMENT</h3>
<p>prependChild is used to add an existing Element object to this element's list. The added CHILDELEMENT will be prepended to the list, thus it will appear first in the XML output.</p>
<p>Returns a reference to the prepended child element.</p>
<p>See the note about creating loops in the above <b>appendChild()</b> description.</p> <h3>insertChild CHILDELEMENT INDEX</h3>
<p>Inserts the child element at a specific location in this elements list of children.</p>
<p>If INDEX is larger than <b>numChildren()</b>, the CHILDELEMENT will be added to the end of the list (same as <b>appendChild()</b> ).</p>
<p>Returns the inserted child element.</p> <h3>removeChild CHILDELEMENT</h3>
<p>Removes the element CHILDELEMENT from the list of this element's children, if it is found within this list.</p>
<p>Returns the child element that was removed, else undef.</p> <h3>removeAllChildren</h3>
<p>Clears the element's list of child elements. Returns an array ref of child elements that were removed.</p> <h3>remove</h3>
<p>Removes this element from it's parent's list of children. The parent must be set for the element for this method to work - this can be done manually using the <b>parent()</b> method or automatically if $XML::Mini::AutoSetParent is true (set to false by default).</p> <h3>parent NEWPARENT</h3>
<p>The <b>parent()</b> method is used to get/set the element's parent.</p>
<p>If the NEWPARENT parameter is passed, sets the parent to NEWPARENT (NEWPARENT must be an instance of Element)</p>
<p>Returns a reference to the parent Element if set, NULL otherwise.</p>
<p>Note: This method is mainly used internally and you wouldn't normally need to use it. It get's called on element appends when $XML::Mini::AutoSetParent or $XML::Mini::AvoidLoops or <b>avoidLoops()</b> &gt; 0</p> <h3>avoidLoops SETTO</h3>
<p>The <b>avoidLoops()</b> method is used to get or set the avoidLoops flag for this element.</p>
<p>When avoidLoops is true, children with parents already set can NOT be appended to any other elements. This is overkill but it is a quick and easy way to avoid infinite loops in the heirarchy.</p>
<p>The avoidLoops default behavior is configured with the $XML::Mini::AvoidLoops variable but can be set on individual elements (and automagically all the element's children) with the <b>avoidLoops()</b> method.</p>
<p>Returns the current value of the avoidLoops flag for the element.</p> <h3>toString [SPACEOFFSET]</h3>
<p>toString returns an XML string based on the element's attributes, and content (recursively doing the same for all children)</p>
<p>The optional SPACEOFFSET parameter sets the number of spaces to use after newlines for elements at this level (adding 1 space per level in depth). SPACEOFFSET defaults to 0.</p>
<p>If SPACEOFFSET is passed as $XML::Mini::NoWhiteSpaces no \n or whitespaces will be inserted in the xml string (ie it will all be on a single line with no spaces between the tags.</p>
<p>Returns the XML string.</p> <h3>createNode NODEVALUE</h3>
<p>Private (?)</p>
<p>Creates a new XML::MiniNode instance and appends it to the list of this element's children. The new child node's value is set to NODEVALUE.</p>
<p>Returns a reference to the new child node.</p>
<p>Note: You don't need to use this method normally - it is used internally when appending <b>text()</b> and such data.</p> <h3>appendNode CHILDNODE</h3>
<p>appendNode is used to append an existing XML::MiniNode object to this element's list.</p>
<p>Returns a reference to the appended child node.</p>
<p>Note: You don't need to use this method normally - it is used internally when appending <b>text()</b> and such data.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2002-2008 Patrick Deegan, Psychogenic Inc.</p>
<p>Programs that use this code are bound to the terms and conditions of the GNU GPL (see the LICENSE file). If you wish to include these modules in non-GPL code, you need prior written authorisation from the authors.</p>
<p>This library is released under the terms of the GNU GPL version 3, making it available only for free programs (&quot;free&quot; here being used in the sense of the GPL, see http://www.gnu.org for more details). Anyone wishing to use this library within a proprietary or otherwise non-GPLed program MUST contact psychogenic.com to acquire a distinct license for their application. This approach encourages the use of free software while allowing for proprietary solutions that support further development.</p> <h3>LICENSE</h3>
<pre>    XML::Mini::Element module, part of the XML::Mini XML parser/generator package.
    Copyright (C) 2002-2008 Patrick Deegan
    All rights reserved
    
    XML::Mini is free software: you can redistribute it and/or modify
    it under the terms of the GNU General Public License as published by
    the Free Software Foundation, either version 3 of the License, or
    (at your option) any later version.
    XML::Mini is distributed in the hope that it will be useful,
    but WITHOUT ANY WARRANTY; without even the implied warranty of
    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
    GNU General Public License for more details.
    You should have received a copy of the GNU General Public License
    along with XML::Mini.  If not, see &lt;http://www.gnu.org/licenses/&gt;.
</pre>
<p>Official XML::Mini site: http://minixml.psychogenic.com</p>
<p>Contact page for author available on http://www.psychogenic.com/</p> <h2>SEE ALSO</h2>
<p>XML::Mini, XML::Mini::Document</p>
<p>http://minixml.psychogenic.com</p>
