---
title: "Bio::Tools::FootPrinter(3)"
name: "bio-tools-footprinter"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-footprinter/"
description: "Bio::Tools::FootPrinter – write sequence features in FootPrinter format"
---

<p>Bio::Tools::FootPrinter – write sequence features in FootPrinter format</p> <h2>SYNOPSIS</h2>
<pre><code>    use Bio::Tools::FootPrinter;
    my $tool = Bio::Tools::FootPrinter-&gt;new(-file=&gt;"footprinter.out");
    while (my $result = $tool-&gt;next_feature){
      foreach my $feat($result-&gt;sub_SeqFeature){
        print $result-&gt;seq_id."\t".$feat-&gt;start."\t".$feat-&gt;end."\t".$feat-&gt;seq-&gt;seq."\n";
      }
    }</code></pre><h2>DESCRIPTION</h2>
<p>This module writes sequence features in FootPrinter format. See &lt;http://bio.cs.washington.edu/software.html&gt; for more details.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
 Usage   : my $obj = Bio::Tools::FootPrinter-&gt;new();
 Function: Builds a new Bio::Tools::FootPrinter object 
 Returns : Bio::Tools::FootPrinter
 Args    : -fh/-file =&gt; $val, # for initing input, see Bio::Root::IO
</pre> <h3>next_feature</h3>
<pre> Title   : next_feature
 Usage   : my $r = $footprint-&gt;next_feature
 Function: Get the next feature from parser data
 Returns : L&lt;Bio::SeqFeature::Generic&gt; 
 Args    : none
</pre> <h3>_add_feature</h3>
<pre> Title   : _add_feature
 Usage   : $footprint-&gt;_add_feature($feat)
 Function: Add feature to array
 Returns : none
 Args    : none
</pre> <h3>_parse_predictions</h3>
<pre> Title   : _parse_predictions
 Usage   : my $r = $footprint-&gt;_parse_predictions
 Function: do the parsing 
 Returns : none 
 Args    : none
</pre> <h3>_predictions_parsed</h3>
<pre> Title   : _predictions_parsed
 Usage   : $footprint-&gt;_predictions_parsed(1)
 Function: Get/Set for whether predictions parsed
 Returns : 1/0
 Args    : none
</pre> <h3>_parse</h3>
<pre> Title   : _parse
 Usage   : $footprint-&gt;_parse($name,$seq,$pattern)
 Function: do the actual parsing
 Returns : L&lt;Bio::SeqFeature::Generic&gt;
 Args    : none
</pre>
