---
title: "Search::Xapian::Document(3)"
name: "search-xapian-document"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-xapian-document/"
description: "Search::Xapian::Document – Document object"
---

<p>Search::Xapian::Document – Document object</p> <h2>DESCRIPTION</h2>
<p>This class represents a document in a Xapian database.</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd>Class constructor.</dd> 
<dt>clone</dt> 
<dd>Return a clone of this class.</dd> 
<dt>get_value (value_no)</dt> 
<dd>Returns the value by the assigned number.</dd> 
<dt>add_value &lt;value_no&gt; &lt;value&gt;</dt> 
<dd>Set a value by value number.</dd> 
<dt>remove_value &lt;value_no&gt;</dt> 
<dd>Removes the value with the assigned number.</dd> 
<dt>clear_values</dt> 
<dd>Clear all set values.</dd> 
<dt>get_data</dt> 
<dd>Return all document data.</dd> 
<dt>set_data &lt;data&gt;</dt> 
<dd>Set all document data. This can be anything you like.</dd> 
<dt>add_posting &lt;term&gt; &lt;position&gt; [&lt;wdfinc&gt;]</dt> 
<dd>Adds a term at the given position. wdfinc defaults to 1.</dd> 
<dt>remove_posting &lt;term&gt; &lt;position&gt; [&lt;wdfdec&gt;]</dt> 
<dd>Removes a term from the given position. wdfdec defaults to 1.</dd> 
<dt>add_term &lt;term&gt; [&lt;wdfinc&gt;]</dt> 
<dd>Adds a term without positional information. wdfinc defaults to 1.</dd> 
<dt>add_boolean_term &lt;term&gt;</dt> 
<dd>Adds a term intended for boolean filtering (its wdf contribution will be 0).</dd> 
<dt>remove_term &lt;term&gt;</dt> 
<dd>Removes a term and all postings associated with it.</dd> 
<dt>clear_terms</dt> 
<dd>Remove all terms from the document.</dd> 
<dt>termlist_count</dt> 
<dd>Returns number of different terms in the document.</dd> 
<dt>termlist_begin</dt> 
<dd>Iterator for the terms in this document. Returns a Search::Xapian::TermIterator.</dd> 
<dt>termlist_end</dt> 
<dd>Equivalent end iterator for <b>termlist_begin()</b>. Returns a Search::Xapian::TermIterator.</dd> 
<dt>values_count</dt> 
<dd>Return number of defined values for this document.</dd> 
<dt>values_begin</dt> 
<dd>Return a Search::Xapian::ValueIterator pointing at the start of the values in this document.</dd> 
<dt>values_end</dt> 
<dd>Return a Search::Xapian::ValueIterator pointing at the end of the values in this document.</dd> 
<dt>get_description</dt> 
<dd>Return a description of this object.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Search::Xapian::Database</p>
