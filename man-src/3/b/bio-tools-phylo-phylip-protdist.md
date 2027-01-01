---
title: "Bio::Tools::Phylo::Phylip::ProtDist(3)"
name: "bio-tools-phylo-phylip-protdist"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-phylo-phylip-protdist/"
description: "Bio::Tools::Phylo::Phylip::ProtDist – parser for ProtDist output"
---

<p>Bio::Tools::Phylo::Phylip::ProtDist – parser for ProtDist output</p> <h2>SYNOPSIS</h2>
<pre><code>    use Bio::Tools::Phylo::Phylip::ProtDist;
    my $parser = Bio::Tools::Phylo::Phylip::ProtDist-&gt;new(-file =&gt; 'outfile');
    while( my $result = $parser-&gt;next_matrix) {
      # do something with it
    }</code></pre><h2>DESCRIPTION</h2>
<p>A parser for ProtDist output into a Bio::Matrix::PhylipDist object. See also Bio::Matrix::IO::phylip this module may go away.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Shawn Hoon</h2>
<p>Email shawnh@fugu-sg.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Tools::Phylo::Phylip::ProtDist-&gt;new();
 Function: Builds a new Bio::Tools::Phylo::Phylip::ProtDist object 
 Returns : Bio::Tools::ProtDist
 Args    : -fh/-file =&gt; $val, # for initing input, see Bio::Root::IO
           -program  =&gt; 'programname' # name of the program
</pre> <h3>next_matrix</h3>
<pre> Title   : next_matrix
 Usage   : my $matrix = $parser-&gt;next_matrix
 Function: Get the next result set from parser data
 Returns : L&lt;Bio::Matrix::PhylipDist&gt;
 Args    : none
</pre>
