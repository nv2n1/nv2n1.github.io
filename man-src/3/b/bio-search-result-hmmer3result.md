---
title: "Bio::Search::Result::hmmer3Result(3)"
name: "bio-search-result-hmmer3result"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-search-result-hmmer3result/"
description: "Bio::Search::Result::hmmer3Result – DESCRIPTION of Object"
---

<p>Bio::Search::Result::hmmer3Result – DESCRIPTION of Object</p> <h2>SYNOPSIS</h2>
<pre><code>Give standard usage here</code></pre><h2>DESCRIPTION</h2>
<p>Describe the object here</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p>bioperl-l@bioperl.org</p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Thomas Sharpton</h2>
<p>Email thomas.sharpton@gmail.com</p>
<p>Describe contact details here</p> <h2>CONTRIBUTORS</h2>
<p>Additional contributors names and emails here</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = new Bio::Search::Result::hmmer3Result.pm();
 Function: Builds a new Bio::Search::Result::hmmer3Result.pm object
 Returns : an instance of Bio::Search::Result::hmmer3Result.pm
 Args    : -hmm_name =&gt; string, name of hmm file
           -sequence_file =&gt; name of the sequence file
</pre> <h3>hmm_name</h3>
<pre> Title   : hmm_name
 Usage   : $obj-&gt;hmm_name($newval)
 Function: Get/Set the value of hmm_name
 Returns : value of hmm_name
 Args    : newvalue (optional)
</pre> <h3>sequence_file</h3>
<pre> Title   : sequence_file
 Usage   : $obj-&gt;sequence_file($newval)
 Function: Get/Set the value of sequence_file
 Returns : value of sequence_file
 Args    : newvalue (optional)
</pre> <h3>next_model</h3>
<pre> Title   : next_model
 Usage   : my $domain = $result-&gt;next_model
 Function: Returns the next domain - this
           is an alias for next_hit
 Returns : L&lt;Bio::Search::Hit::HitI&gt; object
 Args    : none
</pre> <h3>models</h3>
<pre> Title   : models
 Usage   : my @domains = $result-&gt;models;
 Function: Returns the list of HMM models seen - this
           is an alias for hits()
 Returns : Array of L&lt;Bio::Search::Hit::HitI&gt; objects
 Args    : none
</pre> <h3>rewind</h3>
<pre> Title   : rewind
 Usage   : $result-&gt;rewind;
 Function: Allow one to reset the Hit iteration to the beginning
           Since this is an in-memory implementation
 Returns : none
 Args    : none
</pre>
