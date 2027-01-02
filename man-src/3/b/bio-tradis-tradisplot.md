---
title: "Bio::Tradis::TradisPlot(3)"
name: "bio-tradis-tradisplot"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tradis-tradisplot/"
description: "Bio::Tradis::TradisPlot – Generate plots as part of a tradis analysis"
---

<p>Bio::Tradis::TradisPlot – Generate plots as part of a tradis analysis</p> <h2>VERSION</h2>
<p>version 1.4.5</p> <h2>SYNOPSIS</h2>
<p>Generate insertion plots for Artemis from a mapped fastq file and a reference in GFF format</p><pre><code>   use Bio::Tradis::TradisPlot;
   
   my $pipeline = Bio::Tradis::TradisPlot-&gt;new(mappedfile =&gt; 'abc');
   $pipeline-&gt;plot();</code></pre><h2>PARAMETERS</h2> <h3>Required</h3>
<p>&quot;mappedfile&quot; - mapped and sorted BAM file</p> <h3>Optional</h3>
<ul> <li>&quot;outfile&quot; - base name to assign to the resulting insertion site plot. Default = tradis.plot</li> <li>&quot;mapping_score&quot; - cutoff value for mapping score. Default = 30</li>
</ul> <h2>METHODS</h2>
<p>&quot;plot&quot; - create insertion site plots for reads in `mappedfile`. This file will be readable by the Artemis genome browser &lt;http://www.sanger.ac.uk/resources/software/artemis/&gt;</p> <h2>AUTHOR</h2>
<p>Carla Cummins &lt;path-help@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
