---
title: "Bio::DB::Biblio::biofetch(3)"
name: "bio-db-biblio-biofetch"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-biblio-biofetch/"
description: "Bio::DB::Biblio::biofetch – a BioFetch-based access to a bibliographic citation retrieval"
---

<p>Bio::DB::Biblio::biofetch – a BioFetch-based access to a bibliographic citation retrieval</p> <h2>VERSION</h2>
<p>version 1.70</p> <h2>SYNOPSIS</h2>
<p>Do not use this object directly, only access it through the Bio::Biblio module:</p><pre><code>  use Bio::Biblio;
  my $biblio = Bio::Biblio-&gt;new(-access =&gt; 'biofetch');
  my $ref = $biblio-&gt;get_by_id('20063307'));
  my $ids = ['20063307', '98276153'];
  my $refio = $biblio-&gt;get_all($ids);
  while ($ref = $refio-&gt;next_bibref) {
    print $ref-&gt;identifier, "\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>This class uses BioFetch protocol based service to retrieve Medline references by their ID.</p>
<p>The main documentation details are to be found in Bio::DB::BiblioI.</p> <h2>ATTRIBUTES</h2> <h3>Defaults</h3>
<pre> Usage   : print $Bio::DB::Biblio::biofetch::DEFAULT_SERVICE;
</pre> <h2>METHODS</h2> <h3>get_by_id</h3>
<pre> Title   : get_by_id
 Usage   : $entry = $db-&gt;get__by_id('20063307')
 Function: Gets a Bio::Biblio::RefI object by its name
 Returns : a Bio::Biblio::Medline object
 Args    : the id (as a string) of the reference
</pre> <h3>get_all</h3>
<pre>  Title   : get_all
  Usage   : $seq = $db-&gt;get_all($ref);
  Function: Retrieves reference objects from the server 'en masse',
            rather than one  at a time.  For large numbers of sequences,
            this is far superior than get_by_id().
  Example :
  Returns : a stream of Bio::Biblio::Medline objects
  Args    : $ref : either an array reference, a filename, or a filehandle
            from which to get the list of unique ids/accession numbers.
</pre> <h3>get_seq_stream</h3>
<pre> Title   : get_seq_stream
 Usage   : my $seqio = $self-&gt;get_seq_stream(%qualifiers)
 Function: builds a url and queries a web db
 Returns : a Bio::SeqIO stream capable of producing sequence
 Args    : %qualifiers = a hash qualifiers that the implementing class
           will process to make a url suitable for web querying
</pre> <h3>postprocess_data</h3>
<pre> Title   : postprocess_data
 Usage   : $self-&gt;postprocess_data ( 'type' =&gt; 'string',
                                     'location' =&gt; \$datastr);
 Function: process downloaded data before loading into a Bio::SeqIO
 Returns : void
 Args    : hash with two keys - 'type' can be 'string' or 'file'
                              - 'location' either file location or string
                                           reference containing data
</pre> <h2>BUGS AND LIMITATIONS</h2>
<p>* Only method <b>get_by_id()</b> is supported</p> <h2>FEEDBACK</h2> <h3>Mailing lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list: <i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://redmine.open-bio.org/projects/bioperl/
</pre> <h2>LEGAL</h2> <h3>Authors</h3>
<p>Heikki Lehvaslaiho &lt;heikki@bioperl.org&gt;</p> <h3>Copyright and License</h3>
<p>This software is Copyright (c) by 2002 European Bioinformatics Institute and released under the license of the same terms as the perl 5 programming language system itself</p>
