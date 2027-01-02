---
title: "Search::Xapian::AssertionError(3)"
name: "search-xapian-assertionerror"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-xapian-assertionerror/"
description: "Search::Xapian::AssertionError – AssertionError is thrown if a logical assertion inside Xapian fails."
---

<p>Search::Xapian::AssertionError – AssertionError is thrown if a logical assertion inside Xapian fails.</p> <h2>DESCRIPTION</h2>
<pre>  In a debug build of Xapian, a failed assertion in the core library code
  will cause AssertionError to be thrown.
  This represents a bug in Xapian (either an invariant, precondition, etc
  has been violated, or the assertion is incorrect!)
</pre>
