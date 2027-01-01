---
title: "Bio::AlignIO::proda(3)"
name: "bio-alignio-proda"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-alignio-proda/"
description: "Bio::AlignIO::proda – proda sequence input/output stream"
---

<p>Bio::AlignIO::proda – proda sequence input/output stream</p>
<p>This provides the basic capabilities to parse the output alignments from the ProDA multiple sequence alignment program (http://proda.stanford.edu)</p> <h2>SYNOPSIS</h2>
<p>Do not use this module directly. Use it via the Bio::AlignIO class.</p><h2>DESCRIPTION</h2>
<p>This object can transform Bio::Align::AlignI objects to and from proda files.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHORS - Albert Vilella</h2>
<p>Email: avilella-at-gmail-dot-com</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : $alignio = Bio::AlignIO-&gt;new(-format =&gt; 'proda',
                       -file =&gt; 'filename');
 Function: returns a new Bio::AlignIO object to handle proda files
 Returns : Bio::AlignIO::proda object
 Args    : -verbose =&gt; verbosity setting (-1, 0, 1, 2)
           -file    =&gt; name of file to read in or to write, with &quot;&gt;&quot;
           -fh      =&gt; alternative to -file param - provide a filehandle
                       to read from or write to
           -format  =&gt; alignment format to process or produce
           -percentages =&gt; display a percentage of identity
                           in each line of the alignment (proda only)
           -linelength=&gt; alignment output line length (default 60)
</pre> <h3>next_aln</h3>
<pre> Title   : next_aln
 Usage   : $aln = $stream-&gt;next_aln()
 Function: returns the next alignment in the stream
 Returns : Bio::Align::AlignI object
 Args    : NONE
</pre>
<p>See Bio::Align::AlignI for details</p> <h3>write_aln</h3>
<pre> Title   : write_aln
 Usage   : $stream-&gt;write_aln(@aln)
 Function: writes the proda-format object (.aln) into the stream
 Returns : 1 for success and 0 for error
 Args    : Bio::Align::AlignI object
</pre> <h3>percentages</h3>
<pre> Title   : percentages
 Usage   : $obj-&gt;percentages($newval)
 Function: Set the percentages flag - whether or not to show percentages in
           each output line
 Returns : value of percentages
 Args    : newvalue (optional)
</pre> <h3>line_length</h3>
<pre> Title   : line_length
 Usage   : $obj-&gt;line_length($newval)
 Function: Set the alignment output line length
 Returns : value of line_length
 Args    : newvalue (optional)
</pre> <h3>no_header</h3>
<pre> Title   : no_header
 Usage   : $obj-&gt;no_header($newval)
 Function: Set if the alignment input has a CLUSTAL header or not
 Returns : value of no_header
 Args    : newvalue (optional)
</pre>
