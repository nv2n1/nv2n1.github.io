---
title: "Bio::Search::Hit::hmmer3Hit(3)"
name: "bio-search-hit-hmmer3hit"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-search-hit-hmmer3hit/"
description: "Bio::Search::Hit::hmmer3Hit – DESCRIPTION of Object"
---

<p>Bio::Search::Hit::hmmer3Hit – DESCRIPTION of Object</p> <h2>SYNOPSIS</h2>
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
 Usage   : my $obj = Bio::Search::Hit::HMMERHit-&gt;new();
 Function: Builds a new Bio::Search::Hit::HMMERHit object
 Returns : Bio::Search::Hit::HMMERHit
 Args    :
 Plus the Bio::Search::Hit::GenericHit inherited params
           -name         =&gt; Name of Hit (required)
           -description  =&gt; Description (optional)
           -accession    =&gt; Accession number (optional)
           -length       =&gt; Length of the Hit (optional)
           -score        =&gt; Raw Score for the Hit (optional)
           -significance =&gt; Significance value for the Hit (optional)
           -algorithm    =&gt; Algorithm used (BLASTP, FASTX, etc...)
           -hsps         =&gt; Array ref of HSPs for this Hit.
</pre> <h3>next_domain</h3>
<pre> Title   : next_domain
 Usage   : my $domain = $hit-&gt;next_domain();
 Function: An alias for L&lt;next_hsp()&gt;, this will return the next HSP
 Returns : L&lt;Bio::Search::HSP::HSPI&gt; object
 Args    : none
</pre> <h3>domains</h3>
<pre> Title   : domains
 Usage   : my @domains = $hit-&gt;domains();
 Function: An alias for L&lt;hsps()&gt;, this will return the full list of hsps
 Returns : array of L&lt;Bio::Search::HSP::HSPI&gt; objects
 Args    : none
</pre> <h3>bits</h3>
<pre> Usage     : $hit_object-&gt;bits();
 Purpose   : Gets the bit score of the best HSP for the current hit.
 Example   : $bits = $hit_object-&gt;bits();
 Returns   : Integer or undef if bit score is not set
 Argument  : n/a
</pre>
<p>See Also : <b>score()</b></p> <h3>iteration</h3>
<pre> Title   : iteration
 Usage   : $obj-&gt;iteration($newval)
 Function: PSI-BLAST iteration
 Returns : value of iteration
 Args    : newvalue (optional)
</pre>
