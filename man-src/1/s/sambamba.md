---
title: "sambamba(1)"
name: "sambamba"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sambamba/"
description: "sambamba – toolkit for working with SAM/BAM files"
---

<p><b>sambamba</b> - toolkit for working with SAM/BAM files</p> <h2>SYNOPSIS</h2>
<pre><code>sambamba [subcommand] [arguments...]</code></pre><h2>DESCRIPTION</h2>
<p><b>sambamba</b> unifies several independent tools in one executable:</p>
<ul> <li>sambamba-view(1)</li> <li>sambamba-index(1)</li> <li>sambamba-merge(1)</li> <li>sambamba-sort(1)</li> <li>sambamba-markdup(1)</li> <li>sambamba-flagstat(1)</li> <li>sambamba-slice(1)</li> <li>sambamba-pileup(1)</li>
</ul>
<dl> 
 

</dl>
<p>Thus available subcommands are <i>view</i>, <i>index</i>, <i>merge</i>, <i>sort</i>, <i>markdup</i>, <i>flagstat</i>, <i>slice</i>, and <i>mpileup</i>. Their use is explained on the corresponding man pages.</p>
<p>Note that sambamba uses all available cores by default.</p>
