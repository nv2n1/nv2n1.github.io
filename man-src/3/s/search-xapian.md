---
title: "Search::Xapian(3)"
name: "search-xapian"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-xapian/"
description: "Search::Xapian – Perl XS frontend to the Xapian C++ search library."
---

<p>Search::Xapian – Perl XS frontend to the Xapian C++ search library.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Search::Xapian;
  my $db = Search::Xapian::Database-&gt;new( '[DATABASE DIR]' );
  my $enq = $db-&gt;enquire( '[QUERY TERM]' );
  printf "Running query '%s'\n", $enq-&gt;get_query()-&gt;get_description();
  my @matches = $enq-&gt;matches(0, 10);
  print scalar(@matches) . " results found\n";
  foreach my $match ( @matches ) {
    my $doc = $match-&gt;get_document();
    printf "ID %d %d%% [ %s ]\n", $match-&gt;get_docid(), $match-&gt;get_percent(), $doc-&gt;get_data();
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module wraps most methods of most Xapian classes. The missing classes and methods should be added in the future. It also provides a simplified, more 'perlish' interface to some common operations, as demonstrated above.</p>
<p>There are some gaps in the POD documentation for wrapped classes, but you can read the Xapian C++ API documentation at &lt;https://xapian.org/docs/apidoc/html/annotated.html&gt; for details of these. Alternatively, take a look at the code in the examples and tests.</p>
<p>If you want to use Search::Xapian and the threads module together, make sure you're using Search::Xapian &gt;= 1.0.4.0 and Perl &gt;= 5.8.7. As of 1.0.4.0, Search::Xapian uses CLONE_SKIP to make sure that the perl wrapper objects aren't copied to new threads - without this the underlying C++ objects can get destroyed more than once.</p>
<p>If you encounter problems, or have any comments, suggestions, patches, etc please email the Xapian-discuss mailing list (details of which can be found at &lt;https://xapian.org/lists&gt;).</p> <h3>EXPORT</h3>
<p>None by default.</p> <h2>:db</h2>
<dl> 
<dt>DB_OPEN</dt> 
<dd>Open a database, fail if database doesn't exist.</dd> 
<dt>DB_CREATE</dt> 
<dd>Create a new database, fail if database exists.</dd> 
<dt>DB_CREATE_OR_OPEN</dt> 
<dd>Open an existing database, without destroying data, or create a new database if one doesn't already exist.</dd> 
<dt>DB_CREATE_OR_OVERWRITE</dt> 
<dd>Overwrite database if it exists.</dd>
</dl> <h2>:ops</h2>
<dl> 
<dt>OP_AND</dt> 
<dd>Match if both subqueries are satisfied.</dd> 
<dt>OP_OR</dt> 
<dd>Match if either subquery is satisfied.</dd> 
<dt>OP_AND_NOT</dt> 
<dd>Match if left but not right subquery is satisfied.</dd> 
<dt>OP_XOR</dt> 
<dd>Match if left or right, but not both queries are satisfied.</dd> 
<dt>OP_AND_MAYBE</dt> 
<dd>Match if left is satisfied, but use weights from both.</dd> 
<dt>OP_FILTER</dt> 
<dd>Like OP_AND, but only weight using the left query.</dd> 
<dt>OP_NEAR</dt> 
<dd>Match if the words are near each other. The window should be specified, as a parameter to &quot;Search::Xapian::Query::Query&quot;, but it defaults to the number of terms in the list.</dd> 
<dt>OP_PHRASE</dt> 
<dd>Match as a phrase (All words in order).</dd> 
<dt>OP_ELITE_SET</dt> 
<dd>Select an elite set from the subqueries, and perform a query with these combined as an OR query.</dd> 
<dt>OP_VALUE_RANGE</dt> 
<dd>Filter by a range test on a document value.</dd>
</dl> <h2>:qpflags</h2>
<dl> 
<dt>FLAG_DEFAULT</dt> 
<dd>This gives the QueryParser default flag settings, allowing you to easily add flags to the default ones.</dd> 
<dt>FLAG_BOOLEAN</dt> 
<dd>Support AND, OR, etc and bracketed subexpressions.</dd> 
<dt>FLAG_LOVEHATE</dt> 
<dd>Support + and -.</dd> 
<dt>FLAG_PHRASE</dt> 
<dd>Support quoted phrases.</dd> 
<dt>FLAG_BOOLEAN_ANY_CASE</dt> 
<dd>Support AND, OR, etc even if they aren't in ALLCAPS.</dd> 
<dt>FLAG_WILDCARD</dt> 
<dd>Support right truncation (e.g. Xap*).</dd> 
<dt>FLAG_PURE_NOT</dt> 
<dd>Allow queries such as 'NOT apples'. <p>These require the use of a list of all documents in the database which is potentially expensive, so this feature isn't enabled by default.</p> </dd> 
<dt>FLAG_PARTIAL</dt> 
<dd>Enable partial matching. <p>Partial matching causes the parser to treat the query as a &quot;partially entered&quot; search. This will automatically treat the final word as a wildcarded match, unless it is followed by whitespace, to produce more stable results from interactive searches.</p> </dd> 
<dt>FLAG_SPELLING_CORRECTION</dt> 
 
<dt>FLAG_SYNONYM</dt> 
 
<dt>FLAG_AUTO_SYNONYMS</dt> 
 
<dt>FLAG_AUTO_MULTIWORD_SYNONYMS</dt> 

</dl> <h2>:qpstem</h2>
<dl> 
<dt>STEM_ALL</dt> 
<dd>Stem all terms.</dd> 
<dt>STEM_NONE</dt> 
<dd>Don't stem any terms.</dd> 
<dt>STEM_SOME</dt> 
<dd>Stem some terms, in a manner compatible with Omega (capitalised words and those in phrases aren't stemmed).</dd>
</dl> <h2>:enq_order</h2>
<dl> 
<dt>ENQ_ASCENDING</dt> 
<dd>docids sort in ascending order (default)</dd> 
<dt>ENQ_DESCENDING</dt> 
<dd>docids sort in descending order</dd> 
<dt>ENQ_DONT_CARE</dt> 
<dd>docids sort in whatever order is most efficient for the backend</dd>
</dl> <h2>:standard</h2>
<p>Standard is db + ops + qpflags + qpstem</p> <h2>Version functions</h2>
<dl> 
<dt>major_version</dt> 
<dd>Returns the major version of the Xapian C++ library being used. E.g. for Xapian 1.0.9 this would return 1.</dd> 
<dt>minor_version</dt> 
<dd>Returns the minor version of the Xapian C++ library being used. E.g. for Xapian 1.0.9 this would return 0.</dd> 
<dt>revision</dt> 
<dd>Returns the revision of the Xapian C++ library being used. E.g. for Xapian 1.0.9 this would return 9. In a stable release series, Xapian libraries with the same minor and major versions are usually ABI compatible, so this often won't match the third component of $Search::Xapian::VERSION (which is the version of the Search::Xapian XS wrappers).</dd>
</dl> <h2>Numeric encoding functions</h2>
<dl> 
<dt>sortable_serialise NUMBER</dt> 
<dd>Convert a floating point number to a string, preserving sort order. <p>This method converts a floating point number to a string, suitable for using as a value for numeric range restriction, or for use as a sort key.</p> <p>The conversion is platform independent.</p> <p>The conversion attempts to ensure that, for any pair of values supplied to the conversion algorithm, the result of comparing the original values (with a numeric comparison operator) will be the same as the result of comparing the resulting values (with a string comparison operator). On platforms which represent doubles with the precisions specified by IEEE_754, this will be the case: if the representation of doubles is more precise, it is possible that two very close doubles will be mapped to the same string, so will compare equal.</p> <p>Note also that both zero and -zero will be converted to the same representation: since these compare equal, this satisfies the comparison constraint, but it's worth knowing this if you wish to use the encoding in some situation where this distinction matters.</p> <p>Handling of NaN isn't (currently) guaranteed to be sensible.</p> </dd> 
<dt>sortable_unserialise SERIALISED_NUMBER</dt> 
<dd>Convert a string encoded using sortable_serialise back to a floating point number. <p>This expects the input to be a string produced by <b>sortable_serialise()</b>. If the input is not such a string, the value returned is undefined (but no error will be thrown).</p> <p>The result of the conversion will be exactly the value which was supplied to <b>sortable_serialise()</b> when making the string on platforms which represent doubles with the precisions specified by IEEE_754, but may be a different (nearby) value on other platforms.</p> </dd>
</dl> <h2>TODO</h2>
<dl> 
<dt>Error Handling</dt> 
<dd>Error handling for all methods liable to generate them.</dd> 
<dt>Documentation</dt> 
<dd>Add POD documentation for all classes, where possible just adapted from Xapian docs.</dd> 
<dt>Unwrapped classes</dt> 
<dd>The following Xapian classes are not yet wrapped: ErrorHandler, standard ExpandDecider subclasses (user-defined ones works), user-defined weight classes.</dd> 
<dt>Unwrapped methods</dt> 
<dd>The following methods are not yet wrapped: Enquire::get_eset(...) with more than two arguments, Query ctor optional &quot;parameter&quot; parameter, Remote::open(...), static <b>Stem::get_available_languages()</b>. <p>We wrap <b>MSet::swap()</b> and MSet::operator[](), but not <b>ESet::swap()</b>, ESet::operator[](). Is swap actually useful? Should we instead tie MSet and ESet to allow them to just be used as lists?</p> </dd>
</dl> <h2>CREDITS</h2>
<p>Thanks to Tye McQueen &lt;tye@metronet.com&gt; for explaining the finer points of how best to write XS frontends to C++ libraries, James Aylett &lt;james@tartarus.org&gt; for clarifying the less obvious aspects of the Xapian API, Tim Brody for patches wrapping ::QueryParser and ::Stopper and especially Olly Betts &lt;olly@survex.com&gt; for contributing advice, bugfixes, and wrapper code for the more obscure classes.</p> <h2>AUTHOR</h2>
<p>Alex Bowley &lt;kilinrax@cpan.org&gt;</p>
<p>Please report any bugs/suggestions to &lt;xapian-discuss@lists.xapian.org&gt; or use the Xapian bug tracker &lt;https://xapian.org/bugs&gt;. Please do NOT use the CPAN bug tracker or mail any of the authors individually.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Search::Xapian::BM25Weight, Search::Xapian::BoolWeight, Search::Xapian::Database, Search::Xapian::Document, Search::Xapian::Enquire, Search::Xapian::MatchSpy, Search::Xapian::MultiValueSorter, Search::Xapian::PositionIterator, Search::Xapian::PostingIterator, Search::Xapian::QueryParser, Search::Xapian::Stem, Search::Xapian::TermGenerator, Search::Xapian::TermIterator, Search::Xapian::TradWeight, Search::Xapian::ValueIterator, Search::Xapian::Weight, Search::Xapian::WritableDatabase, and &lt;https://xapian.org/&gt;.</p>
