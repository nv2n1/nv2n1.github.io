---
title: "Search::Xapian::TermIterator(3)"
name: "search-xapian-termiterator"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-xapian-termiterator/"
description: "Search::Xapian::TermIterator – Iterate over sets of terms."
---

<p>Search::Xapian::TermIterator – Iterate over sets of terms.</p> <h2>DESCRIPTION</h2>
<p>This object represents a stream of terms. It overloads &quot;++&quot; for advancing the iterator, or you can explicitly call the &quot;inc&quot; method. This class also overloads &quot;eq&quot;, &quot;ne&quot;, &quot;==&quot;, &quot;!=&quot;, and &quot;&quot; (stringification).</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd>Constructor. Defaults to a uninitialized iterator.</dd> 
<dt>clone</dt> 
 
<dt>inc</dt> 
<dd>Advance the iterator by one. (Called implictly by &quot;++&quot; overloading)</dd> 
<dt>skip_to &lt;tname&gt;</dt> 
<dd>Skip the iterator to term tname, or the first term after tname if tname isn't in the list of terms being iterated.</dd> 
<dt>get_termname</dt> 
<dd>Get the name of the current term.</dd> 
<dt>get_wdf</dt> 
<dd>Return the wdf of the current term (if meaningful).</dd> 
<dt>get_termfreq</dt> 
<dd>Return the term frequency of the current term (if meaningful).</dd> 
<dt>positionlist_begin</dt> 
<dd>Return Search::Xapian::PositionIterator pointing to start of positionlist for current term.</dd> 
<dt>positionlist_end</dt> 
<dd>Return Search::Xapian::PositionIterator pointing to end of positionlist for current term.</dd> 
<dt>get_description</dt> 
<dd>Returns a string describing this object.</dd> 
<dt>equal &lt;termiterator&gt;</dt> 
<dd>Checks if a termiterator is the same as this termiterator. Also overloaded as the &quot;eq&quot; and &quot;==&quot; operators.</dd> 
<dt>nequal &lt;termiterator&gt;</dt> 
<dd>Checks if a termiterator is different from this termiterator. Also overloaded as the &quot;ne&quot; and &quot;!=&quot; operators.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Search::Xapian, Search::Xapian::Document</p>
