---
title: "Bio::Matrix::PSM::IO::masta(3)"
name: "bio-matrix-psm-io-masta"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-matrix-psm-io-masta/"
description: "Bio::Matrix::PSM::IO::masta – motif fasta format parser"
---

<p>Bio::Matrix::PSM::IO::masta – motif fasta format parser</p> <h2>SYNOPSIS</h2>
<p>MASTA is a position frequency matrix format similar to fasta. It contains one ID row just like fasta and then the actual data, which is tab delimited:</p><pre><code>  0.1   0.62    .017    0.11
  0.22  0.13    0.54    0.11</code></pre><p>Or A,C,G and T could be horizontally positioned (positioning is automatically detected). Please note masta will parse only DNA at the moment.</p><p>It will also convert a set of aligned sequences: ACATGCAT ACAGGGAT ACAGGCAT ACCGGCAT</p><p>to a PFM (SiteMatrix object). When writing if you supply SEQ it will write 10 random instances, which represent correctly the frequency and can be used as an input for weblogo creation purposes.</p><p>See Bio::Matrix::PSM::IO for detailed documentation on how to use masta parser</p><h2>DESCRIPTION</h2>
<p>Parser for meme.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably <br/> to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Stefan Kirov</h2>
<p>Email skirov@utk.edu</p> <h2>APPENDIX</h2> <h3>new</h3>
<pre> Title   : new
 Usage   : my $psmIO =  Bio::Matrix::PSM::IO-&gt;new(-format=&gt; 'masta',
                                                 -file  =&gt; $file, 
                                                 -mtype =&gt; 'PWM');
 Function: Associates a file with the appropriate parser
 Throws  :
 Example :
 Args    : hash
 Returns : &quot;Bio::Matrix::PSM::$format&quot;-&gt;new(@args);
</pre> <h3>write_psm</h3>
<pre> Title   : write_psm
 Usage   : 
 Function: writes a pfm/pwm/raw sequence in a simple masta format
 Throws  :
 Example : 
 Args    : SiteMatrix object, type (optional string: PWM, SEQ or PFM)
 Returns :
</pre> <h3>next_matrix</h3>
<pre>  Title   : next_matrix
  Usage   : my $matrix = $psmio-&gt;next_matrix;
  Function: Alias of next_psm function
</pre> <h3>next_psm</h3>
<pre> Title   : next_psm
 Usage   : my $matrix=$psmio-&gt;next_psm;
 Function: returns the next matrix in the stream
 Throws  : If there is you mix different types, for example weights and
           frequencies occur in the same entry You can mix weights, but these
           should be designated by different ID lines
 Example :
 Args    :
 Returns : Bio::Matrix::PSM::SiteMatrix
</pre>
