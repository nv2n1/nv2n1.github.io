---
title: "Search::Xapian::TradWeight(3)"
name: "search-xapian-tradweight"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-xapian-tradweight/"
description: "Search::Xapian::TradWeight – Traditional Probabilistic Weighting scheme."
---

<p>Search::Xapian::TradWeight – Traditional Probabilistic Weighting scheme.</p> <h2>DESCRIPTION</h2>
<p>Traditional Probabilistic Weighting scheme, as described by the early papers on Probabilistic Retrieval. BM25 generally gives better results.</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd>Constructor. Either takes no parameters, or a single non-negative parameter k. If k isn't specified, the default value used is 1.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Search::Xapian, Search::Xapian::Enquire</p>
