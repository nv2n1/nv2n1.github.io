---
title: "Bio::DB::Biblio::eutils(3)"
name: "bio-db-biblio-eutils"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-biblio-eutils/"
description: "Bio::DB::Biblio::eutils – access to PubMed's bibliographic query service"
---

<p>Bio::DB::Biblio::eutils – access to PubMed's bibliographic query service</p> <h2>VERSION</h2>
<p>version 1.70</p> <h2>SYNOPSIS</h2>
<p>Do not use this object directly, it is recommended to access it and use it through the Bio::Biblio module:</p><pre><code>  use Bio::Biblio;
  use Bio::Biblio::IO;
  my $biblio = Bio::Biblio-&gt;new( -access =&gt; 'eutils' );
  $biblio-&gt;find("10336996");
  my $xml = $biblio-&gt;get_next;
  my $io = Bio::Biblio::IO-&gt;new( -data =&gt; $xml,
                                 -format =&gt; 'medlinexml' );
  my $article = $io-&gt;next_bibref();</code></pre><p>The main documentation details are to be found in Bio::DB::BiblioI.</p><h2>ATTRIBUTES</h2> <h3>db</h3>
<pre> Title   : db
 Usage   : $obj-&gt;db($newval)
 Function: specifies the database to search.  valid values are:
           pubmed, pmc, journals
           it is also possible to add the following, and i will do
           so on request:
           genome, nucleotide, protein, popset, snp, sequence, taxonomy
           pubmed is default.
 Returns : value of db (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>has_next</h3>
<pre>  Title   : has_next
  Usage   : $has_next = $biblio-&gt;has_next();
  Function: check to see if there are more items to be retrieved
  Returns : 1 on true, undef on false
  Args    : none
</pre> <h2>METHODS</h2> <h3>get_collection_id</h3>
<pre>  Title   : get_collection_id
  Usage   : $id = $biblio-&gt;get_collection_id();
  Function: returns WebEnv value from ESearch
  Returns : ESearch WebEnv value as a string
  Args    : none
</pre> <h3>reset_retrieval</h3>
<pre>  Title   : reset_retrieval
  Usage   : $biblio-&gt;reset_retrieval();
  Function: reset cursor in id list, see cursor()
  Returns : 1
  Args    : none
</pre> <h3>get_next</h3>
<pre>  Title   : get_next
  Usage   : $xml = $biblio-&gt;get_next();
  Function: return next record as xml
  Returns : an xml string
  Args    : none
</pre> <h3>get_more</h3>
<pre>  Title   : get_more
  Usage   : $xml = $biblio-&gt;get_more($more);
  Function: returns next $more records concatenated
  Returns : a string containing multiple xml documents
  Args    : an integer representing how many records to retrieve
</pre> <h3>find</h3>
<pre>  Title   : find
  Usage   : $biblio = $biblio-&gt;find($pubmed_query_phrase);
  Function: perform a PubMed query using Entrez ESearch
  Returns : a reference to the object on which the method was called
  Args    : a PubMed query phrase.  See
            http://eutils.ncbi.nlm.nih.gov/entrez/query/static/help/pmhelp.html
            for help on how to construct a query.
</pre> <h3>get_all_ids</h3>
<pre>  Title   : get_all_ids
  Usage   : @ids = $biblio-&gt;get_all_ids();
  Function: return a list of PubMed ids resulting from call to find()
  Returns : a list of PubMed ids, or an empty list
  Args    : none
</pre> <h3>get_all</h3>
<pre>  Title   : get_all
  Usage   : $xml = $biblio-&gt;get_all();
  Function: retrieve all records from query
  Returns : return a large concatenated string of PubMed xml documents
  Args    : none
</pre> <h3>get_vocabulary_names</h3>
<pre>  Title   : get_vocabulary_names
  Usage   : do not use
  Function: no-op.  this is here only for interface compatibility
  Returns : empty arrayref
  Args    : none
</pre> <h3>get_entry_description</h3>
<pre>  Title   : get_entry_description
  Usage   : do not use
  Function: no-op.  this is here only for interface compatibility
  Returns : undef
  Args    : none
</pre> <h3>get_all_values</h3>
<pre>  Title   : get_all_values
  Usage   : do not use
  Function: no-op.  this is here only for interface compatibility
  Returns : undef
  Args    : none
</pre> <h3>get_all_entries</h3>
<pre>  Title   : get_all_entries
  Usage   : do not use
  Function: no-op.  this is here only for interface compatibility
  Returns : undef
  Args    : none
</pre> <h2>INTERNAL METHODS</h2> <h3>_initialize</h3>
<pre> Usage   : my $obj = Bio::Biblio-&gt;new(-access =&gt; 'eutils' ...);
           (_initialize is internally called from this constructor)
 Returns : 1 on success
 Args    : none
</pre>
<p>This is an actual <b>new()</b> method (except for the real object creation and its blessing which is done in the parent class Bio::Root::Root in method _create_object).</p>
<p>Note that this method is called always as an <i>object</i> method (never as a <i>class</i> method) - and that the object who calls this method may already be partly initiated (from Bio::Biblio::new method); so if you need to do some tricks with the 'class invocation' you need to change Bio::Biblio::new method, not this one.</p> <h3>exists</h3>
<pre>  Title   : exists
  Usage   : do not use
  Function: no-op.  this is here only for interface compatibility
  Returns : undef
  Args    : none
</pre> <h3>destroy</h3>
<pre>  Title   : destroy
  Usage   : do not use
  Function: no-op.  this is here only for interface compatibility
  Returns : undef
  Args    : none
</pre> <h3>contains</h3>
<pre>  Title   : contains
  Usage   : do not use
  Function: no-op.  this is here only for interface compatibility
  Returns : undef
  Args    : none
</pre> <h3>cursor</h3>
<pre>  Title   : cursor
  Usage   : $obj-&gt;cursor($newval)
  Function: holds position in reference collection
  Returns : value of cursor (a scalar)
  Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>twig</h3>
<pre>  Title   : twig
  Usage   : $obj-&gt;twig($newval)
  Function: holds an XML::Twig instance.
  Returns : value of twig (a scalar)
  Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>ids</h3>
<pre>  Title   : ids
  Usage   : $obj-&gt;ids($newval)
  Function: store pubmed ids resulting from find() query
  Returns : value of ids (a scalar)
  Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>collection_id</h3>
<pre>  Title   : collection_id
  Usage   : $obj-&gt;collection_id($newval)
  Function:
  Returns : value of collection_id (a scalar)
  Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>count</h3>
<pre>  Title   : count
  Usage   : $obj-&gt;count($newval)
  Function:
  Returns : value of count (a scalar)
  Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>query_key</h3>
<pre>  Title   : query_key
  Usage   : $obj-&gt;query_key($newval)
  Function: holds query_key from ESearch document
  Returns : value of query_key (a scalar)
  Args    : on set, new value (a scalar or undef, optional)
</pre> <h2>BUGS AND LIMITATIONS</h2>
<p>* More testing and debugging needed to ensure that returned citations are properly transferred even if they contain foreign characters. * Maximum record count (MAX_RECORDS) returned currently hard coded to 100K. * Biblio retrieval methods should be more tightly integrated with Bio::Biblio::Ref and Bio::DB::MeSH.</p> <h2>SEE ALSO</h2>
<ul> <li>Pub Med Help <p>http://eutils.ncbi.nlm.nih.gov/entrez/query/static/help/pmhelp.html</p> </li> <li>Entrez Utilities <p>http://eutils.ncbi.nlm.nih.gov/entrez/query/static/eutils_help.html</p> </li> <li>Example code <p><i>eg/biblio-eutils.pl</i></p> </li>
</ul> <h2>FEEDBACK</h2> <h3>Mailing lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list: <i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://redmine.open-bio.org/projects/bioperl/
</pre> <h2>LEGAL</h2> <h3>Authors</h3>
<p>Allen Day &lt;allenday@ucla.edu&gt;</p> <h3>Copyright and License</h3>
<p>This software is Copyright (c) by 2004 Allen Day, University of California, Los Angeles and released under the license of the same terms as the perl 5 programming language system itself</p>
