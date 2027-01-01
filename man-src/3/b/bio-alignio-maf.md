---
title: "Bio::AlignIO::maf(3)"
name: "bio-alignio-maf"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-alignio-maf/"
description: "Bio::AlignIO::maf – Multiple Alignment Format sequence input stream"
---

<p>Bio::AlignIO::maf – Multiple Alignment Format sequence input stream</p> <h2>SYNOPSIS</h2>
<pre><code> Do not use this module directly.  Use it via the Bio::AlignIO class.
 use Bio::AlignIO;
 my $alignio = Bio::AlignIO-&gt;new(-fh =&gt; \*STDIN, -format =&gt; 'maf');
 while(my $aln = $alignio-&gt;next_aln()){
   my $match_line = $aln-&gt;match_line;
   print $aln, "\n";
   print $aln-&gt;length, "\n";
   print $aln-&gt;num_residues, "\n";
   print $aln-&gt;is_flush, "\n";
   print $aln-&gt;num_sequences, "\n";
   $aln-&gt;splice_by_seq_pos(1);
   print $aln-&gt;consensus_string(60), "\n";
   print $aln-&gt;get_seq_by_pos(1)-&gt;seq, "\n";
   print $aln-&gt;match_line(), "\n";
   print "\n";
 }</code></pre><h2>DESCRIPTION</h2>
<p>This class constructs Bio::SimpleAlign objects from an MAF-format multiple alignment file.</p>
<p>Writing in MAF format is currently unimplemented.</p>
<p>Spec of MAF format is here: <br/> http://genome.ucsc.edu/FAQ/FAQformat</p> <h2>FEEDBACK</h2> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHORS - Allen Day</h2>
<p>Email: allenday@ucla.edu</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $alignio = Bio::AlignIO-&gt;new(-format =&gt; 'maf'
                                          -file   =&gt; '&gt;file',
                                          -idlength =&gt; 10,
                                          -idlinebreak =&gt; 1);
 Function: Initialize a new L&lt;Bio::AlignIO::maf&gt; reader
 Returns : L&lt;Bio::AlignIO&gt; object
 Args    :
</pre> <h3>next_aln</h3>
<pre> Title   : next_aln
 Usage   : $aln = $stream-&gt;next_aln()
 Function: returns the next alignment in the stream.
           Throws an exception if trying to read in PHYLIP
           sequential format.
 Returns : L&lt;Bio::SimpleAlign&gt; object
 Args    :
</pre>
