---
title: "show-diff(1)"
name: "show-diff"
section: "1"
letter: "s"
url: "/docs/linux/man/1-show-diff/"
description: "show-diff – show diff information (part of mummer package)"
---

<p>show-diff – show diff information (part of mummer package)</p> <h2>SYNOPSIS</h2>
<pre><code>show-diff [options]&lt;deltafile&gt;</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>-f</b> Output diff information as AMOS features</dt> 
 
<dt><b>-h</b> Display help information</dt> 
 
<dt><b>-H</b> Do not show header</dt> 
 
<dt><b>-q</b> Show diff information for queries</dt> 
 
<dt><b>-r</b> Show diff information for references (default)</dt> 

</dl>
<p>Outputs a list of structural differences for each sequence in the reference and query, sorted by position. For a reference sequence R, and its matching query sequence Q, differences are categorized as GAP (gap between two mutually consistent alignments), DUP (inserted duplication), BRK (other inserted sequence), JMP (rearrangement), INV (rearrangement with inversion), SEQ (rearrangement with another sequence). The first five columns of the output are seq ID, feature type, feature start, feature end, and feature length. Additional columns are added depending on the feature type. Negative feature lengths indicate overlapping adjacent alignment blocks.</p>
<dl> 
<dt>IDR GAP gap-start gap-end gap-length-R gap-length-Q gap-diff</dt> 
 
<dt>IDR DUP dup-start dup-end dup-length</dt> 
 
<dt>IDR BRK gap-start gap-end gap-length</dt> 
 
<dt>IDR JMP gap-start gap-end gap-length</dt> 
 
<dt>IDR INV gap-start gap-end gap-length</dt> 
 
<dt>IDR SEQ gap-start gap-end gap-length prev-sequence next-sequence</dt> 

</dl>
<p>Positions always reference the sequence with the given ID. The sum of the fifth column (ignoring negative values) is the total amount of inserted sequence. Summing the fifth column after removing DUP features is total unique inserted sequence. Note that unaligned sequence are not counted, and could represent additional &quot;unique&quot; sequences. See documentation for tips on how to interpret these alignment break features.</p>
