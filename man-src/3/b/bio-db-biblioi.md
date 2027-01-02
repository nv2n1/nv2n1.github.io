---
title: "Bio::DB::BiblioI(3)"
name: "bio-db-biblioi"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-biblioi/"
description: "Bio::DB::BiblioI – an interface to a Bibliographic Query Service"
---

<p>Bio::DB::BiblioI – an interface to a Bibliographic Query Service</p> <h2>VERSION</h2>
<p>version 1.70</p> <h2>SYNOPSIS</h2>
<p>This is an interface module - you do not instantiate it. Use Bio::Biblio module:</p><pre><code>  use Bio::Biblio;
  my $biblio = Bio::Biblio-&gt;new(@args);</code></pre><h2>DESCRIPTION</h2>
<p>This interface describes the methods for accessing a bibliographic repository, for querying it and for retrieving citations from it. The retrieved citations are in XML format and can be converted to perl objects using <i>Bio::Biblio::IO</i>.</p>
<p>The interface complies (with some simplifications) with the specification described in the <b>OpenBQS</b> project. Its home page is at http://www.ebi.ac.uk/~senger/openbqs/.</p> <h2>ATTRIBUTES</h2> <h3>has_next</h3>
<pre> Usage   : my $is = $biblio-&gt;has_next;
 Returns : 1 or undef
 Args    : none
</pre>
<p>It returns 1 if there is a next citation available in the underlying query collection. Otherwise it returns undef.</p>
<p>It throws an exception if this object does not represent any query result - see explanation in method <i>reset_retrieval</i> elsewhere in this document.</p> <h3>exists</h3>
<pre> Usage   : my $exists = $biblio-&gt;exists;
 Returns : 1 or undef
 Args    : none
</pre>
<p>It returns 1 if the underlying query collection represented by the $biblio object still exists (on the server side).</p>
<p>If you have a collection ID (e.g. stored or printed in a previous session) but you do not have anymore a &quot;Bio::Biblio&quot; object representing it this is how you can check the collection existence:</p>

<pre>    use Bio::Biblio;
    print
      Bio::Biblio-&gt;new(-collection_id =&gt; '1014324148861')-&gt;exists;
</pre>
<p>It throws an exception if this object does not represent any query result - see explanation in method <i>reset_retrieval</i> elsewhere in this document.</p> <h3>contains</h3>
<pre> Usage   : my $yes = $biblio-&gt;contains ($vocabulary_name, $value);
 Returns : 1 or undef
 Args    : $vocabulary_name defines a vocabulary where to look,
           and a $value defines what to look for
</pre>
<p>It returns 1 if the given controlled vocabulary contains the given value.</p>
<p>For example, when you know, that a vocabulary &quot;MEDLINE/JournalArticle/properties&quot; contains value &quot;COUNTRY&quot; you can use it in the <i>find</i> method:</p>

<pre>    $biblio-&gt;find ('United States', 'COUNTRY');
</pre> <h2>METHODS</h2> <h3>get_collection_id</h3>
<pre> Usage   : my $collection_id = $biblio-&gt;get_collection_id;
 Returns : string identifying a query collection
           represented by the $biblio object
 Args    : none
</pre>
<p>Every query collection is uniquely identify-able by its collection ID. The returned value can be used to populate another $biblio object and then to access that collection.</p> <h3>get_count</h3>
<pre> Usage   : my $count = $biblio-&gt;get_count;
 Returns : integer
 Args    : none, or a string identifying a query collection
</pre>
<p>It returns a number of citations in the query collection represented by the calling $biblio object, or in the collection whose ID is given as an argument.</p> <h3>find</h3>
<pre> Usage   : my $new_biblio = $biblio-&gt;find ($keywords, $attrs);
           my $new_biblio = $biblio-&gt;find ('perl', 'abstract');
           my $new_biblio = $biblio-&gt;find ( [ 'perl', 'Java' ] );
 Returns : new Bio::Biblio object representing a new query
           collection
 Args    : $keywords - what to look for (mandatory)
            - a comma-delimited list of keywords, or
            - an array reference with keywords as elements
           $attrs - where to look in (optional)
            - a comma-delimited list of attribute names, or
            - an array reference with attribute names as elements
</pre>
<p>This is the main query method. It looks for the $keywords in a default set of attributes, or - if $attrs given - only in the given attributes.</p>
<p>Because it returns a new Bio::Biblio object which can be again queried it is possible to chain together several invocations:</p>

<pre>    $biblio-&gt;find ('Brazma')-&gt;find ('Robinson')-&gt;get_collection_id;
</pre> <h3>reset_retrieval</h3>
<pre> Usage   : $biblio-&gt;reset_retrieval;
 Returns : nothing
 Args    : none
</pre>
<p>It sets an iterator stored in the $biblio object back to its beginning. After this, the retrieval methods <i>has_next</i>, <i>get_next</i> and <i>get_more</i> start to iterate the underlying query collection again from its start.</p>
<p>It throws an exception if this object does not represent any query result (e.i. it does not contain a collection ID). Note that a collection ID is created automatically when this object was returned by a <i>find</i> method, or it can be assigned in a constructor using argument <i>-collection_id</i>.</p> <h3>get_next</h3>
<pre> Usage   : my $citation = $biblio-&gt;get_next;
 Returns : a citation in an XML format
 Args    : none
</pre>
<p>It returns the next available citation from the underlying query collection. It throws an exception if there are no more citations. In order to avoid this, use it together with the <i>has_next</i> method:</p>

<pre>  my $result = $biblio-&gt;find ('brazma', 'authors');
  while ( $result-&gt;has_next ) {
      print $result-&gt;get_next;
  }
