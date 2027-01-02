---
title: "Search::Xapian::PostingIterator(3)"
name: "search-xapian-postingiterator"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-xapian-postingiterator/"
description: "Search::Xapian::PostingIterator – Iterate over the list of documents indexed by a term."
---

<p>Search::Xapian::PostingIterator – Iterate over the list of documents indexed by a term.</p> <h2>DESCRIPTION</h2>
<p>This iterator represents a stream of documents indexed by a term. It overloads &quot;++&quot; for advancing the iterator, or you can explicitly call the &quot;inc&quot; method. This class also overloads &quot;eq&quot;, &quot;ne&quot;, &quot;==&quot;, &quot;!=&quot;, and &quot;&quot; (stringification).</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd>Constructor. Defaults to an uninitialized iterator.</dd> 
<dt>clone</dt> 
 
<dt>inc</dt> 
<dd>Advance the iterator by one. (Called implictly by &quot;++&quot; overloading).</dd> 
<dt>skip_to &lt;tname&gt;</dt> 
<dd>Skip the iterator to term tname, or the first term after tname if tname isn't in the list of terms being iterated.</dd> 
<dt>get_docid</dt> 
<dd>Get the unique id of this document.</dd> 
<dt>get_wdf</dt> 
<dd>Return the wdf of the current term (if meaningful).</dd> 
<dt>positionlist_begin</dt> 
<dd>Return Search::Xapian::PositionIterator pointing to start of positionlist for current term.</dd> 
<dt>positionlist_end</dt> 
<dd>Return Search::Xapian::PositionIterator pointing to end of positionlist for current term.</dd> 
<dt>get_doclength</dt> 
<dd>Get the length of the document at the current position in the postlist. <p>This information may be stored in the postlist, in which case this lookup should be extremely fast (indeed, not require further disk access). If the information is not present in the postlist, it will be retrieved from the database, at a greater performance cost.</p> </dd> 
<dt>equal &lt;term&gt;</dt> 
<dd>Checks if a term is the same as this term. Also overloaded to the &quot;eq&quot; and &quot;==&quot; operators.</dd> 
<dt>nequal &lt;term&gt;</dt> 
<dd>Checks if a term is different from this term. Also overloaded to the &quot;ne&quot; and &quot;!=&quot; operators.</dd> 
<dt>get_description</dt> 
<dd>Return a description of this object.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Search::Xapian, Search::Xapian::Database</p>
