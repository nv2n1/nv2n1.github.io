---
title: "Bio::Tradis::CombinePlots(3)"
name: "bio-tradis-combineplots"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tradis-combineplots/"
description: "Bio::Tradis::CombinePlots – Combine multiple plotfiles and generate updated statistics for the combined files"
---

<p>Bio::Tradis::CombinePlots – Combine multiple plotfiles and generate updated statistics for the combined files</p> <h2>VERSION</h2>
<p>version 1.4.5</p> <h2>SYNOPSIS</h2>
<p>Takes a tab-delimited file with an ID as the first column followed by a list of plotfiles to combine per row. The ID will be used to name the new plotfile and as an identifier in the stats file, so ensure these are unique.</p><p>For example, an input file named plots_to_combine.txt:</p><pre><code>    tradis1 plot1.1.gz  plot1.2.gz plot1.3.gz
    tradis2 plot2.1.gz  plot2.2.gz
    tradis3 plot3.1.gz  plot3.2.gz plot3.3.gz   plot3.4.gz</code></pre><p>will produce</p><p>1. a directory named combined with 3 files - tradis1.insertion_site_plot.gz, tradis2.insertion_site_plot.gz, tradis3.insertion_site_plot.gz 2. a stats file named plots_to_combine.stats</p><h2>USAGE</h2>
<pre>   use Bio::Tradis::CombinePlots;
   
   my $pipeline = Bio::Tradis::CombinePlots-&gt;new(plotfile =&gt; 'abc');
   $pipeline-&gt;combine;
</pre> <h2>AUTHOR</h2>
<p>Carla Cummins &lt;path-help@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