</pre>
<p>It also throws an exception if this object does not represent any query result - see explanation in the <i>reset_retrieval</i> elsewhere in this document.</p> <h3>get_more</h3>
<pre> Usage   : my $r_citations = $biblio-&gt;get_more (5);
 Returns : an array reference - each element has a citation
           in an XML format
 Args    : an integer 'how_many' citations to return;
           default is 1 - but it is assigned with warning
</pre>
<p>It returns the next <i>how_many</i> available citations from the underlying query collection. It does not throw any exception if 'how_many' is more than currently available - it simply returns less. However, it throws an exception if used again without calling first <i>reset_retrieval</i>.</p>
<p>It also throws an exception if this object does not represent any query result - see explanation in method <i>reset_retrieval</i> elsewhere in this document.</p> <h3>get_all_ids</h3>
<pre> Usage   : my $r_ids = $biblio-&gt;get_all_ids;
 Returns : an array reference - each element has
           a citation identifier
 Args    : none
</pre>
<p>The identifiers of all citations in the underlying query collection are returned. A usual pattern is to use them then in the <i>get_by_id</i> method:</p>

<pre>    my $biblio = $repository-&gt;find ('brazma')-&gt;find ('robinson');
    foreach my $id ( @{ $biblio-&gt;get_all_ids } ) {
        print $biblio-&gt;get_by_id ($id);
    }
</pre>
<p>It throws an exception if this object does not represent any query result - see explanation in method <i>reset_retrieval</i> elsewhere in this document.</p> <h3>get_by_id</h3>
<pre> Usage   : my $citation = $biblio-&gt;get_by_id ('12368254');
 Returns : a citation in an XML format
 Args    : a citation identifier (PMID for Medline)
</pre>
<p>It returns a citation - disregarding if the citation is or is not in the underlying query collection (of course, it must be in the repository).</p> <h3>get_all</h3>
<pre> Usage   : my $all = $biblio-&gt;get_all;
 Returns : a (big) string with all citations in an XML format
 Args    : none
</pre>
<p>It returns an XML valid string (which means that individual citations are also surrounded by a &quot;set&quot; XML tag) representing all citations from the underlying query collection.</p>
<p>Note that some servers may limit the number of citations which can be returned by this method. In such case you need either to refine further your query collection (using <i>find</i> method) or to retrieve results by iteration (methods <i>has_next</i>, <i>get_next</i>, <i>get_more</i>).</p>
<p>It throws an exception if this object does not represent any query result - see explanation in method <i>reset_retrieval</i> elsewhere in this document.</p> <h3>destroy</h3>
<pre> Usage   : $biblio-&gt;destroy;
 Returns : nothing
 Args    : none
</pre>
<p>It sends a message to the remote server to forget (or free, or destroy - whatever server choose to do) the query collection represented by this object.</p>
<p>It throws an exception if this object does not represent any query collection.</p> <h3>get_vocabulary_names</h3>
<pre> Usage   : print join (&quot;\n&quot;, @{ $biblio-&gt;get_vocabulary_names });
 Returns : an array reference - each element has a name
           of a controlled vocabulary
 Args    : none
</pre>
<p>The controlled vocabularies allow to introspect bibliographic repositories and to find what citation resource types (such as journal and book articles, patents or technical reports) are provided by the repository, what attributes they have, eventually what attribute values are allowed.</p>
<p>This method returns names of all available controlled vocabularies. The names can than be used in other methods dealing with vocabularies: <i>contains</i>, <i>get_entry_description</i>, <i>get_all_values</i>, and <i>get_all_entries</i>.</p> <h3>get_entry_description</h3>
<pre> Usage   : $biblio-&gt;get_entry_description ($voc_name, $value);
 Returns : a string with a desciption
 Args    : $voc_name defines a vocabulary where to look,
           and a $value defines whose description to return
</pre>
<p>Each vocabulary entry has its value (mandatory attribute), and can have a description (optional attribute). The description may be just a human readable explanation of an attribute, or it can have more exact meaning. For example, the server implementation of the bibliographic query service provided by the EBI puts into attribute descriptions words <i>queryable</i> and/or <i>retrievable</i> to distinguish the role of the attributes.</p>
<p>It throws an exception if either vocabulary or value do not exist.</p> <h3>get_all_values</h3>
<pre> Usage   : $biblio-&gt;get_all_values ($vocabulary_name);
 Returns : an array reference - each element has a value (scalar)
           from the given controlled vocabulary
 Args    : $vocabulary_name defines a vocabulary whose values
           are being returned
</pre>
<p>It returns all values of the given vocabulary. It throws an exception if the vocabulary does not exist.</p> <h3>get_all_entries</h3>
<pre> Usage   : $biblio-&gt;get_all_entries ($vocabulary_name);
 Returns : a hash reference - keys are vocabulary values
           and values are their descriptions
 Args    : $vocabulary_name defines a vocabulary whose entries
           are being returned
</pre>
<p>It returns pairs of values and their descriptions of the whole vocabulary. It throws an exception if the vocabulary does not exist.</p>
<p>This is one way how to get it and print it:</p>

<pre>    my $name = 'MEDLINE2005/JournalArticle/properties';
    use Data::Dumper;
    print Data::Dumper-&gt;Dump ( [$biblio-&gt;get_all_entries ($name)],
                               ['All entries']);
</pre> <h2>FEEDBACK</h2> <h3>Mailing lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list: <i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://redmine.open-bio.org/projects/bioperl/
</pre> <h2>LEGAL</h2> <h3>Authors</h3>
<p>Martin Senger &lt;martin.senger@gmail.com&gt;</p> <h3>Copyright and License</h3>
<p>This software is Copyright (c) by 2002 European Bioinformatics Institute and released under the license of the same terms as the perl 5 programming language system itself</p>
