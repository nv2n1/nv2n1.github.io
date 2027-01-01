---
title: "Bio::Matrix::Scoring(3)"
name: "bio-matrix-scoring"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-matrix-scoring/"
description: "Bio::Matrix::Scoring – Object which can hold scoring matrix information"
---

<p>Bio::Matrix::Scoring – Object which can hold scoring matrix information</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::Matrix::Scoring;</code></pre><h2>DESCRIPTION</h2>
<p>An object which can handle AA or NT scoring matrix information. Some transformation properties are available too.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Jason Stajich</h2>
<p>Email jason-at-bioperl-dot-org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Matrix::Scoring-&gt;new();
 Function: Builds a new Bio::Matrix::Scoring object 
 Returns : an instance of Bio::Matrix::Scoring
 Args    :
</pre> <h3>entropy</h3>
<pre> Title   : entropy
 Usage   : $obj-&gt;entropy($newval)
 Function: 
 Example : 
 Returns : value of entropy (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>expected_score</h3>
<pre> Title   : expected_score
 Usage   : $obj-&gt;expected_score($newval)
 Function: 
 Example : 
 Returns : value of expected (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>scale</h3>
<pre> Title   : scale
 Usage   : $obj-&gt;scale($newval)
 Function: 
 Example : 
 Returns : value of scale (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>scale_value</h3>
<pre> Title   : scale_value
 Usage   : $obj-&gt;scale_value($newval)
 Function: 
 Example : 
 Returns : value of scale_value (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>description</h3>
<pre> Title   : description
 Usage   : $obj-&gt;description($newval)
 Function: 
 Example : 
 Returns : value of description (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>database</h3>
<pre> Title   : database
 Usage   : $obj-&gt;database($newval)
 Function: 
 Example : 
 Returns : value of database (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>lowest_score</h3>
<pre> Title   : lowest_score
 Usage   : $obj-&gt;lowest_score($newval)
 Function: 
 Example : 
 Returns : value of lowest_score (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>highest_score</h3>
<pre> Title   : highest_score
 Usage   : $obj-&gt;highest_score($newval)
 Function: 
 Example : 
 Returns : value of highest_score (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>lambda</h3>
<pre> Title   : lambda
 Usage   : $obj-&gt;lambda($newval)
 Function: 
 Example : 
 Returns : value of lambda (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>H</h3>
<pre> Title   : H
 Usage   : $obj-&gt;H($newval)
 Function: 
 Example : 
 Returns : value of H (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre>
