---
title: "Bio::Tools::Phylo::Molphy(3)"
name: "bio-tools-phylo-molphy"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-phylo-molphy/"
description: "Bio::Tools::Phylo::Molphy – parser for Molphy output"
---

<p>Bio::Tools::Phylo::Molphy – parser for Molphy output</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::Tools::Phylo::Molphy;
  my $parser = Bio::Tools::Phylo::Molphy-&gt;new(-file =&gt; 'output.protml');
  while( my $r = $parser-&gt;next_result ) {
    # r is a Bio::Tools::Phylo::Molphy::Result object
    # print the model name
    print $r-&gt;model, "\n";
    # get the substitution matrix
    # this is a hash of 3letter aa codes -&gt; 3letter aa codes representing
    # substitution rate
    my $smat = $r-&gt;substitution_matrix;
    print "Arg -&gt; Gln substitution rate is %d\n", 
          $smat-&gt;{'Arg'}-&gt;{'Gln'}, "\n";
    # get the transition probablity matrix
    # this is a hash of 3letter aa codes -&gt; 3letter aa codes representing
    # transition probabilty
    my $tmat = $r-&gt;transition_probability_matrix;
    print "Arg -&gt; Gln transition probablity is %.2f\n", 
          $tmat-&gt;{'Arg'}-&gt;{'Gln'}, "\n";
    # get the frequency for each of the residues
    my $rfreqs = $r-&gt;residue_frequencies;
    foreach my $residue ( keys %{$rfreqs} ) {
       printf "residue %s  expected freq: %.2f observed freq: %.2f\n",
              $residue,$rfreqs-&gt;{$residue}-&gt;[0], $rfreqs-&gt;{$residue}-&gt;[1];     
    }
    my @trees;
    while( my $t = $r-&gt;next_tree ) {
        push @trees, $t;
    }
    print "search space is ", $r-&gt;search_space, "\n",
          "1st tree score is ", $trees[0]-&gt;score, "\n";
    # writing to STDOUT, use -file =&gt; '&gt;filename' to specify a file
    my $out = Bio::TreeIO-&gt;new(-format =&gt; "newick");
    $out-&gt;write_tree($trees[0]); # writing only the 1st tree
  }</code></pre><h2>DESCRIPTION</h2>
<p>A parser for Molphy output (protml,dnaml)</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>Email jason-at-bioperl.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Tools::Phylo::Molphy-&gt;new();
 Function: Builds a new Bio::Tools::Phylo::Molphy object 
 Returns : Bio::Tools::Phylo::Molphy
 Args    : -fh/-file =&gt; $val, # for initing input, see Bio::Root::IO
</pre> <h3>next_result</h3>
<pre> Title   : next_result
 Usage   : my $r = $molphy-&gt;next_result
 Function: Get the next result set from parser data
 Returns : Bio::Tools::Phylo::Molphy::Result object
 Args    : none
</pre>
