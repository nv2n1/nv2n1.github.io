---
title: "Bio::SeqIO::seqxml(3)"
name: "bio-seqio-seqxml"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqio-seqxml/"
description: "Bio::SeqIO::seqxml – SeqXML sequence input/output stream"
---

<p>Bio::SeqIO::seqxml – SeqXML sequence input/output stream</p> <h2>SYNOPSIS</h2>
<pre><code>  # Do not use this module directly.  Use it via the Bio::SeqIO class.
  use Bio::SeqIO;
  
  # read a SeqXML file
  my $seqio = Bio::SeqIO-&gt;new(-format =&gt; 'seqxml',
                              -file   =&gt; 'my_seqs.xml');
  while (my $seq_object = $seqio-&gt;next_seq) {
      print join("\t", 
                 $seq_object-&gt;display_id,
                 $seq_object-&gt;description,
                 $seq_object-&gt;seq,           
                ), "\n";
  }
  
  # write a SeqXML file
  #
  # Note that you can (optionally) specify the source
  # (usually a database) and source version.
  my $seqwriter = Bio::SeqIO-&gt;new(-format        =&gt; 'seqxml',
                                  -file          =&gt; "&gt;outfile.xml",
                                  -source        =&gt; 'Ensembl',
                                  -sourceVersion =&gt; '56');
  $seqwriter-&gt;write_seq($seq_object);
  # once you've written all of your seqs, you may want to do
  # an explicit close to get the closing &lt;/seqXML&gt; tag
  $seqwriter-&gt;close;</code></pre><h2>DESCRIPTION</h2>
<p>This object can transform Bio::Seq objects to and from SeqXML format. For more information on the SeqXML standard, visit &lt;http://www.seqxml.org&gt;.</p>
<p>In short, SeqXML is a lightweight sequence format that takes advantage of the validation capabilities of XML while not overburdening you with a strict and complicated schema.</p>
<p>This module is based in part (particularly the XML-parsing part) on Bio::TreeIO::phyloxml by Mira Han.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHORS - Dave Messina</h2>
<p>Email: <i>dmessina@cpan.org</i></p>  <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>_initialize</h3>
<pre> Title   : _initialize
 Usage   : $self-&gt;_initialize(@args) 
 Function: constructor (for internal use only).
 
           Besides the usual SeqIO arguments (-file, -fh, etc.),
           Bio::SeqIO::seqxml accepts three arguments which are used
           when writing out a seqxml file. They are all optional.
 Returns : none
 Args    : -source         =&gt; source string (usually a database name)
           -sourceVersion  =&gt; source version. The version number of the source
           -seqXMLversion  =&gt; the version of seqXML that will be used
 Throws  : Exception if XML::LibXML::Reader or XML::Writer
           is not initialized
</pre> <h3>next_seq</h3>
<pre> Title   : next_seq
 Usage   : $seq = $stream-&gt;next_seq()
 Function: returns the next sequence in the stream
 Returns : L&lt;Bio::Seq&gt; object, or nothing if no more available
 Args    : none
</pre> <h3>write_seq</h3>
<pre> Title   : write_seq
 Usage   : $stream-&gt;write_seq(@seq)
 Function: Writes the $seq object into the stream
 Returns : 1 for success and 0 for error
 Args    : Array of 1 or more L&lt;Bio::PrimarySeqI&gt; objects
</pre> <h3>_initialize_seqxml_node_methods</h3>
<pre> Title   : _initialize_seqxml_node_methods
 Usage   : $self-&gt;_initialize_xml_node_methods
 Function: sets up code ref mapping of each seqXML node type
           to a method for processing that node type 
 Returns : none
 Args    : none
</pre> <h3>schemaLocation</h3>
<pre> Title   : schemaLocation
 Usage   : $self-&gt;schemaLocation
 Function: gets/sets the schema location in the &lt;seqXML&gt; header
 Returns : the schema location string
 Args    : To set the schemaLocation, call with a schemaLocation as the argument.
</pre> <h3>source</h3>
<pre> Title   : source
 Usage   : $self-&gt;source
 Function: gets/sets the data source in the &lt;seqXML&gt; header
 Returns : the data source string
 Args    : To set the source, call with a source string as the argument.
</pre> <h3>sourceVersion</h3>
<pre> Title   : sourceVersion
 Usage   : $self-&gt;sourceVersion
 Function: gets/sets the data source version in the &lt;seqXML&gt; header
 Returns : the data source version string
 Args    : To set the source version, call with a source version string
           as the argument.
</pre> <h3>seqXMLversion</h3>
<pre> Title   : seqXMLversion
 Usage   : $self-&gt;seqXMLversion
 Function: gets/sets the seqXML version in the &lt;seqXML&gt; header
 Returns : the seqXML version string.
 Args    : To set the seqXML version, call with a seqXML version string
           as the argument.
</pre> <h2>Methods for parsing the XML document</h2> <h3>processXMLNode</h3>
<pre> Title   : processXMLNode
 Usage   : $seqio-&gt;processXMLNode
 Function: reads the XML node and processes according to the node type
 Returns : none
 Args    : none
 Throws  : Exception on unexpected XML node type, warnings on unexpected
           XML element names.
