---
title: "Bio::Tools::Seg(3)"
name: "bio-tools-seg"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-seg/"
description: "Bio::Tools::Seg – parse \"seg\" output"
---

<p>Bio::Tools::Seg – parse &quot;seg&quot; output</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::Tools::Seg;
  my $parser = Bio::Tools::Seg-&gt;(-file =&gt; 'seg.fasta');
  while ( my $f = $parser-&gt;next_result ) {
    if ($f-&gt;score &lt; 1.5) {
      print $f-&gt;location-&gt;to_FTstring, " is low complexity\n";
    }
  }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;seg&quot; identifies low-complexity regions on a protein sequence. It is usually part of the &quot;WU-BLAST&quot; and &quot;InterProScan&quot; packages.</p>
<p>The Bio::Tools::Seg module will only parse the &quot;fasta&quot; output modes of &quot;seg&quot;, i.e. &quot;seg -l&quot; (low complexity regions only), &quot;seg -h&quot; (high complexity regions only), or &quot;seg -a&quot; (both low and high).</p>
<p>It creates a Bio::SeqFeature::Generic for each FASTA-like entry found in the input file. It is up to the user to appropriately filter these using the feature's score.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Torsten Seemann</h2>
<p>Email - torsten.seemann AT infotech.monash.edu.au</p> <h2>CONTRIBUTOR - Bala</h2>
<p>Email - savikalpa@fugu-sg.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Tools::Seg-&gt;new();
 Function: Builds a new Bio::Tools::Seg object
 Returns : Bio::Tools::Seg
 Args    : -fh/-file =&gt; $val, # for initing input, see Bio::Root::IO
</pre> <h3>next_result</h3>
<pre> Title   : next_result
 Usage   : my $feat = $seg-&gt;next_result
 Function: Get the next result set from parser data
 Returns : Bio::SeqFeature::Generic
 Args    : none
</pre>
