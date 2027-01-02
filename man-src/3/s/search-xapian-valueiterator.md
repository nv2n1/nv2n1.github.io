---
title: "Search::Xapian::ValueIterator(3)"
name: "search-xapian-valueiterator"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-xapian-valueiterator/"
description: "Search::Xapian::ValueIterator – Iterate over value slots in a document."
---

<p>Search::Xapian::ValueIterator – Iterate over value slots in a document.</p> <h2>DESCRIPTION</h2>
<p>This object represents a stream of document values. It overloads &quot;++&quot; for advancing the iterator, or you can explicitly call the &quot;inc&quot; method. This class also overloads &quot;eq&quot;, &quot;ne&quot;, &quot;==&quot;, &quot;!=&quot;, and &quot;&quot; (stringification).</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd>Constructor. Defaults to a uninitialized iterator.</dd> 
<dt>clone</dt> 
 
<dt>inc</dt> 
<dd>Advance the iterator by one. (Called implictly by &quot;++&quot; overloading )</dd> 
<dt>get_valueno</dt> 
<dd>Return the number of the value slot at the current position.</dd> 
<dt>get_value</dt> 
<dd>Return the string in the value slot at current position. Also overloaded as the &quot;&quot; operator.</dd> 
<dt>get_description</dt> 
<dd>Returns a string describing this object.</dd> 
<dt>equal &lt;valueiterator&gt;</dt> 
<dd>Checks if a valueiterator is the same as this valueiterator. Also overloaded as the &quot;eq&quot; and &quot;!=&quot; operators.</dd> 
<dt>nequal &lt;valueiterator&gt;</dt> 
<dd>Checks if a valueiterator is different from this valueiterator. Also overloaded as the &quot;ne&quot; and &quot;!=&quot; operators.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Search::Xapian, Search::Xapian::Document</p>
