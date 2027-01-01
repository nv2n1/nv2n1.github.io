---
title: "XML::DOM::Text(3)"
name: "xml-dom-text"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-dom-text/"
description: "XML::DOM::Text – A piece of XML text in XML::DOM"
---

<p>XML::DOM::Text – A piece of XML text in XML::DOM</p> <h2>DESCRIPTION</h2>
<p>XML::DOM::Text extends XML::DOM::CharacterData, which extends XML::DOM::Node.</p>
<p>The Text interface represents the textual content (termed character data in XML) of an Element or Attr. If there is no markup inside an element's content, the text is contained in a single object implementing the Text interface that is the only child of the element. If there is markup, it is parsed into a list of elements and Text nodes that form the list of children of the element.</p>
<p>When a document is first made available via the DOM, there is only one Text node for each block of text. Users may create adjacent Text nodes that represent the contents of a given element without any intervening markup, but should be aware that there is no way to represent the separations between these nodes in XML or HTML, so they will not (in general) persist between DOM editing sessions. The <b>normalize()</b> method on Element merges any such adjacent Text objects into a single node for each block of text; this is recommended before employing operations that depend on a particular document structure, such as navigation with XPointers.</p> <h3>METHODS</h3>
<dl> 
<dt>splitText (offset)</dt> 
<dd>Breaks this Text node into two Text nodes at the specified offset, keeping both in the tree as siblings. This node then only contains all the content up to the offset point. And a new Text node, which is inserted as the next sibling of this node, contains all the content at and after the offset point. <p>Parameters: <br/> <i>offset</i> The offset at which to split, starting from 0.</p> <p>Return Value: The new Text node.</p> <p>DOMExceptions:</p> </dd>
</dl> <ul> <li>INDEX_SIZE_ERR <p>Raised if the specified offset is negative or greater than the number of characters in data.</p> </li> <li>NO_MODIFICATION_ALLOWED_ERR <p>Raised if this node is readonly.</p> </li>
</ul>
