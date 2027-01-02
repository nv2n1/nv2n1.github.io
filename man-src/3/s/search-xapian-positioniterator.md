---
title: "Search::Xapian::PositionIterator(3)"
name: "search-xapian-positioniterator"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-xapian-positioniterator/"
description: "Search::Xapian::PositionIterator – Iterate over sets of positions."
---

<p>Search::Xapian::PositionIterator – Iterate over sets of positions.</p> <h2>DESCRIPTION</h2>
<p>This iterator represents a stream of positions for a term. It overloads &quot;++&quot; for advancing the iterator, or you can explicitly call the &quot;inc&quot; method. This class also overloads &quot;eq&quot;, &quot;ne&quot;, &quot;==&quot;, &quot;!=&quot;, &quot;&quot; (stringification) and &quot;0+&quot; (conversion to an integer).</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd>Constructor. Defaults to an uninitialized iterator.</dd> 
<dt>clone</dt> 
 
<dt>inc</dt> 
<dd>Advance the iterator by one. (Called implictly by &quot;++&quot; overloading).</dd> 
<dt>skip_to &lt;termpos&gt;</dt> 
<dd>Skip the iterator to term position termpos, or the first term position after termpos if termpos isn't in the list of term positions being iterated.</dd> 
<dt>equal &lt;term&gt;</dt> 
<dd>Checks if a term is the same as this term. Also overloaded to the &quot;eq&quot; and &quot;==&quot; operators.</dd> 
<dt>nequal &lt;term&gt;</dt> 
<dd>Checks if a term is different from this term. Also overloaded to the &quot;ne&quot; and &quot;!=&quot; operators.</dd> 
<dt>get_termpos</dt> 
<dd>Return the term position the iterator is currently on. Also implemented as conversion to an integer.</dd> 
<dt>get_description</dt> 
<dd>Return a description of this object. Also implemented as stringification.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Search::Xapian, Search::Xapian::Document</p>
