---
title: "vecscreen(1)"
name: "vecscreen"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vecscreen/"
description: "vecscreen – find nucleic acid segments of possible vector origin"
---

<p>vecscreen – find nucleic acid segments of possible vector origin</p> <h2>SYNOPSIS</h2>
<pre><code>vecscreen [-] [-d str] [-f N] [-i filename] [-o filename]</code></pre><h2>DESCRIPTION</h2>
<p><b>vecscreen</b> is a system for quickly identifying segments of a nucleic acid sequence that may be of vector origin. NCBI developed <b>vecscreen</b> to minimize the incidence and impact of vector contamination in public sequence databases. GenBank Annotation Staff use <b>vecscreen</b> to verify that sequences submitted for inclusion in the database are free from contaminating vector sequence. Any sequence can be screened for vector contamination using <b>vecscreen</b>.</p>
<p><b>vecscreen</b> searches a query for segments that match any sequence in a specialized non-redundant vector database (UniVec). The search uses BLAST with parameters preset for optimal detection of vector contamination. Those segments of the query that match vector sequences are categorized according to the strength of the match, and their locations are displayed (see example positive result).</p>
<p><b>vecscreen</b> is designed to quickly check a nucleic acid sequence for the presence of vector contamination and to show which segments within the sequence may be of vector origin. Although a <b>vecscreen</b> search against UniVec will not identify the vector that is the most likely source of the contamination, this can usually be deduced from the cloning history of the sequenced DNA.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-</b></dt> 
<dd>Print usage message</dd> 
<dt><b>-d</b> <i>str</i></dt> 
<dd>Database (default = <b>UniVec</b>)</dd> 
<dt><b>-f</b> <i>N</i></dt> 
<dd>Output format:</dd>
</dl> <dl> 
<dt>0</dt> 
<dd>HTML format, with alignments (default)</dd> 
<dt>1</dt> 
<dd>HTML format, no alignments</dd> 
<dt>2</dt> 
<dd>Text list, with alignments</dd> 
<dt>3</dt> 
<dd>Text list, no alignments</dd>
</dl> <dl> 
<dt><b>-i</b> <i>filename</i></dt> 
<dd>Query File (default = <b>stdin</b>)</dd> 
<dt><b>-o</b> <i>filename</i></dt> 
<dd>VecScreen report Output File (default = <b>stdout</b>)</dd>
</dl> <h2>AUTHOR</h2>
<p>The National Center for Biotechnology Information.</p> <h2>SEE ALSO</h2>
<p>&lt;http://www.ncbi.nlm.nih.gov/VecScreen/VecScreen_docs.html&gt;</p>
