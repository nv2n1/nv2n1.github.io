---
title: "Bio::Tools::Phylo::Molphy::Result(3)"
name: "bio-tools-phylo-molphy-result"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-phylo-molphy-result/"
description: "Bio::Tools::Phylo::Molphy::Result – container for data parsed from a ProtML run"
---

<p>Bio::Tools::Phylo::Molphy::Result – container for data parsed from a ProtML run</p> <h2>SYNOPSIS</h2>
<pre><code>  # do not use this object directly, you will get it back as part of a 
  # Molphy parser
  use Bio::Tools::Phylo::Molphy;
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
<p>A container for data parsed from a ProtML run.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
 Usage   : my $obj = Bio::Tools::Phylo::Molphy::Result-&gt;new();
 Function: Builds a new Bio::Tools::Phylo::Molphy::Result object 
 Returns : Bio::Tools::Phylo::Molphy::Result
 Args    :
</pre> <h3>model</h3>
<pre> Title   : model
 Usage   : $obj-&gt;model($newval)
 Function: 
 Returns : value of model
 Args    : newvalue (optional)
</pre> <h3>substitution_matrix</h3>
<pre> Title   : substitution_matrix
 Usage   : my $smat = $result-&gt;subsitution_matrix;
 Function: Get the relative substitution matrix calculated in the ML procedure
 Returns : reference to hash of hashes where key is the aa/nt name and value
           is another hash ref which contains keys for all the aa/nt 
           possibilities
 Args    : none
</pre> <h3>transition_probability_matrix</h3>
<pre> Title   : transition_probability_matrix
 Usage   : my $matrixref = $molphy-&gt;transition_probablity_matrix();
 Function: Gets the observed transition probability matrix
 Returns : hash of hashes of aa/nt transition to each other aa/nt 
 Args    : Transition matrix type, typically
           '1PAM-1.0e05' or '1PAM-1.0e07'
</pre> <h3>residue_frequencies</h3>
<pre> Title   : residue_frequencies
 Usage   : my %data = $molphy-&gt;residue_frequencies()
 Function: Get the modeled and expected frequencies for
           each of the residues in the sequence
 Returns : hash of either aa (protml) or nt (nucml) frequencies
           each key will point to an array reference where
           1st slot is model's expected frequency
           2nd slot is observed frequency in the data
           $hash{'A'}-&gt;[0] = 
 Args    : none
</pre> <h3>next_tree</h3>
<pre> Title   : next_tree
 Usage   : my $tree = $factory-&gt;next_tree;
 Function: Get the next tree from the factory
 Returns : L&lt;Bio::Tree::TreeI&gt;
 Args    : none
</pre> <h3>rewind_tree</h3>
<pre> Title   : rewind_tree_iterator
 Usage   : $result-&gt;rewind_tree()
 Function: Rewinds the tree iterator so that next_tree can be 
           called again from the beginning
 Returns : none
 Args    : none
</pre> <h3>add_tree</h3>
<pre> Title   : add_tree
 Usage   : $result-&gt;add_tree($tree);
 Function: Adds a tree 
 Returns : integer which is the number of trees stored
 Args    : L&lt;Bio::Tree::TreeI&gt;
</pre> <h3>search_space</h3>
<pre> Title   : search_space
 Usage   : $obj-&gt;search_space($newval)
 Function: 
 Returns : value of search_space
 Args    : newvalue (optional)
</pre>
