---
title: "Bio::Tools::Phylo::Gerp(3)"
name: "bio-tools-phylo-gerp"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-phylo-gerp/"
description: "Bio::Tools::Phylo::Gerp – Parses output from GERP"
---

<p>Bio::Tools::Phylo::Gerp – Parses output from GERP</p> <h2>SYNOPSIS</h2>
<pre><code>  use strict;
  use Bio::Tools::Phylo::Gerp;
  my $parser = Bio::Tools::Phylo::Gerp-&gt;new(-file =&gt; "alignment.rates.elems");
  while (my $feat = $parser-&gt;next_result) {
    my $start = $feat-&gt;start;
    my $end = $feat-&gt;end;
    my $rs_score = $feat-&gt;score;
    my $p_value = ($feat-&gt;annotation-&gt;get_Annotations('p-value'))[0]-&gt;value;
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module is used to parse the output from 'GERP' (v2) by Eugene Davydov (originally Gregory M. Cooper et al.). You can get details here: http://mendel.stanford.edu/sidowlab/</p>
<p>It works on the .elems files produced by gerpelem.</p>
<p>Each result is a Bio::SeqFeature::Annotated representing a single constrained element.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
 Usage   : my $obj = Bio::Tools::Phylo::Gerp-&gt;new();
 Function: Builds a new Bio::Tools::Phylo::Gerp object
 Returns : Bio::Tools::Phylo::Gerp
 Args    : -file (or -fh) should contain the contents of a gerpelem .elems file
</pre> <h3>next_result</h3>
<pre> Title   : next_result
 Usage   : $result = $obj-&gt;next_result();
 Function: Returns the next result available from the input, or undef if there
           are no more results.
 Returns : Bio::SeqFeature::Annotated object. Features are annotated with a tag
           for 'pvalue', and a 'predicted' tag. They have no sequence id unless
           the input GERP file is non-standard, with the seq id as the 6th
           column.
           NB: feature coordinates are alignment columns of the alignment
           used to create the result file.
 Args    : none
</pre>
