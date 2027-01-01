---
title: "XML::DOM::CharacterData(3)"
name: "xml-dom-characterdata"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-dom-characterdata/"
description: "XML::DOM::CharacterData – Common interface for Text, CDATASections and Comments"
---

<p>XML::DOM::CharacterData – Common interface for Text, CDATASections and Comments</p> <h2>DESCRIPTION</h2>
<p>XML::DOM::CharacterData extends XML::DOM::Node</p>
<p>The CharacterData interface extends Node with a set of attributes and methods for accessing character data in the DOM. For clarity this set is defined here rather than on each object that uses these attributes and methods. No DOM objects correspond directly to CharacterData, though Text, Comment and CDATASection do inherit the interface from it. All offsets in this interface start from 0.</p> <h3>METHODS</h3>
<dl> 
<dt>getData and setData (data)</dt> 
<dd>The character data of the node that implements this interface. The DOM implementation may not put arbitrary limits on the amount of data that may be stored in a CharacterData node. However, implementation limits may mean that the entirety of a node's data may not fit into a single DOMString. In such cases, the user may call substringData to retrieve the data in appropriately sized pieces.</dd> 
<dt>getLength</dt> 
<dd>The number of characters that are available through data and the substringData method below. This may have the value zero, i.e., CharacterData nodes may be empty.</dd> 
<dt>substringData (offset, count)</dt> 
<dd>Extracts a range of data from the node. <p>Parameters: <br/> <i>offset</i> Start offset of substring to extract. <br/> <i>count</i> The number of characters to extract.</p> <p>Return Value: The specified substring. If the sum of offset and count exceeds the length, then all characters to the end of the data are returned.</p> </dd> 
<dt>appendData (str)</dt> 
<dd>Appends the string to the end of the character data of the node. Upon success, data provides access to the concatenation of data and the DOMString specified.</dd> 
<dt>insertData (offset, arg)</dt> 
<dd>Inserts a string at the specified character offset. <p>Parameters: <br/> <i>offset</i> The character offset at which to insert. <br/> <i>arg</i> The DOMString to insert.</p> </dd> 
<dt>deleteData (offset, count)</dt> 
<dd>Removes a range of characters from the node. Upon success, data and length reflect the change. If the sum of offset and count exceeds length then all characters from offset to the end of the data are deleted. <p>Parameters: <br/> <i>offset</i> The offset from which to remove characters. <br/> <i>count</i> The number of characters to delete.</p> </dd> 
<dt>replaceData (offset, count, arg)</dt> 
<dd>Replaces the characters starting at the specified character offset with the specified string. <p>Parameters: <br/> <i>offset</i> The offset from which to start replacing. <br/> <i>count</i> The number of characters to replace. <br/> <i>arg</i> The DOMString with which the range must be replaced.</p> <p>If the sum of offset and count exceeds length, then all characters to the end of the data are replaced (i.e., the effect is the same as a remove method call with the same range, followed by an append method invocation).</p> </dd>
</dl>
