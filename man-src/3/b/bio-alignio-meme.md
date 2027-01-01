---
title: "Bio::AlignIO::meme(3)"
name: "bio-alignio-meme"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-alignio-meme/"
description: "Bio::AlignIO::meme – meme sequence input/output stream"
---

<p>Bio::AlignIO::meme – meme sequence input/output stream</p> <h2>SYNOPSIS</h2>
<p>Do not use this module directly. Use it via the Bio::AlignIO class.</p><pre><code>  use Bio::AlignIO;
  # read in an alignment from meme
  my $in = Bio::AlignIO-&gt;new(-format =&gt; 'meme',
                             -file   =&gt; 'meme.out');
  while( my $aln = $in-&gt;next_aln ) {
     # do something with the alignment
  }</code></pre><h2>DESCRIPTION</h2>
<p>This object transforms the &quot;sites sorted by position p-value&quot; sections of a meme (text) output file into a series of Bio::SimpleAlign objects. Each SimpleAlign object contains Bio::LocatableSeq objects which represent the individual aligned sites as defined by the central portion of the &quot;site&quot; field in the meme file. The start and end coordinates are derived from the &quot;Start&quot; field. See Bio::SimpleAlign and Bio::LocatableSeq for more information.</p>
<p>This module can only parse MEME version 3 and 4. Previous versions have output formats that are more difficult to parse correctly. If the meme output file is not version 3.0 or greater we signal an error.</p> <h2>FEEDBACK</h2> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHORS - Benjamin Berman</h2>
<pre> Bbased on the Bio::SeqIO modules by Ewan Birney and others
 Email: benb@fruitfly.berkeley.edu
</pre> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with an underscore.</p> <h3>next_aln</h3>
<pre> Title   : next_aln
 Usage   : $aln = $stream-&gt;next_aln()
 Function: returns the next alignment in the stream
 Returns : Bio::SimpleAlign object with the score() set to the evalue of the
           motif.
 Args    : NONE
</pre> <h3>write_aln</h3>
<pre> Title   : write_aln
 Usage   : $stream-&gt;write_aln(@aln)
 Function: Not implemented
 Returns : 1 for success and 0 for error
 Args    : Bio::SimpleAlign object
</pre>
