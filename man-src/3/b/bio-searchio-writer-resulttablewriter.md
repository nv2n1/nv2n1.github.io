---
title: "Bio::SearchIO::Writer::ResultTableWriter(3)"
name: "bio-searchio-writer-resulttablewriter"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-searchio-writer-resulttablewriter/"
description: "Bio::SearchIO::Writer::ResultTableWriter – Outputs tab-delimited data for each Bio::Search::Result::ResultI object."
---

<p>Bio::SearchIO::Writer::ResultTableWriter – Outputs tab-delimited data for each Bio::Search::Result::ResultI object.</p> <h2>SYNOPSIS</h2>
<h3>Example 1: Using the default columns</h3><pre><code>    use Bio::SearchIO;
    use Bio::SearchIO::Writer::ResultTableWriter;
    my $in = Bio::SearchIO-&gt;new();
    my $writer = Bio::SearchIO::Writer::ResultTableWriter-&gt;new();
    my $out = Bio::SearchIO-&gt;new( -writer =&gt; $writer );
    while ( my $result = $in-&gt;next_result() ) {
        $out-&gt;write_result($result, ($in-&gt;report_count - 1 ? 0 : 1) );
    }</code></pre><h3>Example 2: Specifying a subset of columns</h3><pre><code>    use Bio::SearchIO;
    use Bio::SearchIO::Writer::ResultTableWriter;
    my $in = Bio::SearchIO-&gt;new();
    my $writer = Bio::SearchIO::Writer::ResultTableWriter-&gt;new( 
                                  -columns =&gt; [qw(
                                                  query_name
                                                  query_length
                                                  num_hits
                                                  )]  );
    my $out = Bio::SearchIO-&gt;new( -writer =&gt; $writer,
                                  -file   =&gt; "&gt;result.out" );
    while ( my $result = $in-&gt;next_result() ) {
        $out-&gt;write_result($result, ($in-&gt;report_count - 1 ? 0 : 1) );
    }</code></pre><h3>Custom Labels</h3><p>You can also specify different column labels if you don't want to use the defaults. Do this by specifying a "-labels" hash reference parameter when creating the ResultTableWriter object. The keys of the hash should be the column number (left-most column = 1) for the label(s) you want to specify. Here's an example:</p><pre><code>    my $writer = Bio::SearchIO::Writer::ResultTableWriter-&gt;new( 
                               -columns =&gt; [qw( query_name 
                                                query_length
                                                query_description 
                                                num_hits)],
                               -labels  =&gt; { 1 =&gt; 'QUERY_GI',
                                             2 =&gt; 'QUERY_LENGTH' } );</code></pre><h2>DESCRIPTION</h2>
<p>Bio::SearchIO::Writer::ResultTableWriter outputs data in tab-delimited format for each search result, one row per search result. This is a very coarse-grain level of information since it only includes data stored in the Bio::Search::Result::ResultI object itself and does not include any information about hits or HSPs.</p>
<p>You most likely will never use this object but instead will use one of its subclasses: Bio::SearchIO::Writer::HitTableWriter or Bio::SearchIO::Writer::HSPTableWriter.</p> <h3>Available Columns</h3>
<p>Here are the columns that can be specified in the &quot;-columns&quot; parameter when creating a ResultTableWriter object. If a &quot;-columns&quot; parameter is not specified, this list, in this order, will be used as the default.</p>

<pre>    query_name
    query_length
    query_description
</pre>
<p>For more details about these columns, see the documentation for the corresponding method in Bio::Search::Result::ResultI.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>Bio::SearchIO::Writer::HitTableWriter, Bio::SearchIO::Writer::HSPTableWriter</p> <h2>METHODS</h2> <h3><b>to_string()</b></h3>
<p>Note: this method is not intended for direct use. The <b>SearchIO::write_result()</b> method calls it automatically if the writer is hooked up to a SearchIO object as illustrated in the SYNOPSIS section .</p>

<pre> Title     : to_string()
           :
 Usage     : print $writer-&gt;to_string( $result_obj, [$include_labels] );
           :
 Argument  : $result_obj = A Bio::Search::Result::ResultI object
           : $include_labels = boolean, if true column labels are included (default: false)
           :
 Returns   : String containing tab-delimited set of data for each hit 
           : in a ResultI object. Some data is summed across multiple HSPs.
           :
 Throws    : n/a
</pre> <h3>column_labels</h3>
<pre> Usage     : print $result_obj-&gt;column_labels();
 Purpose   : Get column labels for to_string().
 Returns   : String containing column labels. Tab-delimited.
 Argument  : n/a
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
