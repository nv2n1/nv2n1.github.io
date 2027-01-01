---
title: "Bio::AlignIO::bl2seq(3)"
name: "bio-alignio-bl2seq"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-alignio-bl2seq/"
description: "Bio::AlignIO::bl2seq – bl2seq sequence input/output stream"
---

<p>Bio::AlignIO::bl2seq – bl2seq sequence input/output stream</p> <h2>SYNOPSIS</h2>
<p>Do not use this module directly. Use it via the Bio::AlignIO class, as in:</p><pre><code>    use Bio::AlignIO;
    $in  = Bio::AlignIO-&gt;new(-file   =&gt; "inputfilename" ,
                             -format =&gt; "bl2seq",
                             -report_type =&gt; "blastn");
    $aln = $in-&gt;next_aln();</code></pre><h2>DESCRIPTION</h2>
<p>This object can create Bio::SimpleAlign sequence alignment objects (of two sequences) from &quot;bl2seq&quot; BLAST reports.</p>
<p>A nice feature of this module is that - in combination with Bio::Tools::Run::StandAloneBlast.pm or a remote BLAST - it can be used to align two sequences and make a Bio::SimpleAlign object from them which can then be manipulated using any Bio::SimpleAlign methods, eg:</p>

<pre>   # Get two sequences
   $str = Bio::SeqIO-&gt;new(-file=&gt;'t/amino.fa' , '-format' =&gt; 'Fasta', );
   my $seq3 = $str-&gt;next_seq();
   my $seq4 = $str-&gt;next_seq();
   # Run bl2seq on them
   $factory = Bio::Tools::StandAloneBlast-&gt;new('program' =&gt; 'blastp',
                                               'outfile' =&gt; 'bl2seq.out');
   my $bl2seq_report = $factory-&gt;bl2seq($seq3, $seq4);
   # Note that report is a Bio::SearchIO object
   # Use AlignIO.pm to create a SimpleAlign object from the bl2seq report
   $str = Bio::AlignIO-&gt;new(-file=&gt; 'bl2seq.out','-format' =&gt; 'bl2seq');
   $aln = $str-&gt;next_aln();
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
</pre> <h2>AUTHOR - Peter Schattner</h2>
<p>Email: schattner@alum.mit.edu</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $alignio = Bio::SimpleAlign-&gt;new(-format =&gt; 'bl2seq',
                                               -file   =&gt; 'filename',
                                               -report_type =&gt; 'blastx');
 Function: Get a L&lt;Bio::SimpleAlign&gt;
 Returns : L&lt;Bio::SimpleAlign&gt; object
 Args    : -report_type =&gt; report type (blastn,blastx,tblastx,tblastn,blastp)
</pre> <h3>next_aln</h3>
<pre> Title   : next_aln
 Usage   : $aln = $stream-&gt;next_aln()
 Function: returns the next alignment in the stream.
 Returns : L&lt;Bio::Align::AlignI&gt; object on success,
           undef on error or end of file
 Args    : none
</pre> <h3>write_aln (NOT IMPLEMENTED)</h3>
<pre> Title   : write_aln
 Usage   : $stream-&gt;write_aln(@aln)
 Function: writes the $aln object into the stream in bl2seq format
 Returns : 1 for success and 0 for error
 Args    : L&lt;Bio::Align::AlignI&gt; object
</pre> <h3>report_type</h3>
<pre> Title   : report_type
 Usage   : $obj-&gt;report_type($newval)
 Function: Sets the report type (blastn, blastp...)
 Returns : value of report_type (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre>
