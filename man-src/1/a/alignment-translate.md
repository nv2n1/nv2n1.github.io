---
title: "alignment-translate(1)"
name: "alignment-translate"
section: "1"
letter: "a"
url: "/docs/linux/man/1-alignment-translate/"
description: "alignment-translate – Translate a DNA/RNA alignment into amino acids."
---

<p><b>alignment-translate</b> - Translate a DNA/RNA alignment into amino acids.</p> <h2>SYNOPSIS</h2>
<pre><code>alignment-translate [OPTIONS] &lt; sequence-file [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Translate a DNA/RNA alignment into amino acids.</p> <h2>ALLOWED OPTIONS:</h2>
<dl> 
<dt><b>-h</b>, <b>–help</b></dt> 
<dd>Produce help message</dd> 
<dt><b>-g</b> <i>arg</i> (=standard), <b>–genetic-code</b> <i>arg</i> (=standard)</dt> 
<dd>Specify alternate genetic code.</dd> 
<dt><b>-f</b> <i>arg</i> (=1), <b>–frame</b> <i>arg</i> (=1)</dt> 
<dd>Frame 1, 2, 3, -1, -2, or -3</dd> 
<dt><b>-r</b>, <b>–reverse</b></dt> 
<dd>Just return the reverse</dd> 
<dt><b>-c</b>, <b>–complement</b></dt> 
<dd>Just return the complement</dd> 
<dt><b>-t</b> <i>arg</i> (=yes), <b>–translate</b> <i>arg</i> (=yes)</dt> 
<dd>Translate the sequences</dd>
</dl> <h2>EXAMPLES:</h2>
<p>Translate DNA or RNA to amino acids in reading frame 1:</p>
<dl> 
 
<dd> <pre>% alignment-translate &lt; dna.fasta &gt; aa.fasta
    </pre> </dd>
</dl>
<p>Give the reverse complement without translation:</p>
<dl> 
 
<dd> <pre>% alignment-translate -rc --translate=no &lt; dna.fasta &gt; dna2.fasta
    </pre> </dd>
</dl>
<p>The following commands are identical:</p>
<dl> 
 
<dd> <pre>% alignment-translate --frame=-2 &lt; dna.fasta &gt; aa2.fasta
% alignment-translate -rc --frame=2 &lt; dna.fasta &gt; aa2.fasta
    </pre> </dd>
</dl> <h2>REPORTING BUGS:</h2>
<p>BAli-Phy online help: <a href="http://www.bali-phy.org/docs.php">http://www.bali-phy.org/docs.php</a>.</p>
<p>Please send bug reports to <a href="mailto:bali-phy-users@googlegroups.com">bali-phy-users@googlegroups.com</a>.</p> <h2>AUTHORS</h2>
<p>Benjamin Redelings.</p>
