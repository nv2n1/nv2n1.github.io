---
title: "Grinder::KmerCollection(3)"
name: "grinder-kmercollection"
section: "3"
letter: "g"
url: "/docs/linux/man/3-grinder-kmercollection/"
description: "Grinder::KmerCollection – A collection of kmers from sequences"
---

<p>Grinder::KmerCollection – A collection of kmers from sequences</p> <h2>SYNOPSIS</h2>
<pre><code>  my $col = Grinder::KmerCollection-&gt;new( -k    =&gt; 10,
                                          -file =&gt; 'seqs.fa' );</code></pre><h2>DESCRIPTION</h2>
<p>Manage a collection of kmers found in various sequences. Store information about what sequence a kmer was found in and its starting position on the sequence.</p> <h2>AUTHOR</h2>
<p>Florent Angly &lt;florent.angly@gmail.com&gt;</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $col = Grinder::KmerCollection-&gt;new( -k =&gt; 10, -file =&gt; 'seqs.fa', -revcom =&gt; 1 );
 Function: Build a new kmer collection
 Args    : -k        set the kmer length (default: 10 bp)
           -revcom   count kmers before and after reverse-complementing sequences
                     (default: 0)
           -seqs     count kmers in the provided arrayref of sequences (Bio::Seq
                     or Bio::SeqFeature objects)
           -ids      if specified, index the sequences provided to -seq using the
                     the IDs in this arrayref instead of using the sequences
                     $seq-&gt;id() method
           -file     count kmers in the provided file of sequences
           -weights  if specified, assign the abundance of each sequence from the
                     values in this arrayref
 Returns : Grinder::KmerCollection object
</pre> <h3>k</h3>
<pre> Usage   : $col-&gt;k;
 Function: Get the length of the kmers
 Args    : None
 Returns : Positive integer
</pre> <h3>weights</h3>
<pre> Usage   : $col-&gt;weights({'seq1' =&gt; 3, 'seq10' =&gt; 0.45});
 Function: Get or set the weight of each sequence. Each sequence is given a
           weight of 1 by default.
 Args    : hashref where the keys are sequence IDs and the values are the weight
           of the corresponding (e.g. their relative abundance)
 Returns : Grinder::KmerCollection object
</pre> <h3>collection_by_kmer</h3>
<pre> Usage   : $col-&gt;collection_by_kmer;
 Function: Get the collection of kmers, indexed by kmer
 Args    : None
 Returns : A hashref of hashref of arrayref:
              hash-&gt;{kmer}-&gt;{ID of sequences with this kmer}-&gt;[starts of kmer on sequence]
</pre> <h3>collection_by_seq</h3>
<pre> Usage   : $col-&gt;collection_by_seq;
 Function: Get the collection of kmers, indexed by sequence ID
 Args    : None
 Returns : A hashref of hashref of arrayref:
              hash-&gt;{ID of sequences with this kmer}-&gt;{kmer}-&gt;[starts of kmer on sequence]
</pre> <h3>add_file</h3>
<pre> Usage   : $col-&gt;add_file('seqs.fa');
 Function: Process the kmers in the given file of sequences.
 Args    : filename
 Returns : Grinder::KmerCollection object
</pre> <h3>add_seqs</h3>
<pre> Usage   : $col-&gt;add_seqs([$seq1, $seq2]);
 Function: Process the kmers in the given sequences.
 Args    : * arrayref of Bio::Seq or Bio::SeqFeature objects
           * arrayref of IDs to use for the indexing of the sequences
 Returns : Grinder::KmerCollection object
</pre> <h3>filter_rare</h3>
<pre> Usage   : $col-&gt;filter_rare( 2 );
 Function: Remove kmers occurring at less than the (weighted) abundance specified
 Args    : integer
 Returns : Grinder::KmerCollection object
</pre> <h3>filter_shared</h3>
<pre> Usage   : $col-&gt;filter_shared( 2 );
 Function: Remove kmers occurring in less than the number of sequences specified
 Args    : integer
 Returns : Grinder::KmerCollection object
</pre> <h3>counts</h3>
<pre> Usage   : $col-&gt;counts
 Function: Calculate the total count of each kmer. Counts are affected by the
           weights given to the sequences.
 Args    : * restrict sequences to search to specified sequence ID (optional)
           * starting position from which counting should start (optional)
           * 0 to report counts (default), 1 to report frequencies (normalize to 1)
 Returns : * arrayref of the different kmers
           * arrayref of the corresponding total counts
</pre> <h3>sources</h3>
<pre> Usage   : $col-&gt;sources()
 Function: Return the sources of a kmer and their (weighted) abundance.
 Args    : * kmer to get the sources of
           * sources to exclude from the results (optional)
           * 0 to report counts (default), 1 to report frequencies (normalize to 1)
 Returns : * arrayref of the different sources
           * arrayref of the corresponding total counts
           If the kmer requested does not exist, the array will be empty.
</pre> <h3>kmers</h3>
<pre> Usage   : $col-&gt;kmers('seq1');
 Function: This is the inverse of sources(). Return the kmers found in a sequence
           (given its ID) and their (weighted) abundance.
 Args    : * sequence ID to get the kmers of
           * 0 to report counts (default), 1 to report frequencies (normalize to 1)
 Returns : * arrayref of sequence IDs
           * arrayref of the corresponding total counts
           If the sequence ID requested does not exist, the arrays will be empty.
</pre> <h3>positions</h3>
<pre> Usage   : $col-&gt;positions()
 Function: Return the positions of the given kmer on a given sequence. An error
           is reported if the kmer requested does not exist
 Args    : * desired kmer
           * desired sequence with this kmer
 Returns : Arrayref of the different positions. The arrays will be empty if the
           desired combination of kmer and sequence was not found.
</pre>
