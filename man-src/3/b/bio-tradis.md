---
title: "Bio::Tradis(3)"
name: "bio-tradis"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tradis/"
description: "Bio::Tradis – Bio-Tradis contains a set of tools to analyse the output from TraDIS analyses. For more information on the TraDIS method, see http://genome.cshlp.org/content/19/12/2308"
---

<p>Bio::Tradis – Bio-Tradis contains a set of tools to analyse the output from TraDIS analyses. For more information on the TraDIS method, see http://genome.cshlp.org/content/19/12/2308</p> <h2>VERSION</h2>
<p>version 1.4.5</p> <h2>SYNOPSIS</h2>
<p>Bio-Tradis provides functionality to:</p><ul> <li>detect TraDIS tags in a BAM file - Bio::Tradis::DetectTags</li> <li>add the tags to the reads - Bio::Tradis::AddTagsToSeq</li> <li>filter reads in a FastQ file containing a user defined tag - Bio::Tradis::FilterTags</li> <li>remove tags - Bio::Tradis::RemoveTags</li> <li>map to a reference genome - Bio::Tradis::Map</li> <li>create an insertion site plot file - Bio::Tradis::TradisPlot</li>
</ul><p>Most of these functions are available as standalone scripts or as perl modules.</p><h2>AUTHOR</h2>
<p>Carla Cummins &lt;path-help@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
