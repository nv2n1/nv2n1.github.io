---
title: "refeature(1)"
name: "refeature"
section: "1"
letter: "r"
url: "/docs/linux/man/1-refeature/"
description: "refeature – Read a file representing a set of features, optionally"
---

<p>refeature – Read a file representing a set of features, optionally</p> <h2>SYNOPSIS</h2>
<pre><code>refeature [OPTIONS] &lt;infile&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Read a file representing a set of features, optionally alter the set in one or more of several possible ways, then output it in the desired format. Input and output formats may be GFF, BED, or genepred.</p>
<p>The input format is recognized automatically, but autorecognition requires a 'seekable' input stream (e.g., an actual file rather than a pipe from stdin).</p> <h2>OPTIONS</h2>
<p><b>--include-only</b>, <b>-i</b> &lt;types&gt; Include only features of the specified types (comma-delimited list); filter out everything else.</p>
<p><b>--include-groups</b>, <b>-l</b> &lt;file&gt;</p>
<dl> 
 
<dd>Include only groups whose names are listed in the specified file. Group names in file must be delimited by white-space (can be on any number of lines).</dd>
</dl>
<p><b>--sort</b>, <b>-s</b></p>
<dl> 
 
<dd>Sort features primarily by start position and secondarily by end position (usually has desired effect in case of short overlapping features, e.g., start &amp; stop codons). Features will be sorted both across groups and within groups, but members of a group will be kept together.</dd>
</dl>
<p><b>--unique</b>, <b>-u</b></p>
<dl> 
 
<dd>Ensures that output contains no overlapping groups (or subgroups, if <b>-e</b>). If groups overlap, the one with the highest score (if available) or longest length (if no score) is kept and others are discarded. Warning: long UTRs can have undesirable results; filter out UTR exons to avoid.</dd>
</dl>
<p><b>--groupby</b>, <b>-g</b> &lt;tag&gt; Group features according to specified tag (default &quot;transcript_id&quot;)</p>
<p><b>--exongroup</b>, <b>-e</b> &lt;tag&gt;</p>
<dl> 
 
<dd>Sub-group features into contiguous sets, and define sub-groups using specified tag (e.g., &quot;exon_id&quot;). Can be used to group the features describing individual exons, e.g., each CDS and its flanking splice sites. Only features in the same major group will be included in the same minor group (e.g., exons of the same transcript).</dd>
</dl>
<p><b>--fix-start-stop</b>, <b>-f</b></p>
<dl> 
 
<dd>Ensure that CDS features include start codons and exclude stop codons, as required by the GTF2 standard. Assumes at most one start_codon and at most one stop_codon per group.</dd>
</dl>
<p><b>--add-utrs</b>, <b>-U</b></p>
<dl> 
 
<dd>Create UTR features for portions of exons outside CDS (only useful with GFF output; features must be grouped at level of transcript).</dd>
</dl>
<p><b>--add-introns</b>, <b>-I</b></p>
<dl> 
 
<dd>Create intron features between exons (only useful with GFF output; features must be grouped at level of transcript).</dd>
</dl>
<p><b>--add-signals</b>, <b>-S</b> Adds features for start and stop codons and 3' and 5' splice sites (only useful with GFF output; features must be grouped at level of transcript). Start and stop codons will be added as required by the GTF2 standard (<b>--fix-start-stop</b> is not necessary). Warning: does not correctly handle case of splice site in middle of start or stop codon.</p>
<p><b>--output</b>, <b>-o</b> gff|bed|genepred|wig Output format (default gff). Note that wig output is fixedStep can only be used if all elements have a score and are of equal length.</p>
<p><b>--simplebed</b>, <b>-b</b></p>
<dl> 
 
<dd>(for use with <b>--output</b> bed) Create a separate line for each feature in bed output (by default, all features of a group are described by a single line).</dd>
</dl>
<p><b>--discards</b>, <b>-d</b> &lt;fname&gt;</p>
<dl> 
 
<dd>Write any discarded features to specified file.</dd>
</dl>
<p><b>--help</b>, <b>-h</b> Print this help message.</p>
