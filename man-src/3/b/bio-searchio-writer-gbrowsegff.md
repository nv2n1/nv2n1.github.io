---
title: "Bio::SearchIO::Writer::GbrowseGFF(3)"
name: "bio-searchio-writer-gbrowsegff"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-searchio-writer-gbrowsegff/"
description: "Bio::SearchIO::Writer::GbrowseGFF – Interface for outputting parsed search results in Gbrowse GFF format"
---

<p>Bio::SearchIO::Writer::GbrowseGFF – Interface for outputting parsed search results in Gbrowse GFF format</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::SearchIO;
  my $in = Bio::SearchIO-&gt;new(-file   =&gt; 'result.blast',
                             -format =&gt; 'blast');
  my $out = Bio::SearchIO-&gt;new(-output_format  =&gt; 'GbrowseGFF',
                              -output_cigar   =&gt; 1,
                              -output_signif  =&gt; 1,
                              -file           =&gt; "&gt;result.gff");
  while( my $r = $in-&gt;next_result ) {
    $out-&gt;write_result($r);
  }</code></pre><h2>DESCRIPTION</h2>
<p>This writer produces Gbrowse flavour GFF from a Search::Result object.</p> <h2>AUTHOR Mark Wilkinson</h2>
<p>Email markw-at-illuminae-dot-com</p> <h2>CONTRIBUTORS</h2>
<p>Susan Miller sjmiller at email-DOT-arizon-DOT-edu Jason Stajich jason at bioperl-dot-org</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::SearchIO::Writer::GbrowseGFF-&gt;new(@args);
 Function: Builds a new Bio::SearchIO::Writer::GbrowseGFF object
 Returns : an instance of Bio::SearchIO::Writer::GbrowseGFF
 Args    :  -e_value =&gt; 10   : set e_value parsing cutoff (default undef)
            (note the -e_value flag is deprecated.)
</pre> <h3>to_string</h3>
<pre> Purpose   : Produce the Gbrowse format GFF lines for a Result
 Usage     : print $writer-&gt;to_string( $result_obj, @args);
 Argument  : $result_obj = A Bio::Search::Result::ResultI object
             -version =&gt; 1|2|2.5|3  ; the GFF format you want to output (default 3)
             -match_tag =&gt; match|cDNA_match|EST_match|translated_nucleotide_match
                           nucleotide_to_protein_match|nucleotide_motif
                           This is the SO term to be placed in GFF column 3.
             -prefix =&gt; String to prefix the group by, default is EST
                        (see %Defaults class variable) A default can also
                        be set on object init
 Returns   : String containing data for each search Result or any of its
           : sub-objects (Hits and HSPs).
 Throws    : n/a
</pre> <h3>start_report</h3>
<pre> Title   : start_report
 Usage   : $self-&gt;start_report()
 Function: has no function, returns nothing
 Returns : empty string
 Args    : none
</pre> <h3>end_report</h3>
<pre> Title   : end_report
 Usage   : $self-&gt;end_report()
 Function: has no function, returns nothing
 Returns : empty string
 Args    : none
</pre> <h3>filter</h3>
<pre> Title   : filter
 Usage   : $writer-&gt;filter('hsp', \&amp;hsp_filter);
 Function: Filter out either at HSP,Hit,or Result level
 Returns : none
 Args    : string =&gt; data type,
           CODE reference
 Note    : GbrowseGFF.pm makes no changes to the default filter code
</pre>
