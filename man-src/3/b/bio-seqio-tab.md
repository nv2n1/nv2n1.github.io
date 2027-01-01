---
title: "Bio::SeqIO::tab(3)"
name: "bio-seqio-tab"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqio-tab/"
description: "Bio::SeqIO::tab – nearly raw sequence file input/output stream. Reads/writes id\"\\t\"sequence\"\\n\""
---

<p>Bio::SeqIO::tab – nearly raw sequence file input/output stream. Reads/writes id&quot;\t&quot;sequence&quot;\n&quot;</p> <h2>SYNOPSIS</h2>
<p>Do not use this module directly. Use it via the Bio::SeqIO class.</p><h2>DESCRIPTION</h2>
<p>This object can transform Bio::Seq objects to and from tabbed flat file databases.</p>
<p>It is very useful when doing large scale stuff using the Unix command line utilities (grep, sort, awk, sed, split, you name it). Imagine that you have a format converter 'seqconvert' along the following lines:</p>

<pre>  my $in  = Bio::SeqIO-&gt;newFh(-fh =&gt; \*STDIN , '-format' =&gt; $from);
  my $out = Bio::SeqIO-&gt;newFh(-fh=&gt; \*STDOUT, '-format' =&gt; $to);
  print $out $_ while &lt;$in&gt;;
</pre>
<p>then you can very easily filter sequence files for duplicates as:</p>

<pre>  $ seqconvert &lt; foo.fa -from fasta -to tab | sort -u |\
       seqconvert -from tab -to fasta &gt; foo-unique.fa
</pre>
<p>Or grep [-v] for certain sequences with:</p>

<pre>  $ seqconvert &lt; foo.fa -from fasta -to tab | grep -v '^S[a-z]*control' |\
       seqconvert -from tab -to fasta &gt; foo-without-controls.fa
</pre>
<p>Or chop up a huge file with sequences into smaller chunks with:</p>

<pre>  $ seqconvert &lt; all.fa -from fasta -to tab | split -l 10 - chunk-
  $ for i in chunk-*; do seqconvert -from tab -to fasta &lt; $i &gt; $i.fa; done
  # (this creates files chunk-aa.fa, chunk-ab.fa, ..., each containing 10
  # sequences)
</pre> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHORS</h2>
<p>Philip Lijnzaad, p.lijnzaad@med.uu.nl</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>next_seq</h3>
<pre> Title   : next_seq
 Usage   : $seq = $stream-&gt;next_seq()
 Function: returns the next sequence in the stream
 Returns : Bio::Seq object
 Args    :
</pre> <h3>write_seq</h3>
<pre> Title   : write_seq
 Usage   : $stream-&gt;write_seq($seq)
 Function: writes the $seq object into the stream
 Returns : 1 for success and 0 for error
 Args    : Bio::Seq object
</pre>
