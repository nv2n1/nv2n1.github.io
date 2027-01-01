---
title: "Bio::AlignIO::nexus(3)"
name: "bio-alignio-nexus"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-alignio-nexus/"
description: "Bio::AlignIO::nexus – NEXUS format sequence input/output stream"
---

<p>Bio::AlignIO::nexus – NEXUS format sequence input/output stream</p> <h2>SYNOPSIS</h2>
<p>Do not use this module directly. Use it via the Bio::AlignIO class.</p><pre><code>    use Bio::AlignIO;
    my $in = Bio::AlignIO-&gt;new(-format =&gt; 'nexus',
                              -file   =&gt; 'aln.nexus');
    while( my $aln = $in-&gt;next_aln ) {
        # do something with the alignment
    }</code></pre><h2>DESCRIPTION</h2>
<p>This object can transform Bio::Align::AlignI objects to and from NEXUS data blocks. See method documentation for supported NEXUS features.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Will Fisher has written an excellent standalone NEXUS format parser in Perl, readnexus. A number of tricks were adapted from it.</p> <h2>FEEDBACK</h2> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHORS - Heikki Lehvaslaiho</h2>
<p>Email: heikki-at-bioperl-dot-org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : $alignio = Bio::AlignIO-&gt;new(-format =&gt; 'nexus', -file =&gt; 'filename');
 Function: returns a new Bio::AlignIO object to handle clustalw files
 Returns : Bio::AlignIO::clustalw object
 Args    : -verbose =&gt; verbosity setting (-1,0,1,2)
           -file    =&gt; name of file to read in or with &quot;&gt;&quot; - writeout
           -fh      =&gt; alternative to -file param - provide a filehandle 
                       to read from/write to 
           -format  =&gt; type of Alignment Format to process or produce
           Customization of nexus flavor output
           -show_symbols =&gt; print the symbols=&quot;ATGC&quot; in the data definition
                            (MrBayes does not like this)
                            boolean [default is 1] 
           -show_endblock =&gt; print an 'endblock;' at the end of the data
                            (MyBayes does not like this)
                            boolean [default is 1]
</pre> <h3>next_aln</h3>
<pre> Title   : next_aln
 Usage   : $aln = $stream-&gt;next_aln()
 Function: Returns the next alignment in the stream.
           Supports the following NEXUS format features:
           - The file has to start with '#NEXUS'
           - Reads in the name of the alignment from a comment
             (anything after 'TITLE: ') .
           - Sequence names can be given in a taxa block, too.
           - If matchchar notation is used, converts
             them back to sequence characters.
           - Does character conversions specified in the
             NEXUS equate command.
           - Sequence names of type 'Homo sapiens' and
             Homo_sapiens are treated identically.
 Returns : L&lt;Bio::Align::AlignI&gt; object
 Args    :
</pre> <h3>write_aln</h3>
<pre> Title   : write_aln
 Usage   : $stream-&gt;write_aln(@aln)
 Function: Writes the $aln object into the stream in interleaved NEXUS
           format. Everything is written into a data block.
           SimpleAlign methods match_char, missing_char and gap_char must be set
           if you want to see them in the output.
 Returns : 1 for success and 0 for error
 Args    : L&lt;Bio::Align::AlignI&gt; object
</pre> <h3>flag</h3>
<pre> Title   : flag
 Usage   : $obj-&gt;flag($name,$value)
 Function: Get/Set a flag value
 Returns : value of flag (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre>
