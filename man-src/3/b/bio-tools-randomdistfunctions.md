---
title: "Bio::Tools::RandomDistFunctions(3)"
name: "bio-tools-randomdistfunctions"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-randomdistfunctions/"
description: "Bio::Tools::RandomDistFunctions – A set of routines useful for generating random data in different distributions"
---

<p>Bio::Tools::RandomDistFunctions – A set of routines useful for generating random data in different distributions</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::Tools::RandomDistFunctions;
  my $dist = Bio::Tools::RandomDistFunctions-&gt;new();
  for my $v ( 1..1000 ) { 
    my $birth_dist = $dist-&gt;rand_birth_distribution($lambda);
    # ... do something with the variable
  }</code></pre><h2>DESCRIPTION</h2>
<p>Most of the code is based on the C implementation of these routines in Mike Sanderson's r8s's package. See http://loco.biosci.arizona.edu/r8s/ for information on his software.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>Email jason-at-bioperl.org</p> <h2>CONTRIBUTORS</h2>
<p>Thanks to Mike Sanderson for assistance in the getting this implementation together.</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>birth_distribution</h3>
<pre> Title   : rand_birth_distribution
 Usage   : my $randvar = $dist-&gt;
            rand_birth_distribution($lambda);
 Function: Returns a random number from a birth process waiting 
           time with a fixed interval
           1.0.  Times are measured from 0=present,1=root;
 Returns : floating point number
 Args    : $lambda ( &gt; 0 )
 References : This is based on code by Mike Sanders in r8s.
              Ross, Stochastic Processes, p. 145 for the density
</pre> <h3>rand_geometric_distribution</h3>
<pre> Title   : rand_geometric_distribution
 Usage   : my $randvar = $dist-&gt;rand_geometric_distribution($param);
 Function: Returns a random geometric variate distributed with 
           parameter $param, according to
           c.d.f. 1 - ( 1- param) ^ n 
 Returns : integer
 Args    : $param ( 0 &gt; $param &lt; 1 )
</pre> <h3>rand_exponentional_distribution</h3>
<pre> Title   : rand_exponentional_distribution
 Usage   : my $var = $dist-&gt;rand_exponentional_distribution($param);
 Function: Returns a random exponential variate distributed with parameter
           $param, according to c.d.f 1 - e^(-param * x)
 Returns : floating point number 
 Args    : $param ( &gt; 0 )
</pre> <h3>rand_normal_distribution</h3>
<pre> Title   : rand_normal_distribution
 Usage   : my $var = $dist-&gt;rand_normal_distribution()
 Function: Returns a random normal (gaussian) variate distributed 
 Returns : floating point number
 Args    : none
</pre>
