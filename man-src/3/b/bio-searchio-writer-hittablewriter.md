---
title: "Bio::SearchIO::Writer::HitTableWriter(3)"
name: "bio-searchio-writer-hittablewriter"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-searchio-writer-hittablewriter/"
description: "Bio::SearchIO::Writer::HitTableWriter – Tab-delimited data for Bio::Search::Hit::HitI objects"
---

<p>Bio::SearchIO::Writer::HitTableWriter – Tab-delimited data for Bio::Search::Hit::HitI objects</p> <h2>SYNOPSIS</h2>
<h3>Example 1: Using the default columns</h3><pre><code>    use Bio::SearchIO;
    use Bio::SearchIO::Writer::HitTableWriter;
    my $in = Bio::SearchIO-&gt;new();
    my $writer = Bio::SearchIO::Writer::HitTableWriter-&gt;new();
    my $out = Bio::SearchIO-&gt;new( -writer =&gt; $writer );
    while ( my $result = $in-&gt;next_result() ) {
        $out-&gt;write_result($result, ($in-&gt;report_count - 1 ? 0 : 1) );
    }</code></pre><h3>Example 2: Specifying a subset of columns</h3><pre><code>    use Bio::SearchIO;
    use Bio::SearchIO::Writer::HitTableWriter;
    my $in = Bio::SearchIO-&gt;new();
    my $writer = Bio::SearchIO::Writer::HitTableWriter-&gt;new( 
                                  -columns =&gt; [qw(
                                                  query_name
                                                  query_length
                                                  hit_name
                                                  hit_length
                                                  frac_identical_query
                                                  expect
                                                  )]  );
    my $out = Bio::SearchIO-&gt;new( -writer =&gt; $writer,
                                  -file   =&gt; "&gt;searchio.out" );
    while ( my $result = $in-&gt;next_result() ) {
        $out-&gt;write_result($result, ($in-&gt;report_count - 1 ? 0 : 1) );
    }</code></pre><h3>Custom Labels</h3><p>You can also specify different column labels if you don't want to use the defaults. Do this by specifying a "-labels" hash reference parameter when creating the HitTableWriter object. The keys of the hash should be the column number (left-most column = 1) for the label(s) you want to specify. Here's an example:</p><pre><code>    my $writer = Bio::SearchIO::Writer::HitTableWriter-&gt;new( 
                               -columns =&gt; [qw( query_name 
                                                query_length
                                                hit_name
                                                hit_length  )],
                               -labels  =&gt; { 1 =&gt; 'QUERY_GI',
                                             3 =&gt; 'HIT_IDENTIFIER' } );</code></pre><h2>DESCRIPTION</h2>
<p>Bio::SearchIO::Writer::HitTableWriter outputs summary data for each Hit within a search result. Output is in tab-delimited format, one row per Hit.</p>
<p>The reason why this is considered summary data is that if a hit contains multiple HSPs, the HSPs will be tiled and the data represents a summary across all HSPs. See below for which columns are affected. See the docs in Bio::Search::Hit::BlastHit <br/> for more details on HSP tiling.</p> <h3>Available Columns</h3>
<p>Here are the columns that can be specified in the &quot;-columns&quot; parameter when creating a HitTableWriter object. If a &quot;-columns&quot; parameter is not specified, this list, in this order, will be used as the default.</p>

<pre>    query_name             # Sequence identifier of the query.
    query_length           # Full length of the query sequence
    hit_name               # Sequence identifier of the hit
    hit_length             # Full length of the hit sequence
    round                  # Round number for hit (PSI-BLAST)
    expect                 # Expect value for the alignment
    score                  # Score for the alignment (e.g., BLAST score)
    bits                   # Bit score for the alignment
    num_hsps               # Number of HSPs (not the &quot;N&quot; value)
    frac_identical_query*  # fraction of identical substitutions in query
    frac_identical_hit*    # fraction of identical substitutions in hit
    frac_conserved_query*  # fraction of conserved substitutions in query
    frac_conserved_hit*    # fraction of conserved substitutions in hit
    frac_aligned_query*    # fraction of the query sequence that is aligned
    frac_aligned_hit*      # fraction of the hit sequence that is aligned
    length_aln_query*      # Length of the aligned portion of the query sequence
    length_aln_hit*        # Length of the aligned portion of the hit sequence
    gaps_query*            # Number of gap characters in the aligned query sequence
    gaps_hit*              # Number of gap characters in the aligned hit sequence
    gaps_total*            # Number of gap characters in the aligned query and hit sequences
    start_query*           # Starting coordinate of the aligned portion of the query sequence
    end_query*             # Ending coordinate of the aligned portion of the query sequence
    start_hit*             # Starting coordinate of the aligned portion of the hit sequence
    end_hit*               # Ending coordinate of the aligned portion of the hit sequence
    strand_query           # Strand of the aligned query sequence
    strand_hit             # Strand of the aligned hit sequence
    frame                  # Frame of the alignment (0,1,2)
    ambiguous_aln          # Ambiguous alignment indicator ('qs', 'q', 's')
    hit_description        # Full description of the hit sequence
    query_description      # Full description of the query sequence
    rank                   # The rank order of the hit
    num_hits               # Number of hits for the query finding this hit
</pre>
<p>Items marked with a &quot;*&quot; report data summed across all HSPs after tiling them to avoid counting data from overlapping regions multiple times.</p>
<p>For more details about these columns, see the documentation for the corresponding method in Bio::Search::Result::BlastHit.</p> <h2>TODO</h2>
<p>Figure out the best way to incorporate algorithm-specific score columns. The best route is probably to have algorithm-specific subclasses (e.g., BlastHitTableWriter, FastaHitTableWriter).</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR</h2>
<p>Steve Chervitz &lt;sac@bioperl.org&gt;</p>
<p>See the FEEDBACK section for where to send bug reports and comments.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001, 2002 Steve Chervitz. All Rights Reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER</h2>
<p>This software is provided &quot;as is&quot; without warranty of any kind.</p> <h2>SEE ALSO</h2>
<p>Bio::SearchIO::Writer::HitTableWriter, Bio::SearchIO::Writer::ResultTableWriter</p> <h2>METHODS</h2> <h3><b>to_string()</b></h3>
<p>Note: this method is not intended for direct use. The <b>SearchIO::write_result()</b> method calls it automatically if the writer is hooked up to a SearchIO object as illustrated in the SYNOPSIS section .</p>

<pre> Title     : to_string()
           :
 Usage     : print $writer-&gt;to_string( $result_obj, [$include_labels] );
           :
 Argument  : $result_obj = A Bio::Search::Result::BlastResult object
           : $include_labels = boolean, if true column labels are included (default: false)
           :
 Returns   : String containing tab-delimited set of data for each hit 
           : in a BlastResult object. Some data is summed across multiple HSPs.
           :
 Throws    : n/a
</pre> <h3>end_report</h3>
<pre> Title   : end_report
 Usage   : $self-&gt;end_report()
 Function: The method to call when ending a report, this is
           mostly for cleanup for formats which require you to 
           have something at the end of the document.  Nothing for
           a text message.
 Returns : string
 Args    : none
</pre> <h3>filter</h3>
<pre> Title   : filter
 Usage   : $writer-&gt;filter('hsp', \&amp;hsp_filter);
 Function: Filter out either at HSP,Hit,or Result level
 Returns : none
 Args    : string =&gt; data type,
           CODE reference
</pre>
