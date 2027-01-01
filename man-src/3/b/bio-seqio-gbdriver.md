---
title: "Bio::SeqIO::gbdriver(3)"
name: "bio-seqio-gbdriver"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqio-gbdriver/"
description: "Bio::SeqIO::gbdriver – GenBank handler-based push parser"
---

<p>Bio::SeqIO::gbdriver – GenBank handler-based push parser</p> <h2>SYNOPSIS</h2>
<pre><code>  #It is probably best not to use this object directly, but
  #rather go through the SeqIO handler:
  $stream = Bio::SeqIO-&gt;new(-file =&gt; $filename,
                            -format =&gt; 'gbdriver');
  while ( my $seq = $stream-&gt;next_seq() ) {
      # do something with $seq
  }</code></pre><h2>DESCRIPTION</h2>
<p>This object can transform Bio::Seq objects to and from GenBank flat file databases. The key difference between this parser and the tried-and-true Bio::SeqIO::genbank parser is this version separates the parsing and data manipulation into a 'driver' method (next_seq) and separate object handlers which deal with the data passed to it.</p> <h3>The Driver</h3>
<p>The main purpose of the driver routine, in this case <b>next_seq()</b>, is to carve out the data into meaningful chunks which are passed along to relevant handlers (see below).</p>
<p>Each chunk of data in the has a NAME tag attached to it, similar to that for XML parsing. This designates the type of data passed (annotation type or seqfeature) and the handler to be called for processing the data.</p>
<p>For GenBank annotations, the data is divided up and passed along to handlers according to whether the data is tagged with a field name (i.e. LOCUS) and whether the field name represents 'primary' annotation (in this case, is present at the beginning of the line, such as REFERENCE). If the field is primary, it is assigned to the NAME tag. Field names which aren't primary (have at least 2 spaces before the name, like ORGANISM) are appended to the preceding primary field name as additional tags.</p>
<p>For feature table data each new feature name signals the beginning of a new chunk of data. 'FEATURES' is attached to NAME, the feature key ('CDS', 'gene', etc) is attached as the PRIMARY_ID, and the location is assigned to it's own tag name (LOCATION). Feature qualifiers are added as additional keys, with multiple keys included in an array.</p>
<p>Once a particular event occurs (new primary tag, sequence, end of record), the data is passed along to be processed by a handler or (if no handler is defined) tossed away.</p>
<p>Internally, the hash ref for a representative annotation (here a REFERENCE) looks like this:</p>

<pre>  $VAR1 = {
            'JOURNAL' =&gt; 'Unpublished (2003)',
            'TITLE' =&gt; 'The DNA sequence of Homo sapiens',
            'NAME' =&gt; 'REFERENCE',
            'REFERENCE' =&gt; '1  (bases 1 to 10001)',
            'AUTHORS' =&gt; 'International Human Genome Sequencing Consortium.'
          };
</pre>
<p>and a SeqFeature as this:</p>

<pre>  $VAR1 = {
            'db_xref' =&gt; [
                           'GeneID:127086',
                           'InterimID:127086'
                         ],
            'LOCATION' =&gt; 'complement(3024..6641)',
            'NAME' =&gt; 'FEATURES',
            'FEATURE_KEY' =&gt; 'gene',
            'gene' =&gt; 'LOC127086',
            'note' =&gt; 'Derived by automated computational analysis using
                       gene prediction method: GNOMON.'
          };
</pre>
<p>Note that any driver implementation would suffice as long as it fulfilled the requirements above.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Bioperl Project</h2>
<p>bioperl-l at bioperl.org</p>
<p>Original author Elia Stupka, elia -at- tigem.it</p> <h2>CONTRIBUTORS</h2>
<p>Ewan Birney birney at ebi.ac.uk Jason Stajich jason at bioperl.org Chris Mungall cjm at fruitfly.bdgp.berkeley.edu Lincoln Stein lstein at cshl.org Heikki Lehvaslaiho, heikki at ebi.ac.uk Hilmar Lapp, hlapp at gmx.net Donald G. Jackson, donald.jackson at bms.com James Wasmuth, james.wasmuth at ed.ac.uk Brian Osborne, bosborne at alum.mit.edu</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>next_seq</h3>
<pre> Title   : next_seq
 Usage   : $seq = $stream-&gt;next_seq()
 Function: returns the next sequence in the stream
 Returns : Bio::Seq object
 Args    :
</pre> <h3>write_seq</h3>
<pre> Title   : write_seq
 Usage   : $stream-&gt;write_seq($seq)
 Function: writes the $seq object (must be seq) to the stream
 Returns : 1 for success and 0 for error
 Args    : array of 1 to n Bio::SeqI objects
</pre> <h3>seqhandler</h3>
<pre> Title   : seqhandler
 Usage   : $stream-&gt;seqhandler($handler)
 Function: Get/Set the Bio::Seq::HandlerBaseI object
 Returns : Bio::Seq::HandlerBaseI 
 Args    : Bio::Seq::HandlerBaseI
</pre>
