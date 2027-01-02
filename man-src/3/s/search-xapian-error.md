---
title: "Search::Xapian::Error(3)"
name: "search-xapian-error"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-xapian-error/"
description: "Search::Xapian::Error – Base class for all exceptions in Search::Xapian"
---

<p>Search::Xapian::Error – Base class for all exceptions in Search::Xapian</p> <h2>DESCRIPTION</h2>
<p>This is an abstract class in C++, i.e. it cannot be instantiated directly. In Perl there is no such concept, but you should not need to create instances of this class yourself.</p> <h2>METHODS</h2>
<p>All exception objects have the following methods</p> <h3>get_msg</h3>
<p>Returns a string with a descriptive error message, useful for outputting</p> <h3>get_type</h3>
<p>The type of this error (e.g. &quot;DocNotFoundError&quot;).</p> <h3>get_context</h3>
<p>Optional context information, returned as a string</p> <h3>get_error_string</h3>
<p>Returns any error string from errno or similar associated with this error</p>
