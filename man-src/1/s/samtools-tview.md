---
title: "samtools-tview(1)"
name: "samtools-tview"
section: "1"
letter: "s"
url: "/docs/linux/man/1-samtools-tview/"
description: "samtools-tview – display alignments in a curses-based interactive viewer."
---

<p>samtools-tview – display alignments in a curses-based interactive viewer.</p> <h2>SYNOPSIS</h2>
<pre><code>samtools tview [-p chr:pos] [-s STR] [-d display] in.sorted.bam [ref.fasta]</code></pre><h2>DESCRIPTION</h2>
<p>Text alignment viewer (based on the ncurses library). In the viewer, press `?' for help and press `g' to check the alignment start from a region in the format like `chr10:10,000,000' or `=10,000,000' when viewing the same reference sequence.</p>
<p>The top line shows the reference sequence, or '<b>N</b>'s if unknown. Underneath this is the consensus, derived from the sequence alignments. Below the consensus the sequence alignment records are shown. Uppercase and lowercase is used to distinguish the sequence strand, with uppercase being the top/forward strand.</p>
<p>When the reference is known, both consensus and alignment record sequences are displayed in a dot-notation where a matching character is shown as '<b>.</b>' (forward strand) or '<b>,</b>' (reverse strand) and only mismatching bases and missing bases are shown. This mode can be toggled with the &quot;.&quot; command.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b><i> display</i></dt> 
<dd>Output as (H)tml, (C)urses or (T)ext. <p>The width of generated text is controlled by the COLUMNS environment variable or the <b>-w</b> option for non-curses outputs. Note this may be a local shell variable so it may need exporting first or specifying on the command line prior to the command. For example</p>  <pre>export COLUMNS ; samtools tview -d T -p 1:234567 in.bam
    </pre>  </dd> 
<dt><b>-p</b><i> chr:pos</i></dt> 
<dd>Go directly to this position</dd> 
<dt><b>-s</b><i> STR</i></dt> 
<dd>Display only alignments from this sample or read group. <b>STR</b> must match either an <b>ID</b> or <b>SM</b> field in an <b>@RG</b> header record. For example  <pre>samtools tview -p chr20:10M -s NA12878 grch38.fa
    </pre>  </dd> 
<dt><b>-w</b><i> INT</i></dt> 
<dd>Specifies the display width when using the HTML or Text output modes.</dd> 
<dt><b>-X</b></dt> 
<dd>If this option is set, it will allows user to specify customized index file location(s) if the data folder does not contain any index file. Example usage: samtools tview [options] -X &lt;/data_folder/data.bam&gt; [/index_folder/index.bai] [ref.fasta]  </dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Heng Li from the Sanger Institute.</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-samtools/">samtools</a></i>(1)</p>
<p>Samtools website: &lt;http://www.htslib.org/&gt;</p>
