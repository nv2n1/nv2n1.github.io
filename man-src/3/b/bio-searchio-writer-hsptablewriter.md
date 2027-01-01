---
title: "Bio::SearchIO::Writer::HSPTableWriter(3)"
name: "bio-searchio-writer-hsptablewriter"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-searchio-writer-hsptablewriter/"
description: "Bio::SearchIO::Writer::HSPTableWriter – Tab-delimited data for Bio::Search::HSP::HSPI objects"
---

<p>Bio::SearchIO::Writer::HSPTableWriter – Tab-delimited data for Bio::Search::HSP::HSPI objects</p> <h2>SYNOPSIS</h2>
<h3>Example 1: Using the default columns</h3><pre><code>    use Bio::SearchIO;
    use Bio::SearchIO::Writer::HSPTableWriter;
    my $in = Bio::SearchIO-&gt;new();
    my $writer = Bio::SearchIO::Writer::HSPTableWriter-&gt;new();
    my $out = Bio::SearchIO-&gt;new( -writer =&gt; $writer );
    while ( my $result = $in-&gt;next_result() ) {
        $out-&gt;write_result($result, ($in-&gt;report_count - 1 ? 0 : 1) );
    }</code></pre><h3>Example 2: Specifying a subset of columns</h3><pre><code>    use Bio::SearchIO;
    use Bio::SearchIO::Writer::HSPTableWriter;
    my $in = Bio::SearchIO-&gt;new();
    my $writer = Bio::SearchIO::Writer::HSPTableWriter-&gt;new( 
                                  -columns =&gt; [qw(
                                                  query_name
                                                  query_length
                                                  hit_name
                                                  hit_length
                                                  rank
                                                  frac_identical_query
                                                  expect
                                                  )]  );
    my $out = Bio::SearchIO-&gt;new( -writer =&gt; $writer,
                                  -file   =&gt; "&gt;searchio.out" );
    while ( my $result = $in-&gt;next_result() ) {
        $out-&gt;write_result($result, ($in-&gt;report_count - 1 ? 0 : 1) );
    }</code></pre><h3>Custom Labels</h3><p>You can also specify different column labels if you don't want to use the defaults. Do this by specifying a "-labels" hash reference parameter when creating the HSPTableWriter object. The keys of the hash should be the column number (left-most column = 1) for the label(s) you want to specify. Here's an example:</p><pre><code>    my $writer = Bio::SearchIO::Writer::HSPTableWriter-&gt;new( 
                               -columns =&gt; [qw( query_name 
                                                query_length
                                                hit_name
                                                hit_length  )],
                               -labels  =&gt; { 1 =&gt; 'QUERY_GI',
                                             3 =&gt; 'HIT_IDENTIFIER' } );</code></pre><h2>DESCRIPTION</h2>
<p>Bio::SearchIO::Writer::HSPTableWriter generates output at the finest level of granularity for data within a search result. Data for each HSP within each hit in a search result is output in tab-delimited format, one row per HSP.</p> <h3>Available Columns</h3>
<p>Here are the columns that can be specified in the &quot;-columns&quot; parameter when creating a HSPTableWriter object. If a &quot;-columns&quot; parameter is not specified, this list, in this order, will be used as the default.</p>

<pre>    query_name             # Sequence identifier of the query.
    query_length           # Full length of the query sequence
    hit_name               # Sequence identifier of the hit
    hit_length             # Full length of the hit sequence
    round                  # Round number for hit (PSI-BLAST)
    rank
    expect                 # Expect value for the alignment
    score                  # Score for the alignment (e.g., BLAST score)
    bits                   # Bit score for the alignment
    frac_identical_query   # fraction of identical substitutions in query
    frac_identical_hit     # fraction of identical substitutions in hit
    frac_conserved_query   # fraction of conserved substitutions in query
    frac_conserved_hit     # fraction of conserved substitutions in hit
    length_aln_query       # Length of the aligned portion of the query sequence
    length_aln_hit         # Length of the aligned portion of the hit sequence
    gaps_query             # Number of gap characters in the aligned query sequence
    gaps_hit               # Number of gap characters in the aligned hit sequence
    gaps_total             # Number of gap characters in the aligned query and hit sequences
    start_query            # Starting coordinate of the aligned portion of the query sequence
    end_query              # Ending coordinate of the aligned portion of the query sequence
    start_hit              # Starting coordinate of the aligned portion of the hit sequence
    end_hit                # Ending coordinate of the aligned portion of the hit sequence
    strand_query           # Strand of the aligned query sequence
    strand_hit             # Strand of the aligned hit sequence
    frame                  # Reading frame of the aligned query sequence 
    hit_description        # Full description of the hit sequence
    query_description      # Full description of the query sequence
    frac_identical_total   # fraction of total identical substitutions
    frac_conserved_total   # fraction of total conserved substitutions
</pre>
<p>For more details about these columns, see the documentation for the corresponding method in Bio::Search::HSP::HSPI.</p> <h2>TODO</h2>
<p>Figure out the best way to incorporate algorithm-specific score columns. The best route is probably to have algorith-specific subclasses (e.g., BlastHSPTableWriter, FastaHSPTableWriter).</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>Copyright (c) 2001 Steve Chervitz. All Rights Reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER</h2>
<p>This software is provided &quot;as is&quot; without warranty of any kind.</p> <h2>SEE ALSO</h2>
<pre>    Bio::SearchIO::Writer::HitTableWriter
    Bio::SearchIO::Writer::ResultTableWriter
</pre> <h2>METHODS</h2> <h3><b>to_string()</b></h3>
<p>Note: this method is not intended for direct use. The <b>SearchIO::write_result()</b> method calls it automatically if the writer is hooked up to a SearchIO object as illustrated in the SYNOPSIS section .</p>

<pre> Title     : to_string()
           :
 Usage     : print $writer-&gt;to_string( $result_obj, [$include_labels] );
           :
 Argument  : $result_obj = A Bio::Search::Result::ResultI object
           : $include_labels = boolean, if true column labels are included (default: false)
           :
 Returns   : String containing tab-delimited set of data for each HSP
           : in each Hit of the supplied ResultI object. 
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
