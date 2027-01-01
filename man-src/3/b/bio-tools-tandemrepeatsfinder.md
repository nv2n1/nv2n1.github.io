---
title: "Bio::Tools::TandemRepeatsFinder(3)"
name: "bio-tools-tandemrepeatsfinder"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-tandemrepeatsfinder/"
description: "Bio::Tools::TandemRepeatsFinder – a parser for Tandem Repeats Finder output"
---

<p>Bio::Tools::TandemRepeatsFinder – a parser for Tandem Repeats Finder output</p> <h2>SYNOPSIS</h2>
<pre><code>    use Bio::Tools::TandemRepeatsFinder;
    # create parser
    my $parser = Bio::Tools::Bio::Tools::TandemRepeatsFinder-&gt;new(-file =&gt; 'tandem_repeats.out');
    # loop through results
    while( my $feature = $parser-&gt;next_result ) {
        # print the source sequence id, start, end, percent matches, and the consensus sequence
        my ($percent_matches)    = $feat-&gt;get_tag_values('percent_matches');
        my ($consensus_sequence) = $feat-&gt;get_tag_values('consensus_sequence');
        print $feat-&gt;seq_id()."\t".$feat-&gt;start()."\t".$feat-&gt;end()."\t$percent_matches\t$consensus_sequence\n"; 
    }</code></pre><h2>DESCRIPTION</h2>
<p>A parser for Tandem Repeats Finder output. Written and tested for version 4.00</p>
<p>Location, seq_id, and score are stored in Bio::SeqFeature::Generic feature. All other data is stored in tags. The available tags are</p>

<pre>        period_size
        copy_number
        consensus_size
        percent_matches
        percent_indels
        percent_a
        percent_c
        percent_g
        percent_t
        entropy
        consensus_sequence
        repeat_sequence
        run_parameters
        sequence_description
</pre>
<p>The run_parameters are stored in a hashref with the following key:</p>

<pre>        match_weight
        mismatch_weight
        indel_weight
        match_prob
        indel_prob
        min_score
        max_period_size
</pre> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Eric Just</h2>
<p>Email e-just@northwestern.edu</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Tools::TandemRepeatsFinder-&gt;new();
 Function: Builds a new Bio::Tools::TandemRepeatsFinder object
 Returns : Bio::Tools::TandemRepeatsFinder
 Args    : -fh/-file =&gt; $val, for initing input, see Bio::Root::IO
</pre> <h3>version</h3>
<pre> Title   : version
 Usage   : $self-&gt;version( $version )
 Function: get/set the version of Tandem Repeats finder that was used in analysis
 Returns : value of version of 
 Args    : new value (optional)
</pre> <h3>_current_seq_id</h3>
<pre> Title   : _current_seq_id
 Usage   : $self-&gt;_current_seq_id( $current_seq_id )
 Function: get/set the _current_seq_id
 Returns : value of _current_seq_id
 Args    : new value (optional)
</pre> <h3>_current_seq_description</h3>
<pre> Title   : _current_seq_description
 Usage   : $self-&gt;_current_seq_description( $current_seq_id )
 Function: get/set the _current_seq_description
 Returns : value of _current_seq_description
 Args    : new value (optional)
</pre> <h3>_current_parameters</h3>
<pre> Title   : _current_parameters
 Usage   : $self-&gt;_current_parameters( $parameters_hashref )
 Function: get/set the _current_parameters
 Returns : hashref representing current parameters parsed from results file
         : keys are
               match_weight
               mismatch_weight
               indel_weight
               match_prob
               indel_prob
               min_score
               max_period_size
 Args    : parameters hashref (optional)
</pre> <h3>next_result</h3>
<pre> Title   : next_result
 Usage   : my $r = $trf-&gt;next_result()
 Function: Get the next result set from parser data
 Returns : Bio::SeqFeature::Generic
 Args    : none
</pre> <h3>_create_feature</h3>
<pre> Title   : _create_feature
 Usage   : internal method used by 'next_feature'
 Function: Takes a line from the results file and creates a bioperl object
 Returns : Bio::SeqFeature::Generic
 Args    : none
</pre>
