---
title: "Search::Xapian::QueryParser(3)"
name: "search-xapian-queryparser"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-xapian-queryparser/"
description: "Search::Xapian::QueryParser – Parse a query string into a Search::Xapian::Query object"
---

<p>Search::Xapian::QueryParser – Parse a query string into a Search::Xapian::Query object</p> <h2>DESCRIPTION</h2>
<p>This module turns a human readable string into something Xapian can understand. The syntax supported is designed to be similar to other web based search engines, so that users familiar with them don't have to learn a whole new syntax.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Search::Xapian qw/:standard/;
  my $qp = new Search::Xapian::QueryParser( [$database] );
  $qp-&gt;set_stemmer(new Search::Xapian::Stem("english"));
  $qp-&gt;set_default_op(OP_AND);
  $database-&gt;enquire($qp-&gt;parse_query('a NEAR word OR "a phrase" NOT (too difficult) +eh'));</code></pre><h2>METHODS</h2>
<dl> 
<dt>new &lt;database&gt;</dt> 
<dd>QueryParser constructor.</dd> 
<dt>set_stemmer &lt;stemmer&gt;</dt> 
<dd>Set the Search::Xapian::Stem object to be used for stemming query terms.</dd> 
<dt>set_stemming_strategy &lt;strategy&gt;</dt> 
<dd>Set the stemming strategy. Valid values are &quot;STEM_ALL&quot;, &quot;STEM_SOME&quot;, &quot;STEM_NONE&quot;.</dd> 
<dt>set_stopper &lt;stopper&gt;</dt> 
<dd>Set the Search::Xapian::Stopper object to be used for identifying stopwords.</dd> 
<dt>set_default_op &lt;operator&gt;</dt> 
<dd>Set the default operator. <p>This operator is used to combine non-filter query items when no explicit operator is used.</p> <p>The most useful values for this are OP_OR (the default) and OP_AND. OP_NEAR and OP_PHRASE can also be useful.</p> <p>See Search::Xapian for descriptions of these constants.</p> </dd> 
<dt>get_default_op</dt> 
<dd>Returns the current default operator.</dd> 
<dt>set_database &lt;database&gt;</dt> 
<dd>Pass a Search::Xapian::Database object which is used to check whether terms exist in some situations.</dd> 
<dt>parse_query &lt;query_string&gt; [&lt;flags&gt;]</dt> 
<dd>Parses the query string according to the rules defined in the query parser documentation below. You can specify certain flags to modify the searching behaviour:  <pre>  FLAG_BOOLEAN, FLAG_PHRASE, FLAG_LOVEHATE, FLAG_BOOLEAN_ANY_CASE,
  FLAG_WILDCARD, FLAG_PURE_NOT, FLAG_PARTIAL, FLAG_SPELLING_CORRECTION,
  FLAG_SYNONYM, FLAG_AUTO_SYNONYMS, FLAG_AUTO_MULTIWORD_SYNONYMS
    </pre> <p>To specify multiple flags, &quot;bitwise or&quot; them together (with &quot;|&quot;). The default flags are &quot;FLAG_PHRASE|FLAG_BOOLEAN|FLAG_LOVEHATE&quot;</p> </dd> 
<dt>add_prefix &lt;field&gt; &lt;prefix&gt;</dt> 
<dd>Add a probabilistic term prefix. E.g. $qp-&gt;add_prefix(&quot;author&quot;, &quot;A&quot;); <p>Allows the user to search for author:orwell which will search for the term &quot;Aorwel&quot; (assuming English stemming is in use). Multiple fields can be mapped to the same prefix (so you can e.g. make title: and subject: aliases for each other).</p> <p>Parameters: field	The user visible field name prefix	The term prefix to map this to</p> </dd> 
<dt>add_boolean_prefix &lt;field&gt; prefix</dt> 
<dd>Add a boolean term prefix allowing the user to restrict a search with a boolean filter specified in the free text query. E.g.  <pre>  $p-&gt;add_boolean_prefix(&quot;site&quot;, &quot;H&quot;);
    </pre> <p>Allows the user to restrict a search with site:xapian.org which will be converted to Hxapian.org combined with any probabilistic query with &quot;OP_FILTER&quot;.</p> <p>Multiple fields can be mapped to the same prefix (so you can e.g. make site: and domain: aliases for each other).</p> <p>Parameters: field	The user visible field name prefix	The term prefix to map this to</p> </dd> 
<dt>stoplist_begin</dt> 
 
<dt>stoplist_end</dt> 
 
<dt>unstem_begin</dt> 
 
<dt>unstem_end</dt> 
 
<dt>get_description</dt> 
<dd>Returns a string describing this object.</dd> 
<dt>get_corrected_query_string</dt> 
<dd>Get the spelling-corrected query string. <p>This will only be set if FLAG_SPELLING_CORRECTION is specified when <b>QueryParser::parse_query()</b> was last called.</p> <p>If there were no corrections, an empty string is returned.</p> </dd> 
<dt>set_max_wildcard_expansion &lt;limit&gt;</dt> 
<dd>Specify the maximum expansion of a wildcard term. <p>Note: you must also set FLAG_WILDCARD for wildcard expansion to happen.</p> <p>Parameter limit is the maximum number of terms each wildcard in the query can expand to, or 0 for no limit (which is the default).</p> </dd>
</dl> <h2>REFERENCE</h2>
<pre>  https://xapian.org/docs/queryparser.html
  https://xapian.org/docs/sourcedoc/html/classXapian_1_1QueryParser.html
</pre>
