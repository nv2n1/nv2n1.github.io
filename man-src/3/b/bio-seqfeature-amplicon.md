---
title: "Bio::SeqFeature::Amplicon(3)"
name: "bio-seqfeature-amplicon"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqfeature-amplicon/"
description: "Bio::SeqFeature::Amplicon – Amplicon feature"
---

<p>Bio::SeqFeature::Amplicon – Amplicon feature</p> <h2>SYNOPSIS</h2>
<pre><code>  # Amplicon with explicit sequence
  use Bio::SeqFeature::Amplicon;
  my $amplicon = Bio::SeqFeature::Amplicon-&gt;new( 
      -seq        =&gt; $seq_object,
      -fwd_primer =&gt; $primer_object_1,
      -rev_primer =&gt; $primer_object_2,
  );
  # Amplicon with implicit sequence
  use Bio::Seq;
  my $template = Bio::Seq-&gt;new( -seq =&gt; 'AAAAACCCCCGGGGGTTTTT' );
  $amplicon = Bio::SeqFeature::Amplicon-&gt;new(
      -start =&gt; 6,
      -end   =&gt; 15,
  );
  $template-&gt;add_SeqFeature($amplicon);
  print "Amplicon start   : ".$amplicon-&gt;start."\n";
  print "Amplicon end     : ".$amplicon-&gt;end."\n";
  print "Amplicon sequence: ".$amplicon-&gt;seq-&gt;seq."\n";
  # Amplicon sequence should be 'CCCCCGGGGG'</code></pre><h2>DESCRIPTION</h2>
<p>Bio::SeqFeature::Amplicon extends Bio::SeqFeature::Subseq to represent an amplicon sequence and optional primer sequences.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR</h2>
<p>Florent Angly &lt;florent.angly@gmail.com&gt;</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new()
 Usage   : my $amplicon = Bio::SeqFeature::Amplicon( -seq =&gt; $seq_object );
 Function: Instantiate a new Bio::SeqFeature::Amplicon object
 Args    : -seq        , the sequence object or sequence string of the amplicon (optional)
           -fwd_primer , a Bio::SeqFeature primer object with specified location on amplicon (optional)
           -rev_primer , a Bio::SeqFeature primer object with specified location on amplicon (optional)
 Returns : A Bio::SeqFeature::Amplicon object
</pre> <h3>fwd_primer</h3>
<pre> Title   : fwd_primer
 Usage   : my $primer = $feat-&gt;fwd_primer();
 Function: Get or set the forward primer. When setting it, the primary tag
           'fwd_primer' is added to the primer and its start, stop and strand
           attributes are set if needed, assuming that the forward primer is
           at the beginning of the amplicon and the reverse primer at the end.
 Args    : A Bio::SeqFeature::Primer object (optional)
 Returns : A Bio::SeqFeature::Primer object
</pre> <h3>rev_primer</h3>
<pre> Title   : rev_primer
 Usage   : my $primer = $feat-&gt;rev_primer();
 Function: Get or set the reverse primer. When setting it, the primary tag
          'rev_primer' is added to the primer.
 Args    : A Bio::SeqFeature::Primer object (optional)
 Returns : A Bio::SeqFeature::Primer object
</pre>
