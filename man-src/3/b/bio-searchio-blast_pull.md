---
title: "Bio::SearchIO::blast_pull(3)"
name: "bio-searchio-blast_pull"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-searchio-blast_pull/"
description: "Bio::SearchIO::blast_pull – A parser for BLAST output"
---

<p>Bio::SearchIO::blast_pull – A parser for BLAST output</p> <h2>SYNOPSIS</h2>
<pre><code>    # do not use this class directly it is available through Bio::SearchIO
    use Bio::SearchIO;
    my $in = Bio::SearchIO-&gt;new(-format =&gt; 'blast_pull',
                               -file   =&gt; 't/data/new_blastn.txt');
    while (my $result = $in-&gt;next_result) {
        # this is a Bio::Search::Result::BlastPullResult object
        print "Results for ", $result-&gt;query_name(), "\n";
        while (my $hit = $result-&gt;next_hit) {
            print $hit-&gt;name(), "\n";
            while (my $hsp = $hit-&gt;next_hsp) {
                print "length is ", $hsp-&gt;length(), "\n";
            }
        }
    }</code></pre><h2>DESCRIPTION</h2>
<p>This object implements a pull-parser for BLAST output. It is fast since it only does work on request (hence 'pull').</p>
<p>Currently only NCBI BLASTN and BLASTP are supported.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Sendu Bala</h2>
<p>Email bix@sendu.me.uk</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::SearchIO::blast_pull-&gt;new();
 Function: Builds a new Bio::SearchIO::blast_pull object 
 Returns : Bio::SearchIO::blast_pull
 Args    : -fh/-file =&gt; BLAST output filename
           -format   =&gt; 'blast_pull'
           -evalue   =&gt; float or scientific notation number to be used
                        as an evalue cutoff for hits
           -score    =&gt; integer or scientific notation number to be used
                        as a score value cutoff for hits
           -piped_behaviour =&gt; 'temp_file'|'memory'|'sequential_read'
           -piped_behaviour defines what the parser should do if the input is
            an unseekable filehandle (eg. piped input), see
            Bio::PullParserI::chunk for details. Default is 'memory'.
</pre> <h3>next_result</h3>
<pre> Title   : next_result
 Usage   : my $hit = $searchio-&gt;next_result;
 Function: Returns the next Result from a search
 Returns : Bio::Search::Result::ResultI object
 Args    : none
</pre> <h3>result_count</h3>
<pre> Title   : result_count
 Usage   : my $count = $searchio-&gt;result_count
 Function: Returns the number of results we have processed.
 Returns : integer
 Args    : none
</pre> <h3>rewind</h3>
<pre> Title   : rewind
 Usage   : $searchio-&gt;rewind;
 Function: Allow one to reset the Result iterator to the beginning, so that
           next_result() will subsequently return the first result and so on.
           NB: result objects are not cached, so you will get new result objects
           each time you rewind. Also, note that result_count() counts the
           number of times you have called next_result(), so will not be able
           tell you how many results there were in the file if you use rewind().
 Returns : n/a
 Args    : none
</pre>
