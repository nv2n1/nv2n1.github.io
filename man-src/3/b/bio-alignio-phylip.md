---
title: "Bio::AlignIO::phylip(3)"
name: "bio-alignio-phylip"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-alignio-phylip/"
description: "Bio::AlignIO::phylip – PHYLIP format sequence input/output stream"
---

<p>Bio::AlignIO::phylip – PHYLIP format sequence input/output stream</p> <h2>SYNOPSIS</h2>
<p>Do not use this module directly. Use it via the Bio::AlignIO class.</p><p>This example shows how to write to phylip format:</p><pre><code>    use Bio::AlignIO;
    use Bio::SimpleAlign;
    # Use -idlength to set the name length to something other than
    # the default 10 if you need longer ids.
    my $phylipstream = Bio::AlignIO-&gt;new(-format   =&gt; 'phylip',
                                         -fh       =&gt; \*STDOUT,
                                         -idlength =&gt; 30);
    # Convert data from one format to another
    my $gcgstream = Bio::AlignIO-&gt;new(-format =&gt; 'msf',
                                      -file   =&gt; 't/data/cysprot1a.msf');
    while( my $aln = $gcgstream-&gt;next_aln ) {
        $phylipstream-&gt;write_aln($aln);
    }
    # With phylip sequential format format
    $phylipstream-&gt;interleaved(0);
    # Or initialize the object like this
    $phylipstream = Bio::AlignIO-&gt;new(-interleaved =&gt; 0,
                                      -format      =&gt; 'phylip',
                                      -fh          =&gt; \*STDOUT,
                                      -idlength    =&gt; 20 );
    $gcgstream = Bio::AlignIO-&gt;new(-format =&gt; 'msf',
                                   -file   =&gt; 't/data/cysprot1a.msf');
    while( my $aln = $gcgstream-&gt;next_aln ) {
        $phylipstream-&gt;write_aln($aln);
    }</code></pre><p>This example shows how to read phylip format:</p><pre><code>    my $in = Bio::AlignIO-&gt;new(
      -file        =&gt; $inFile,
      -format      =&gt; 'phylip',
      -interleaved =&gt; 0,
      -longid      =&gt; 1
    );
    my $out = Bio::AlignIO-&gt;new(
      -file   =&gt; "&gt;$outFile",
      -format =&gt; 'fasta'
    );
    while ( my $aln = $in-&gt;next_aln() ) {
      $out-&gt;write_aln($aln);
    }</code></pre><p>The -longid argument is required if the input phylip format file has ids with lengths greater then 10 characters.</p><h2>DESCRIPTION</h2>
<p>This object can transform Bio::SimpleAlign objects to and from PHYLIP format. By default it works with the interleaved format. By specifying the flag -interleaved =&gt; 0 in the initialization the module can read or write data in sequential format.</p>
<p>Reading phylip format with long IDs up to 50 characters is supported by the flag -longid =&gt;1. ID strings can be surrounded by single quotes. They are mandatory only if the IDs contain spaces.</p> <h2>FEEDBACK</h2> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHORS - Heikki Lehvaslaiho and Jason Stajich</h2>
<p>Email: heikki at ebi.ac.uk Email: jason at bioperl.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $alignio = Bio::AlignIO-&gt;new(-format =&gt; 'phylip'
            -file   =&gt; '&gt;file',
            -idlength =&gt; 10,
            -idlinebreak =&gt; 1);
 Function: Initialize a new L&lt;Bio::AlignIO::phylip&gt; reader or writer
 Returns : L&lt;Bio::AlignIO&gt; object
 Args    : [specific for writing of phylip format files]
           -idlength =&gt; integer - length of the id (will pad w/
                        spaces if needed) when writing phylip
           -interleaved =&gt; boolean - whether interleaved
                           or sequential format required
           -line_length  =&gt; integer of how long a sequence lines should be
           -idlinebreak =&gt; insert a line break after the sequence id
                           so that sequence starts on the next line
           -flag_SI =&gt; whether or not write a &quot;S&quot; or &quot;I&quot; just after
                       the num.seq. and line len., in the first line
           -tag_length =&gt; integer of how long the tags have to be in
                         each line between the space separator. set it
                         to 0 to have 1 tag only.
           -wrap_sequential =&gt; boolean for whether or not sequential
                               format should be broken up or a single line
                               default is false (single line)
           -longid =&gt; boolean to read arbitrary long IDs (default is false)
</pre> <h3>next_aln</h3>
<pre> Title   : next_aln
 Usage   : $aln = $stream-&gt;next_aln()
 Function: returns the next alignment in the stream.
           Throws an exception if trying to read in PHYLIP
           sequential format.
 Returns : L&lt;Bio::SimpleAlign&gt; object
 Args    :
</pre> <h3>write_aln</h3>
<pre> Title   : write_aln
 Usage   : $stream-&gt;write_aln(@aln)
 Function: writes the $aln object into the stream in phylip format
 Returns : 1 for success and 0 for error
 Args    : L&lt;Bio::Align::AlignI&gt; object
</pre> <h3>interleaved</h3>
<pre> Title   : interleaved
 Usage   : my $interleaved = $obj-&gt;interleaved
 Function: Get/Set Interleaved status
 Returns : boolean
 Args    : boolean
</pre> <h3>flag_SI</h3>
<pre> Title   : flag_SI
 Usage   : my $flag = $obj-&gt;flag_SI
 Function: Get/Set if the Sequential/Interleaved flag has to be shown
           after the number of sequences and sequence length
 Example :
 Returns : boolean
 Args    : boolean
</pre> <h3>idlength</h3>
<pre> Title   : idlength
 Usage   : my $idlength = $obj-&gt;idlength
 Function: Get/Set value of id length
 Returns : string
 Args    : string
</pre> <h3>line_length</h3>
<pre> Title   : line_length
 Usage   : $obj-&gt;line_length($newval)
 Function:
 Returns : value of line_length
 Args    : newvalue (optional)
</pre> <h3>tag_length</h3>
<pre> Title   : tag_length
 Usage   : $obj-&gt;tag_length($newval)
 Function:
 Example : my $tag_length = $obj-&gt;tag_length
 Returns : value of the length for each space-separated tag in a line
 Args    : newvalue (optional) - set to zero to have one tag per line
</pre> <h3>id_linebreak</h3>
<pre> Title   : id_linebreak
 Usage   : $obj-&gt;id_linebreak($newval)
 Function:
 Returns : value of id_linebreak
 Args    : newvalue (optional)
</pre> <h3>wrap_sequential</h3>
<pre> Title   : wrap_sequential
 Usage   : $obj-&gt;wrap_sequential($newval)
 Function:
 Returns : value of wrap_sequential
 Args    : newvalue (optional)
</pre> <h3>longid</h3>
<pre> Title   : longid
 Usage   : $obj-&gt;longid($newval)
 Function:
 Returns : value of longid
 Args    : newvalue (optional)
</pre>
