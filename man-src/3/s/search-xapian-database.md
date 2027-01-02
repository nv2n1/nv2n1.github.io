---
title: "Search::Xapian::Database(3)"
name: "search-xapian-database"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-xapian-database/"
description: "Search::Xapian::Database – Search database object"
---

<p>Search::Xapian::Database – Search database object</p> <h2>DESCRIPTION</h2>
<p>This class represents a Xapian database for searching. See Search::Xapian::WritableDatabase for an object suitable for indexing. To perform searches, this class works with the Search::Xapian::Query object.</p> <h2>METHODS</h2>
<dl> 
<dt>new &lt;database&gt;</dt> 
<dd>Class constructor. Can either take a path to an existing database or another database class as the first parameter</dd> 
<dt>clone</dt> 
<dd>Return a clone of this class.</dd> 
<dt>add_database</dt> 
<dd>Add an existing database (or group of databases) to those accessed by this object.</dd> 
<dt>reopen</dt> 
<dd>This re-opens the database(s) to the latest available version(s). It can be used either to make sure the latest results are returned, or to recover from a Xapian::DatabaseModifiedError.</dd> 
<dt>close</dt> 
<dd>Close the database. This also implies a <b>commit()</b> unless a transaction is in progress.</dd> 
<dt>enquire [&lt;query&gt;]</dt> 
<dd>Returns a new Search::Xapian::Enquire object. Any extra parameters are passed to set_query.</dd> 
<dt>get_doccount</dt> 
<dd>Returns the number of document indexed in this database.</dd> 
<dt>get_lastdocid</dt> 
<dd>Returns the id of the last used document.</dd> 
<dt>get_doclength &lt;doc_id&gt;</dt> 
<dd>Returns the length of a given document.</dd> 
<dt>get_document &lt;doc_id&gt;</dt> 
<dd>Returns a Search::Xapian::Document object for the given document.</dd> 
<dt>get_avlength</dt> 
<dd>Get the average length of the documents in the database.</dd> 
<dt>get_termfreq &lt;term&gt;</dt> 
<dd>Get the number of documents in the database indexed by a given term.</dd> 
<dt>term_exists &lt;term&gt;</dt> 
<dd>returns true if this term exists in the database, or false otherwise.</dd> 
<dt>get_description</dt> 
<dd>return a description of this object.</dd> 
<dt>get_spelling_suggestion</dt> 
<dd>returns a suggested spelling correction.</dd> 
<dt>allterms_begin [&lt;prefix&gt;]</dt> 
<dd>Returns a Search::Xapian::TermIterator iterating over the termlist for the the entire database. If the optional prefix argument is non-empty, only terms starting with that string are returned.</dd> 
<dt>allterms_end [&lt;prefix&gt;]</dt> 
<dd>Returns a Search::Xapian::TermIterator pointing to the end of the termlist corresponding to allterms_begin.</dd> 
<dt>termlist_begin &lt;docid&gt;</dt> 
<dd>Returns a Search::Xapian::TermIterator pointing to the start of the termlist for a given document.</dd> 
<dt>termlist_end &lt;docid&gt;</dt> 
<dd>Returns a Search::Xapian::TermIterator pointing to the end of the termlist for a given document.</dd> 
<dt>positionlist_begin &lt;docid&gt; &lt;term&gt;</dt> 
<dd>Returns a Search::Xapian::PositionIterator pointing to the start of the position list for a given term in the given document.</dd> 
<dt>positionlist_end &lt;docid&gt; &lt;term&gt;</dt> 
<dd>Returns a Search::Xapian::PositionIterator pointing to the end of the position list for a given term in the given document.</dd> 
<dt>postlist_begin &lt;term&gt;</dt> 
<dd>Returns a Search::Xapian::PostingIterator pointing to the start of the posting list for a given term.</dd> 
<dt>postlist_end &lt;term&gt;</dt> 
<dd>Returns a Search::Xapian::PostingIterator pointing to the end of the posting list for a given term.</dd> 
<dt>keep_alive</dt> 
<dd>Send a &quot;keep-alive&quot; to remote databases to stop them timing out.</dd> 
<dt>get_collection_freq &lt;term&gt;</dt> 
<dd>Get the number of elements indexed by a certain term.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Search::Xapian, Search::Xapian::Enquire, Search::Xapian::WritableDatabase</p>