</pre> <h3>processAttribute</h3>
<pre> Title   : processAttribute
 Usage   : $seqio-&gt;processAttribute(\%hash_for_attribute);
 Function: reads the attributes of the current element into a hash
 Returns : none
 Args    : hash reference where the attributes will be stored.
</pre> <h3>parseHeader</h3>
<pre> Title   : parseHeader
 Usage   : $self-&gt;parseHeader();
 Function: reads the opening &lt;seqXML&gt; block and grabs the metadata from it,
           namely the source, sourceVersion, and seqXMLversion.
 Returns : none
 Args    : none
 Throws  : Exception if it hits an &lt;entry&gt; tag, because that means it's
           missed the &lt;seqXML&gt; tag and read too far into the file.
</pre> <h3>element_seqXML</h3>
<pre> Title   : element_seqXML
 Usage   : $self-&gt;element_seqXML
 Function: processes the opening &lt;seqXML&gt; node
 Returns : none
 Args    : none
</pre> <h3>element_entry</h3>
<pre> Title   : element_entry
 Usage   : $self-&gt;element_entry
 Function: processes a sequence &lt;entry&gt; node
 Returns : none
 Args    : none
 Throws  : Exception if sequence ID is not present in &lt;entry&gt; element
</pre> <h3>element_species</h3>
<pre> Title   : element_entry
 Usage   : $self-&gt;element_entry
 Function: processes a &lt;species&gt; node, creating a Bio::Species object
 Returns : none
 Args    : none
 Throws  : Exception if &lt;species&gt; tag exists but is empty,
           or if the attributes 'name' or 'ncbiTaxID' are undefined
</pre> <h3>element_description</h3>
<pre> Title   : element_description
 Usage   : $self-&gt;element_description
 Function: processes a sequence &lt;description&gt; node;
           a no-op -- description text is read by
           processXMLnode
 Returns : none
 Args    : none
</pre> <h3>element_RNAseq</h3>
<pre> Title   : element_RNAseq
 Usage   : $self-&gt;element_RNAseq
 Function: processes a sequence &lt;RNAseq&gt; node
 Returns : none
 Args    : none
</pre> <h3>element_DNAseq</h3>
<pre> Title   : element_DNAseq
 Usage   : $self-&gt;element_DNAseq
 Function: processes a sequence &lt;DNAseq&gt; node
 Returns : none
 Args    : none
</pre> <h3>element_AAseq</h3>
<pre> Title   : element_AAseq
 Usage   : $self-&gt;element_AAseq
 Function: processes a sequence &lt;AAseq&gt; node
 Returns : none
 Args    : none
</pre> <h3>element_DBRef</h3>
<pre> Title   : element_DBRef
 Usage   : $self-&gt;element_DBRef
 Function: processes a sequence &lt;DBRef&gt; node,
           creating a Bio::Annotation::DBLink object
 Returns : none
 Args    : none
</pre> <h3>element_property</h3>
<pre> Title   : element_property
 Usage   : $self-&gt;element_property
 Function: processes a sequence &lt;property&gt; node, creating a
           Bio::Annotation::SimpleValue object
 Returns : none
 Args    : none
</pre> <h3>end_element_RNAseq</h3>
<pre> Title   : end_element_RNAseq
 Usage   : $self-&gt;end_element_RNAseq
 Function: processes a sequence &lt;RNAseq&gt; node
 Returns : none
 Args    : none
</pre> <h3>end_element_DNAseq</h3>
<pre> Title   : end_element_DNAseq
 Usage   : $self-&gt;end_element_DNAseq
 Function: processes a sequence &lt;DNAseq&gt; node
 Returns : none
 Args    : none
</pre> <h3>end_element_AAseq</h3>
<pre> Title   : end_element_AAseq
 Usage   : $self-&gt;end_element_AAseq
 Function: processes a sequence &lt;AAseq&gt; node
 Returns : none
 Args    : none
</pre> <h3>end_element_entry</h3>
<pre> Title   : end_element_entry
 Usage   : $self-&gt;end_element_entry
 Function: processes the closing &lt;/entry&gt; node, creating the Seq object
 Returns : a Bio::Seq object
 Args    : none
 Throws  : Exception if sequence, sequence ID, or alphabet are missing
</pre> <h3>end_element_default</h3>
<pre> Title   : end_element_default
 Usage   : $self-&gt;end_element_default
 Function: processes all other closing tags;
           a no-op.
 Returns : none
 Args    : none
</pre> <h3>DESTROY</h3>
<pre> Title   : DESTROY
 Usage   : called automatically by Perl just before object
           goes out of scope
 Function: performs a write flush
 Returns : none
 Args    : none
</pre> <h3>close</h3>
<pre> Title   : close
 Usage   : $seqio_obj-&gt;close(). 
 Function: writes closing &lt;/seqXML&gt; tag.
 
           close() will be called automatically by Perl when your
           program exits, but if you want to use the seqXML file
           you've written before then, you'll need to do an explicit
           close first to get the final &lt;/seqXML&gt; tag.
 Returns : none
 Args    : none
</pre>
