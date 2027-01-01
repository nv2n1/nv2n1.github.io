---
title: "Bio::CodonUsage::IO(3)"
name: "bio-codonusage-io"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-codonusage-io/"
description: "Bio::CodonUsage::IO – for reading and writing codon usage tables to file"
---

<p>Bio::CodonUsage::IO – for reading and writing codon usage tables to file</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::CodonUsage::IO;
  ## read in a codon usage file
  my $io = Bio::CodonUsage::IO-&gt;new(-file =&gt; "in");
  my $cut = $io-&gt;next_data();
  ## write it out again
  my $out = Bio::CodonUsage::IO-&gt;new(-file =&gt; "&gt;out");
  $out-&gt;write_data($cut);</code></pre><h2>DESCRIPTION</h2>
<p>This class provides standard IO methods for reading and writing text files of codon usage tables. These tables can initially be retrieved using Bio::DB::CUTG. At present only this format is supported for read/write.</p>
<p>Reading a CUTG will return a Bio::CodonUsage::Table object.</p> <h2>SEE ALSO</h2>
<p>Bio::Tools::CodonTable, Bio::WebAgent, Bio::CodonUsage::Table, Bio::CodonUsage::IO</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHORS</h2>
<p>Richard Adams, Richard.Adams@ed.ac.uk</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title  : new
 Usage  : my $io = Bio::CodonUsage::IO-&gt;new(-file =&gt; &quot;CUTfile&quot;);
 Purpose: To  read/write a Bio:CodonUsage::Table object  
 Returns: A  Bio:CodonUsage::IO object
 Args   : a file or file handle
</pre> <h3>next_data</h3>
<pre> Title  : next_data
 Usage  : my $cut = $io-&gt;next_data();
 Purpose: To  obtain a Bio:CodonUsage::Table object 
 Returns: A  Bio:CodonUsage::Table object
 Args   : none
</pre> <h3>write_data</h3>
<pre> Title  : write_data
 Usage  : $io-&gt;write_data($cut);
 Purpose: To  write a CUT to file
 Returns: void
 Args   : a Bio::CodonUsage::Table object reference
</pre>
