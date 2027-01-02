---
title: "Search::Xapian::MatchSpy(3)"
name: "search-xapian-matchspy"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-xapian-matchspy/"
description: "Search::Xapian::MatchSpy – abstract base class for match spies."
---

<p>Search::Xapian::MatchSpy – abstract base class for match spies.</p> <h2>DESCRIPTION</h2>
<p>This is an abstract base class for match spies in Xapian.</p>
<p>The subclasses will generally accumulate information seen during the match, to calculate aggregate functions, or other profiles of the matching documents.</p> <h2>METHODS</h2>
<dl> 
<dt><b>operator()</b> &lt;Document&gt; &lt;weight&gt;</dt> 
<dd>Virtual - needs to be implemented in extending classes. Registers a document with the match spy. <p>This is called by the matcher once with each document seen by the matcher during the match process. Note that the matcher will often not see all the documents which match the query, due to optimisations which allow low-weighted documents to be skipped, and allow the match process to be terminated early.</p> </dd> 
<dt>get_description</dt> 
<dd>Return a string describing this object. <p>This default implementation returns a generic answer, to avoid forcing those deriving their own MatchSpy subclasses from having to implement this (they may not care what <b>get_description()</b> gives for their subclass).</p> <p>Reimplemented in Xapian::ValueCountMatchSpy.</p> </dd> 
<dt>name</dt> 
<dd>Return the name of this match spy. <p>This name is used by the remote backend. It is passed with the serialised parameters to the remote server so that it knows which class to create. Return the full namespace-qualified name of your class here. If you don't want to support the remote backend in your match spy, you can use the default implementation which simply throws Xapian::UnimplementedError.</p> <p>Reimplemented in Xapian::ValueCountMatchSpy.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Search::Xapian, Search::Xapian::ValueCountMatchSpy, Search::Xapian::PerlMatchSpy</p>
