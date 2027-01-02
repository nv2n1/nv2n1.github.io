---
title: "Wiki::Toolkit::Search::Base(3)"
name: "wiki-toolkit-search-base"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wiki-toolkit-search-base/"
description: "Wiki::Toolkit::Search::Base – Base class for Wiki::Toolkit search plugins."
---

<p>Wiki::Toolkit::Search::Base – Base class for Wiki::Toolkit search plugins.</p> <h2>SYNOPSIS</h2>
<pre><code>  my $search = Wiki::Toolkit::Search::XXX-&gt;new( @args );
  my %wombat_nodes = $search-&gt;search_nodes("wombat");</code></pre><p>This class details the methods that need to be overridden by search plugins.</p><h2>METHODS</h2> <h3>&quot;new&quot;</h3>
<pre>  my $search = Wiki::Toolkit::Search::XXX-&gt;new( @args );
</pre>
<p>Creates a new searcher. By default the arguments are just passed to &quot;_init&quot;, so you may wish to override that instead.</p> <h3>&quot;search_nodes&quot;</h3>
<pre>  # Find all the nodes which contain the word 'expert'.
  my %results = $search-&gt;search_nodes('expert');
</pre>
<p>Returns a (possibly empty) hash whose keys are the node names and whose values are the scores in some kind of relevance-scoring system I haven't entirely come up with yet. For OR searches, this could initially be the number of terms that appear in the node, perhaps.</p>
<p>Defaults to AND searches (if $and_or is not supplied, or is anything other than &quot;OR&quot; or &quot;or&quot;).</p>
<p>Searches are case-insensitive.</p> <h3>&quot;analyze&quot;</h3>
<pre>    @terms = $self-&gt;analyze($string)
</pre>
<p>Splits a string into a set of terms for indexing and searching. Typically this is done case-insensitively, splitting at word boundaries, and extracting words that contain at least 1 word characters.</p> <h3>&quot;fuzzy_title_match&quot;</h3>
<pre>  $wiki-&gt;write_node( &quot;King's Cross St Pancras&quot;, &quot;A station.&quot; );
  my %matches = $search-&gt;fuzzy_title_match( &quot;Kings Cross St. Pancras&quot; );
</pre>
<p>Returns a (possibly empty) hash whose keys are the node names and whose values are the scores in some kind of relevance-scoring system I haven't entirely come up with yet.</p>
<p>Note that even if an exact match is found, any other similar enough matches will also be returned. However, any exact match is guaranteed to have the highest relevance score.</p>
<p>The matching is done against &quot;canonicalised&quot; forms of the search string and the node titles in the database: stripping vowels, repeated letters and non-word characters, and lowercasing.</p> <h3>&quot;index_node&quot;</h3>
<pre>  $search-&gt;index_node( $node, $content, $metadata );
</pre>
<p>Indexes or reindexes the given node in the search engine indexes. You must supply both the node name and its content, but metadata is optional.</p>
<p>If you do supply metadata, it will be used if and only if your chosen search backend supports metadata indexing (see &quot;supports_metadata_indexing&quot;). It should be a reference to a hash where the keys are the names of the metadata fields and the values are either scalars or references to arrays of scalars. For example:</p>

<pre>  $search-&gt;index_node( &quot;Calthorpe Arms&quot;, &quot;Nice pub in Bloomsbury.&quot;,
                       { category =&gt; [ &quot;Pubs&quot;, &quot;Bloomsbury&quot; ],
                         postcode =&gt; &quot;WC1X 8JR&quot; } );
</pre> <h3><b>canonicalise_title</b></h3>
<pre>    $fuzzy = $self-&gt;canonicalise_title( $ node);
</pre>
<p>Returns the node title as suitable for fuzzy searching: with punctuation and spaces removes, vowels removed, and double letters squashed.</p> <h3>&quot;delete_node&quot;</h3>
<pre>  $search-&gt;delete_node($node);
</pre>
<p>Removes the given node from the search indexes. NOTE: It's up to you to make sure the node is removed from the backend store. Croaks on error.</p> <h3>&quot;supports_phrase_searches&quot;</h3>
<pre>  if ( $search-&gt;supports_phrase_searches ) {
      return $search-&gt;search_nodes( '&quot;fox in socks&quot;' );
  }
</pre>
<p>Returns true if this search backend supports phrase searching, and false otherwise.</p> <h3>&quot;supports_fuzzy_searches&quot;</h3>
<pre>  if ( $search-&gt;supports_fuzzy_searches ) {
      return $search-&gt;fuzzy_title_match(&quot;Kings Cross St Pancreas&quot;);
  }
</pre>
<p>Returns true if this search backend supports fuzzy title matching, and false otherwise.</p> <h3>&quot;supports_metadata_indexing&quot;</h3>
<pre>  if ( $search-&gt;supports_metadata_indexing ) {
      print &quot;This search backend indexes metadata as well as content.&quot;;
  }
</pre>
<p>Returns true if this search backend supports metadata indexing, and false otherwise.</p> <h2>SEE ALSO</h2>
<p>Wiki::Toolkit</p>
