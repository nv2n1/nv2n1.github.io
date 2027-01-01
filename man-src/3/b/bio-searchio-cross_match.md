---
title: "Bio::SearchIO::cross_match(3)"
name: "bio-searchio-cross_match"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-searchio-cross_match/"
description: "Bio::SearchIO::cross_match – CrossMatch-specific subclass of Bio::SearchIO"
---

<p>Bio::SearchIO::cross_match – CrossMatch-specific subclass of Bio::SearchIO</p> <h2>SYNOPSIS</h2>
<pre><code>    # Working with iterations (CrossMatch results)
    my $searchIO = Bio::SearchIO-&gt;new( -format =&gt; 'cross_match',
                            -file   =&gt; "$file.screen.out" )
    while(my $r = $searchIO-&gt;next_result) {
      while(my $hit = $r-&gt;next_hit) {
              while(my $hsp = $hit-&gt;next_hsp) {
           #Do the processing here.
        }
      }
    }</code></pre><p>See Bio::SearchIO for details about working with Bio::SearchIO.</p><h2>DESCRIPTION</h2>
<p>This object is a subclass of Bio::SearchIO and provides some operations that facilitate working with CrossMatch and CrossMatch results.</p>
<p>For general information about working with Results, see Bio::Search::Result::GenericResult.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Shin Leong</h2>
<p>Email sleong@watson.wustl.edu</p> <h2>CONTRIBUTORS</h2>
<p>Additional contributors names and emails here</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>next_result</h3>
<pre> Title   : next_result
 Usage   : $result = stream-&gt;next_result
 Function: Reads the next ResultI object from the stream and returns it.
           Certain driver modules may encounter entries in the stream that
           are either misformatted or that use syntax not yet understood
           by the driver. If such an incident is recoverable, e.g., by
           dismissing a feature of a feature table or some other non-mandatory
           part of an entry, the driver will issue a warning. In the case
           of a non-recoverable situation an exception will be thrown.
           Do not assume that you can resume parsing the same stream after
           catching the exception. Note that you can always turn recoverable
           errors into exceptions by calling $stream-&gt;verbose(2) (see
           Bio::Root::RootI POD page).
 Returns : A Bio::Search::Result::ResultI object
 Args    : n/a
</pre>
<p>See Bio::Root::RootI</p> <h3>_alignment</h3>
<pre> Title   : _alignment
 Usage   : private
</pre> <h3>_parse</h3>
<pre> Title   : _parse
 Usage   : private
</pre> <h3>result_count</h3>
<pre> Title   : result_count
 Usage   : $num = $stream-&gt;result_count;
 Function: Gets the number of CrossMatch results that have been parsed.
 Returns : integer
 Args    : none
 Throws  : none
</pre>
