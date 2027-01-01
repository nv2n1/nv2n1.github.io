---
title: "Bio::SeqFeature::SubSeq(3)"
name: "bio-seqfeature-subseq"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqfeature-subseq/"
description: "Bio::SeqFeature::SubSeq – Feature representing a subsequence"
---

<p>Bio::SeqFeature::SubSeq – Feature representing a subsequence</p> <h2>SYNOPSIS</h2>
<pre><code>  # SubSeq with implicit sequence
  use Bio::Seq;
  my $template = Bio::Seq-&gt;new( -seq =&gt; 'AAAAACCCCCGGGGGTTTTT' );
  $subseq = Bio::SeqFeature::Amplicon-&gt;new(
      -start    =&gt; 6,
      -end      =&gt; 15,
      -template =&gt; $template,
  );
  print "Subsequence is: ".$amplicon-&gt;seq-&gt;seq."\n"; # Should be 'CCCCCGGGGG'
  # SubSeq with explicit sequence
  use Bio::SeqFeature::Subseq;
  my $subseq = Bio::SeqFeature::Amplicon-&gt;new( 
      -seq =&gt; $seq_object,
  );</code></pre><h2>DESCRIPTION</h2>
<p>Bio::SeqFeature::SubSeq extends Bio::SeqFeature::Generic features to represent a subsequence. When this feature is attached to a template sequence, the sequence of feature is the subsequence of the template at this location. The purpose of this class is to represent a sequence as a feature without having to explicitly store its sequence string.</p>
<p>Of course, you might have reasons to explicitly set a sequence. In that case, note that the length of the sequence is allowed to not match the position of the feature. For example, you can set sequence of length 10 in a SubSeq feature that spans positions 30 to 50 of the template if you so desire.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
 Usage   : my $subseq = Bio::SeqFeature::SubSeq( -start =&gt; 1, -end =&gt; 10, -strand =&gt; -1);
 Function: Instantiate a new Bio::SeqFeature::SubSeq feature object
 Args    : -seq      , the sequence object or sequence string of the feature (optional)
           -template , attach the feature to the provided parent template sequence or feature (optional).
                       Note that you must specify the feature location to do this.
           -start, -end, -location, -strand and all other L&lt;Bio::SeqFeature::Generic&gt; argument can be used.
 Returns : A Bio::SeqFeature::SubSeq object
</pre> <h3>seq</h3>
<pre> Title   : seq()
 Usage   : my $seq = $subseq-&gt;seq();
 Function: Get or set the sequence object of this SubSeq feature. If no sequence
           was provided, but the subseq is attached to a sequence, get the
           corresponding subsequence.
 Returns : A sequence object or undef
 Args    : None.
</pre> <h3>length</h3>
<pre> Title   : seq()
 Usage   : my $length = $subseq-&gt;seq();
 Function: Get the length of the SubSeq feature. It is similar to the length()
           method of L&lt;Bio::Generic::SeqFeature&gt;, which computes length based
           on the location of the feature. However, if the feature was not
           given a location, return the length of the subsequence if possible.
 Returns : integer or undef
 Args    : None.
</pre>
