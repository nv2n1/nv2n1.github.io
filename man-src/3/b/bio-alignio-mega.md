---
title: "Bio::AlignIO::mega(3)"
name: "bio-alignio-mega"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-alignio-mega/"
description: "Bio::AlignIO::mega – Parse and Create MEGA format data files"
---

<p>Bio::AlignIO::mega – Parse and Create MEGA format data files</p> <h2>SYNOPSIS</h2>
<pre><code>    use Bio::AlignIO;
    my $alignio = Bio::AlignIO-&gt;new(-format =&gt; 'mega',
                                   -file   =&gt; 't/data/hemoglobinA.meg');
    while( my $aln = $alignio-&gt;next_aln ) {
    # process each alignment or convert to another format like NEXUS
    }</code></pre><h2>DESCRIPTION</h2>
<p>This object handles reading and writing data streams in the MEGA format (Kumar and Nei).</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Jason Stajich</h2>
<p>Email jason-at-bioperl.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>next_aln</h3>
<pre> Title   : next_aln
 Usage   : $aln = $stream-&gt;next_aln()
 Function: returns the next alignment in the stream.
           Supports the following MEGA format features:
           - The file has to start with '#mega'
           - Reads in the name of the alignment from a comment
             (anything after '!TITLE: ') .
           - Reads in the format parameters datatype
 Returns : L&lt;Bio::Align::AlignI&gt; object - returns 0 on end of file
            or on error
 Args    : NONE
</pre> <h3>write_aln</h3>
<pre> Title   : write_aln
 Usage   : $stream-&gt;write_aln(@aln)
 Function: writes the $aln object into the stream in MEGA format
 Returns : 1 for success and 0 for error
 Args    : L&lt;Bio::Align::AlignI&gt; object
</pre>
